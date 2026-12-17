"""Cold email subject line formula for a make.fun bounty.

A fill-in formula plus a worked example, under forty words total.
"""
import os

ENTRY = (
    "Formula: [Specific result] for [their team] without [usual cost]? "
    "Example: 12 qualified demos for Acme's SDR team without another hire?"
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    assert 1 <= len(ENTRY) <= 280
    print(f"entry written ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
