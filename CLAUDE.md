# Rules for AI agents working in this project

Two AI agents (Opus and Neon) work on the same story here, in separate sessions. Neither agent remembers the other's conversation; **only files carry information between them.**

## At the start of every session
1. Read `canon/decisions.md`. It is the owner's current set of decisions. Never contradict it.
2. Read `canon/glossary.md` and use its names.
3. Read the other agent's `handoff.md` (`opus/handoff.md` or `neon/handoff.md`), if it exists.

## Where to write
- **Write only in your own folder:** Opus in `opus/`, Neon in `neon/`. You may read anything.
- **Never edit `canon/` without the owner's explicit approval** in the current conversation. Propose canon changes in your `handoff.md` under "Proposed for canon".
- Keep your file suffix: `-opus` / `_opus` or `-neon` / `_neon`.
- Scripts go in `<agent>/scripts/`, and data in `<agent>/data/`. Scripts must find their data relative to their own location.

## At the end of a session
- Update your `handoff.md`: what changed, which files, and anything that affects the other agent.
- If the owner made a decision, record it in `canon/decisions.md` (that is the owner's approval) with the date.
- Suggest a git commit; don't commit unless the owner asks. Start the commit message with your agent name, e.g. `opus: ...`.
