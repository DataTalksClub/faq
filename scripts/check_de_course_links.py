"""Check Data Engineering Zoomcamp GitHub links in FAQ records."""

import re
import subprocess
from collections import defaultdict
from pathlib import Path


FAQ_ROOT = Path(__file__).resolve().parents[1] / "_questions"
COURSE_LINK = re.compile(
    r"""https://github\.com/DataTalksClub/data-engineering-zoomcamp"""
    r"""(?:/[^\s<>()`"']*)?(?=$|[\s<>()`"'])""",
    re.IGNORECASE,
)


def main() -> int:
    sources = defaultdict(list)
    for path in sorted(FAQ_ROOT.rglob("*.md")):
        lines = path.read_text(encoding="utf-8").splitlines()
        for line_number, line in enumerate(lines, start=1):
            for match in COURSE_LINK.finditer(line):
                url = match.group().rstrip(".,").split("#", 1)[0]
                sources[url].append(f"{path.relative_to(FAQ_ROOT.parent)}:{line_number}")

    if not sources:
        print(f"No Data Engineering Zoomcamp GitHub links found under {FAQ_ROOT}")
        return 1

    failed = False
    for url, locations in sorted(sources.items()):
        result = subprocess.run(
            [
                "curl", "--silent", "--show-error", "--location", "--max-time", "15",
                "--retry", "2", "--retry-max-time", "30",
                "--output", "/dev/null", "--write-out", "%{http_code}", url,
            ],
            capture_output=True,
            text=True,
        )
        print(f"{result.stdout} {url}")
        if result.returncode or result.stdout != "200":
            failed = True
            for location in locations:
                print(f"  {location}")
            if result.stderr:
                print(result.stderr.strip())
    return int(failed)


if __name__ == "__main__":
    raise SystemExit(main())
