---
tags:
  - group/tools
  - tool/docker
  - ops
---

# Docker

## Core ideas

- Images package filesystem state
- Containers run processes from images
- Bind mounts are live host files

## Practical habits

- Keep Dockerfiles deterministic
- Use small base images when practical
- Separate dependency install from source copy for better cache use
- Do not bake secrets into images

## Useful commands

- `docker ps`
- `docker images`
- `docker build -t name .`
- `docker run --rm image`
- `docker logs <container>`
- `docker exec -it <container> sh`

## Debugging

- Inspect environment variables
- Check exposed ports and bind addresses
- Verify volume mounts
- Confirm the process is actually running
