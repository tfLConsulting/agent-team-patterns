# Optional tools

Use the project's own tool where it serves the same purpose. Catalog entries declare what they require, what they inspect or change, and how to verify a result.

| Tool | Applies to | What it checks |
| --- | --- | --- |
| [Guide installer](install-guide/README.md) | Python 3.10+ and Git | Copies the standalone adoption guide into a new or existing worktree |
| [HTTP smoke check](http-smoke/README.md) | Python 3.10+ and a loopback HTTP service | A particular route responds and, optionally, identifies the expected application or content |
