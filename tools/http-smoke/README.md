# HTTP smoke check

Use after starting a local preview or dashboard. Requires Python 3.10+ and a running HTTP service on loopback. Makes a read-only GET request with a bounded response read and refuses redirects. Writes no files.

```sh
python3 tools/http-smoke/check.py http://127.0.0.1:8000/api/projects --contains example-project
```

Exit 0 means the exact route returned HTTP 200 and, if provided, the response contains the expected text. If another checkout can serve the same marker, include a project or build-specific marker. Check browser rendering and the user journey separately when relevant.

Run the tests with `python3 -m unittest discover -s tools/http-smoke`.
