"""Check one route on a local HTTP service."""

import argparse
from http.client import HTTPConnection, HTTPException
from urllib.parse import urlsplit

MAX_BODY = 1024 * 1024


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("url")
    parser.add_argument("--contains", help="Expected UTF-8 text within the first MiB")
    args = parser.parse_args()

    try:
        url = urlsplit(args.url)
        port = url.port
    except ValueError as exc:
        parser.error(str(exc))
    if (
        url.scheme != "http"
        or url.hostname not in {"127.0.0.1", "::1"}
        or url.username is not None
        or url.fragment
        or port == 0
    ):
        parser.error("use a loopback HTTP URL with no credentials or fragment")

    path = url.path or "/"
    if url.query:
        path += "?" + url.query
    connection = HTTPConnection(url.hostname, port=port, timeout=5)
    try:
        connection.request("GET", path)
        response = connection.getresponse()
        if response.status != 200:
            print(f"FAIL {args.url} returned HTTP {response.status}")
            return 1
        if args.contains is not None and args.contains.encode() not in response.read(
            MAX_BODY
        ):
            print(f"FAIL {args.url} did not return the expected text")
            return 1
    except (OSError, HTTPException, ValueError) as exc:
        print(f"FAIL {args.url}: {exc}")
        return 1
    finally:
        connection.close()

    print(f"OK {args.url}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
