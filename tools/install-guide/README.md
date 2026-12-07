# Install the adoption guide

Requires Python 3.10+, Git and a local Git worktree root. The checkout may be
empty or already in use. The installer writes one project-local Markdown
guide, preserves an existing guide, and leaves the Git index alone.

```sh
python3 tools/install-guide/install.py /path/to/project
```

Open the target's `PROJECT-ADOPTION.md` with the agent and ask it to follow the
applicable path. Keep the guide available during adoption. Once normal project
entry points carry the decisions, keep it only if repeated adoption work needs
it. Optional tools run from this library when they fit the project.
