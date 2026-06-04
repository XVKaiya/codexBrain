#!/usr/bin/env python3
"""Terminal browser for the Obsidian-style Codex Brain vault."""

from __future__ import annotations

import argparse
import curses
import os
import re
import sys
from dataclasses import dataclass
from pathlib import Path


IGNORED_DIRS = {".git", ".obsidian", ".codex", ".agents", "__pycache__"}


@dataclass(frozen=True)
class Note:
    path: Path
    relpath: str
    title: str
    tags: tuple[str, ...]
    aliases: tuple[str, ...]
    category: str
    topics: tuple[str, ...]
    body: str

    @property
    def searchable(self) -> str:
        return " ".join(
            [self.title, self.relpath, self.category, *self.tags, *self.aliases, *self.topics, self.body]
        ).lower()


@dataclass(frozen=True)
class Span:
    text: str
    attr: int = 0
    target: str | None = None


@dataclass(frozen=True)
class RenderLine:
    spans: tuple[Span, ...]


@dataclass(frozen=True)
class VisibleLink:
    row: int
    start: int
    end: int
    target: str
    index: int


def parse_frontmatter(text: str) -> tuple[dict[str, object], str]:
    if not text.startswith("---\n"):
        return {}, text
    end = text.find("\n---", 4)
    if end == -1:
        return {}, text

    raw = text[4:end].splitlines()
    body = text[text.find("\n", end + 1) + 1 :]
    data: dict[str, object] = {}
    current_key: str | None = None

    for line in raw:
        if not line.strip():
            continue
        if not line.startswith(" ") and ":" in line:
            key, value = line.split(":", 1)
            key = key.strip()
            value = value.strip()
            current_key = key
            if value:
                data[key] = value
            else:
                data[key] = []
            continue
        if current_key and line.strip().startswith("- "):
            existing = data.setdefault(current_key, [])
            if isinstance(existing, list):
                existing.append(line.strip()[2:].strip())

    return data, body


def first_heading(body: str, fallback: str) -> str:
    for line in body.splitlines():
        if line.startswith("# "):
            return line[2:].strip()
    return fallback


def as_tuple(value: object) -> tuple[str, ...]:
    if isinstance(value, list):
        return tuple(str(item).strip() for item in value if str(item).strip())
    if isinstance(value, str) and value.strip():
        return (value.strip(),)
    return ()


def infer_category(path: Path, tags: tuple[str, ...]) -> str:
    if path.parent.name != "knowledge":
        return path.parent.name or "root"
    for tag in tags:
        if tag.startswith("group/"):
            return tag.split("/", 1)[1]
    return "knowledge"


def load_notes(vault: Path) -> list[Note]:
    notes: list[Note] = []
    for path in sorted(vault.rglob("*.md")):
        if any(part in IGNORED_DIRS for part in path.parts):
            continue
        text = path.read_text(encoding="utf-8", errors="replace")
        meta, body = parse_frontmatter(text)
        relpath = path.relative_to(vault).as_posix()
        tags = as_tuple(meta.get("tags"))
        category = str(meta.get("category") or infer_category(path, tags))
        notes.append(
            Note(
                path=path,
                relpath=relpath,
                title=first_heading(body, path.stem),
                tags=tags,
                aliases=as_tuple(meta.get("aliases")),
                category=category,
                topics=as_tuple(meta.get("topics")),
                body=body.strip(),
            )
        )
    return notes


def filter_notes(notes: list[Note], mode: str, query: str) -> list[Note]:
    q = query.lower().strip()
    if not q:
        return notes
    if mode == "keyword":
        terms = q.split()
        return [note for note in notes if all(term in note.searchable for term in terms)]
    if mode == "topic":
        return [note for note in notes if q in " ".join(note.topics + note.tags).lower()]
    if mode == "category":
        return [note for note in notes if q in note.category.lower()]
    if mode == "tag":
        return [note for note in notes if q in " ".join(note.tags).lower()]
    return notes


def build_note_index(notes: list[Note]) -> dict[str, Note]:
    index: dict[str, Note] = {}
    for note in notes:
        stem = note.relpath.removesuffix(".md")
        keys = {
            note.relpath,
            stem,
            note.title,
            note.path.stem,
            *note.aliases,
        }
        for key in keys:
            normalized = normalize_link_target(key)
            if normalized:
                index.setdefault(normalized, note)
    return index


def normalize_link_target(target: str) -> str:
    target = target.strip()
    target = target.split("#", 1)[0].strip()
    if target.endswith(".md"):
        target = target[:-3]
    return target.strip().lower()


def resolve_link(target: str, note_index: dict[str, Note]) -> Note | None:
    normalized = normalize_link_target(target)
    if not normalized:
        return None
    if normalized in note_index:
        return note_index[normalized]
    if "/" not in normalized:
        matches = [note for key, note in note_index.items() if key.endswith(f"/{normalized}")]
        if len(matches) == 1:
            return matches[0]
    return None


def extract_link_targets(text: str) -> list[str]:
    targets: list[str] = []
    for match in re.finditer(r"\[\[([^\]|#]+)(?:#[^\]|]+)?(?:\|[^\]]+)?\]\]", text):
        targets.append(match.group(1).strip())
    for match in re.finditer(r"\[[^\]]+\]\(([^)]+)\)", text):
        targets.append(match.group(1).strip())
    return targets


def build_backlink_index(notes: list[Note], note_index: dict[str, Note]) -> dict[str, list[Note]]:
    backlinks: dict[str, list[Note]] = {}
    for source in notes:
        seen_targets: set[str] = set()
        for target in extract_link_targets(source.body):
            resolved = resolve_link(target, note_index)
            if resolved is None or resolved.relpath == source.relpath or resolved.relpath in seen_targets:
                continue
            backlinks.setdefault(resolved.relpath, []).append(source)
            seen_targets.add(resolved.relpath)
    for linked_notes in backlinks.values():
        linked_notes.sort(key=lambda note: note.title.lower())
    return backlinks


def noninteractive(notes: list[Note], mode: str, query: str) -> int:
    results = filter_notes(notes, mode, query)
    for note in results:
        topics = ", ".join(note.topics) if note.topics else "-"
        tags = ", ".join(note.tags) if note.tags else "-"
        print(f"{note.relpath}\t{note.title}\tcategory={note.category}\ttopics={topics}\ttags={tags}")
    return 0 if results else 1


def draw_list(stdscr: curses.window, notes: list[Note], selected: int, mode: str, query: str) -> None:
    height, width = stdscr.getmaxyx()
    stdscr.erase()
    header = f"Codex Brain Browser | mode={mode} | query={query or '-'} | / search | m mode | enter open | q quit"
    stdscr.addnstr(0, 0, header, width - 1, curses.A_REVERSE)
    usable = max(1, height - 2)
    start = max(0, selected - usable + 1)
    for row, note in enumerate(notes[start : start + usable], start=1):
        idx = start + row - 1
        marker = "> " if idx == selected else "  "
        line = f"{marker}{note.title} [{note.category}] {note.relpath}"
        attr = curses.A_BOLD if idx == selected else curses.A_NORMAL
        stdscr.addnstr(row, 0, line, width - 1, attr)
    stdscr.addnstr(height - 1, 0, f"{len(notes)} result(s)", width - 1, curses.A_REVERSE)
    stdscr.refresh()


def italic_attr() -> int:
    return getattr(curses, "A_ITALIC", curses.A_UNDERLINE)


def parse_inline(text: str, base_attr: int, link_attr: int) -> list[Span]:
    spans: list[Span] = []
    i = 0
    while i < len(text):
        if text.startswith("[[", i):
            end = text.find("]]", i + 2)
            if end != -1:
                raw_target = text[i + 2 : end]
                target, _, label = raw_target.partition("|")
                display = label or target
                spans.append(Span(display, base_attr | link_attr, target.strip()))
                i = end + 2
                continue
        if text.startswith("[", i):
            match = re.match(r"\[([^\]]+)\]\(([^)]+)\)", text[i:])
            if match:
                label, target = match.groups()
                spans.append(Span(label, base_attr | link_attr, target.strip()))
                i += match.end()
                continue
        if text.startswith("**", i):
            end = text.find("**", i + 2)
            if end != -1:
                spans.extend(parse_inline(text[i + 2 : end], base_attr | curses.A_BOLD, link_attr))
                i = end + 2
                continue
        if text[i] in {"*", "_"}:
            marker = text[i]
            if i + 1 < len(text) and text[i + 1] == marker:
                spans.append(Span(marker, base_attr))
                i += 1
                continue
            end = text.find(marker, i + 1)
            if end != -1 and end > i + 1:
                spans.extend(parse_inline(text[i + 1 : end], base_attr | italic_attr(), link_attr))
                i = end + 1
                continue
        if text.startswith("`", i):
            end = text.find("`", i + 1)
            if end != -1:
                spans.append(Span(text[i + 1 : end], base_attr | curses.A_DIM))
                i = end + 1
                continue

        next_positions = [
            pos
            for pos in (
                text.find("[[", i + 1),
                text.find("[", i + 1),
                text.find("**", i + 1),
                text.find("*", i + 1),
                text.find("_", i + 1),
                text.find("`", i + 1),
            )
            if pos != -1
        ]
        next_pos = min(next_positions) if next_positions else len(text)
        spans.append(Span(text[i:next_pos], base_attr))
        i = next_pos
    return spans


def wrap_spans(spans: list[Span], width: int) -> list[RenderLine]:
    if width <= 1:
        return [RenderLine(tuple(spans))]

    lines: list[RenderLine] = []
    current: list[Span] = []
    current_width = 0

    def flush() -> None:
        nonlocal current, current_width
        lines.append(RenderLine(tuple(current)))
        current = []
        current_width = 0

    for span in spans:
        remaining = span.text
        while remaining:
            room = width - current_width
            if room <= 0:
                flush()
                room = width
            chunk = remaining[:room]
            current.append(Span(chunk, span.attr, span.target))
            current_width += len(chunk)
            remaining = remaining[room:]
            if current_width >= width and remaining:
                flush()
    if current or not lines:
        flush()
    return lines


def render_note_lines(
    note: Note,
    width: int,
    link_attr: int,
    backlink_index: dict[str, list[Note]],
) -> list[RenderLine]:
    lines: list[RenderLine] = [
        RenderLine((Span(note.title, curses.A_BOLD),)),
        RenderLine((Span(f"Path: {note.relpath}", curses.A_DIM),)),
        RenderLine((Span(f"Category: {note.category}", curses.A_DIM),)),
        RenderLine((Span(f"Topics: {', '.join(note.topics) if note.topics else '-'}", curses.A_DIM),)),
        RenderLine((Span(f"Tags: {', '.join(note.tags) if note.tags else '-'}", curses.A_DIM),)),
        RenderLine(()),
    ]
    in_code = False
    for raw in note.body.splitlines():
        if not raw.strip():
            lines.append(RenderLine(()))
            continue
        if raw.strip().startswith("```"):
            in_code = not in_code
            lines.append(RenderLine((Span(raw, curses.A_DIM),)))
            continue
        if in_code:
            lines.extend(wrap_spans([Span(raw, curses.A_DIM)], max(20, width - 1)))
            continue
        heading = re.match(r"^(#{1,6})\s+(.*)$", raw)
        if heading:
            level, title = heading.groups()
            prefix = "  " * (len(level) - 1)
            lines.extend(wrap_spans(parse_inline(prefix + title, curses.A_BOLD, link_attr), max(20, width - 1)))
            continue
        lines.extend(wrap_spans(parse_inline(raw, curses.A_NORMAL, link_attr), max(20, width - 1)))

    backlinks = backlink_index.get(note.relpath, [])
    if backlinks:
        lines.append(RenderLine(()))
        lines.append(RenderLine((Span("Backlinks", curses.A_BOLD),)))
        for linked_note in backlinks:
            spans = [
                Span("- ", curses.A_NORMAL),
                Span(linked_note.title, curses.A_NORMAL | link_attr, linked_note.relpath),
                Span(f" ({linked_note.relpath})", curses.A_DIM),
            ]
            lines.extend(wrap_spans(spans, max(20, width - 1)))
    return lines


def draw_render_line(
    stdscr: curses.window,
    row: int,
    line: RenderLine,
    width: int,
    link_start_index: int,
    selected_link: int,
) -> list[VisibleLink]:
    visible_links: list[VisibleLink] = []
    col = 0
    for span in line.spans:
        if col >= width - 1:
            break
        attr = span.attr
        if span.target is not None:
            link_index = link_start_index + len({link.index for link in visible_links})
            if link_index == selected_link:
                attr |= curses.A_REVERSE
            visible_links.append(VisibleLink(row, col, min(width - 1, col + len(span.text)), span.target, link_index))
        stdscr.addnstr(row, col, span.text, max(0, width - 1 - col), attr)
        col += len(span.text)
    return visible_links


def count_links(lines: list[RenderLine]) -> int:
    return sum(1 for line in lines for span in line.spans if span.target is not None)


def link_target_by_index(lines: list[RenderLine], selected_link: int) -> str | None:
    index = 0
    for line in lines:
        for span in line.spans:
            if span.target is None:
                continue
            if index == selected_link:
                return span.target
            index += 1
    return None


def open_link(target: str, note_index: dict[str, Note]) -> Note | None:
    return resolve_link(target, note_index)


def draw_note(
    stdscr: curses.window,
    start_note: Note,
    note_index: dict[str, Note],
    backlink_index: dict[str, list[Note]],
) -> None:
    note = start_note
    back_stack: list[Note] = []
    offset = 0
    selected_link = 0
    link_attr = curses.A_UNDERLINE | curses.A_BOLD

    while True:
        height, width = stdscr.getmaxyx()
        lines = render_note_lines(note, width, link_attr, backlink_index)
        total_links = count_links(lines)
        if total_links == 0:
            selected_link = -1
        elif selected_link < 0 or selected_link >= total_links:
            selected_link = 0
        stdscr.erase()
        header = "Enter open link | Tab next link | b back | Esc list | up/down scroll | q quit"
        stdscr.addnstr(0, 0, header, width - 1, curses.A_REVERSE)
        visible_links: list[VisibleLink] = []
        link_base = 0
        for line_index, line in enumerate(lines[:offset]):
            link_base += sum(1 for span in line.spans if span.target is not None)
        for row, line in enumerate(lines[offset : offset + height - 2], start=1):
            line_links = draw_render_line(stdscr, row, line, width, link_base, selected_link)
            visible_links.extend(line_links)
            link_base += sum(1 for span in line.spans if span.target is not None)
        footer = f"{note.title} | line {offset + 1}/{max(1, len(lines))} | links {max(0, selected_link + 1)}/{total_links}"
        stdscr.addnstr(height - 1, 0, footer, width - 1, curses.A_REVERSE)
        stdscr.refresh()
        key = stdscr.getch()
        if key in (ord("q"),):
            raise SystemExit
        if key in (27,):
            return
        if key in (ord("b"),):
            if back_stack:
                note = back_stack.pop()
                offset = 0
                selected_link = 0
            else:
                return
        if key in (9,):
            if total_links:
                selected_link = (selected_link + 1) % total_links
        if key in (10, 13):
            target = link_target_by_index(lines, selected_link)
            if target is not None:
                next_note = open_link(target, note_index)
                if next_note is not None:
                    back_stack.append(note)
                    note = next_note
                    offset = 0
                    selected_link = 0
            elif not total_links:
                return
        if key in (curses.KEY_DOWN, ord("j")):
            offset = min(max(0, len(lines) - 1), offset + 1)
        if key in (curses.KEY_UP, ord("k")):
            offset = max(0, offset - 1)
        if key == curses.KEY_MOUSE:
            try:
                _, mx, my, _, button_state = curses.getmouse()
            except curses.error:
                continue
            if not button_state & curses.BUTTON1_CLICKED:
                continue
            clicked = next((link for link in visible_links if link.row == my and link.start <= mx < link.end), None)
            if clicked is None:
                continue
            next_note = open_link(clicked.target, note_index)
            if next_note is not None:
                back_stack.append(note)
                note = next_note
                offset = 0
                selected_link = 0


def prompt(stdscr: curses.window, label: str) -> str:
    height, width = stdscr.getmaxyx()
    curses.echo()
    stdscr.addnstr(height - 1, 0, " " * (width - 1), width - 1)
    stdscr.addnstr(height - 1, 0, label, width - 1, curses.A_REVERSE)
    stdscr.refresh()
    raw = stdscr.getstr(height - 1, min(len(label), width - 1), max(1, width - len(label) - 1))
    curses.noecho()
    return raw.decode("utf-8", errors="replace").strip()


def choose_mode(current: str) -> str:
    modes = ["keyword", "topic", "category", "tag"]
    return modes[(modes.index(current) + 1) % len(modes)] if current in modes else "keyword"


def run_curses(stdscr: curses.window, all_notes: list[Note]) -> None:
    curses.use_default_colors()
    stdscr.keypad(True)
    curses.mousemask(curses.BUTTON1_CLICKED)
    mode = "keyword"
    query = ""
    notes = all_notes
    note_index = build_note_index(all_notes)
    backlink_index = build_backlink_index(all_notes, note_index)
    selected = 0

    while True:
        if selected >= len(notes):
            selected = max(0, len(notes) - 1)
        draw_list(stdscr, notes, selected, mode, query)
        key = stdscr.getch()
        if key in (ord("q"), 27):
            return
        if key in (curses.KEY_DOWN, ord("j")) and notes:
            selected = min(len(notes) - 1, selected + 1)
        elif key in (curses.KEY_UP, ord("k")) and notes:
            selected = max(0, selected - 1)
        elif key in (ord("m"),):
            mode = choose_mode(mode)
            notes = filter_notes(all_notes, mode, query)
            selected = 0
        elif key in (ord("/"),):
            query = prompt(stdscr, f"{mode} search: ")
            notes = filter_notes(all_notes, mode, query)
            selected = 0
        elif key in (ord("c"),):
            mode = "category"
            query = prompt(stdscr, "category search: ")
            notes = filter_notes(all_notes, mode, query)
            selected = 0
        elif key in (ord("t"),):
            mode = "topic"
            query = prompt(stdscr, "topic search: ")
            notes = filter_notes(all_notes, mode, query)
            selected = 0
        elif key in (ord("r"),):
            query = ""
            notes = all_notes
            selected = 0
        elif key in (10, 13) and notes:
            draw_note(stdscr, notes[selected], note_index, backlink_index)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Browse and search the Codex Brain Obsidian vault.")
    parser.add_argument("--vault", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--mode", choices=["keyword", "topic", "category", "tag"], default="keyword")
    parser.add_argument("--query", default="")
    parser.add_argument("--list", action="store_true", help="Print search results without curses.")
    args = parser.parse_args(argv)

    vault = args.vault.resolve()
    if not vault.exists():
        print(f"vault not found: {vault}", file=sys.stderr)
        return 2

    notes = load_notes(vault)
    if args.list or not sys.stdout.isatty() or os.environ.get("TERM") in (None, "dumb"):
        return noninteractive(notes, args.mode, args.query)

    curses.wrapper(run_curses, notes)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
