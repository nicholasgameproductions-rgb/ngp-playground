"""Count merged public PRs using GitHub's unauthenticated search API."""
import argparse
import json
import re
from urllib.error import HTTPError
from urllib.parse import urlencode
from urllib.request import Request, urlopen


def progress(count):
    for threshold, name in [(2, "base"), (16, "bronze"), (128, "silver"), (1024, "gold")]:
        if count < threshold:
            return f"{threshold - count} to {name}"
    return "gold threshold reached"


def merged(login):
    if not re.fullmatch(r"[a-zA-Z0-9][a-zA-Z0-9-]{0,38}", login):
        raise ValueError("Enter a GitHub username without @")
    query = urlencode({"q": f"is:pr is:merged author:{login}", "per_page": 1})
    request = Request("https://api.github.com/search/issues?" + query,
                      headers={"Accept": "application/vnd.github+json",
                               "User-Agent": "NGP-Playground-PR-Tracker"})
    with urlopen(request, timeout=12) as response:
        data = json.load(response)
    if data.get("incomplete_results", True):
        raise ValueError("Incomplete GitHub search. Try again later.")
    return data["total_count"]


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("login")
    args = parser.parse_args()
    try:
        total = merged(args.login)
    except HTTPError as exc:
        parser.error(f"GitHub returned HTTP {exc.code}. Check the login or retry later.")
    except (ValueError, OSError, KeyError) as exc:
        parser.error(str(exc))
    print(f"{total} public merged PRs. Pull Shark estimate: {progress(total)}.")
