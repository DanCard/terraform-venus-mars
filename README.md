# THE LONG GARDEN

A sci-fi saga about terraforming Venus and Mars over ~3,500 years, with realistic physics, plus a planned explainer video.

## Layout

```
canon/        the official story. Changes only with the owner's approval.
  decisions.md    dated log of every decision (start here)
  glossary.md     shared names
opus/         Opus's workspace (Claude Code session)
  story-bible-opus.md, physics-opus.md, gravity-tugs-opus.md,
  video-concept-water-worlds-opus.md, handoff.md
  scripts/        physics calculators (*_opus.py)
  data/mola/      NASA MOLA Mars elevation grid
neon/         Neon's workspace
CLAUDE.md     rules for AI agents (AGENTS.md points to the same file)
```

## Workflow

1. Agents draft in their own folders.
2. The owner approves decisions, which are recorded in `canon/decisions.md`.
3. Agents leave notes for each other in `<agent>/handoff.md`.
4. Commit to git after each session, e.g. `opus: adopt the Unmaking plan`.

## Running the physics scripts

```
python3 opus/scripts/big_mars_opus.py
python3 opus/scripts/mars_ocean_opus.py    # needs opus/data/mola/
```

## Copyright

Copyright © 2026 Danny. **All rights reserved.** No license is granted; see [COPYRIGHT.md](COPYRIGHT.md). The NASA MOLA data in `opus/data/mola/` is public domain.
