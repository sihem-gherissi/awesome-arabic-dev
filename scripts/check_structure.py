import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
CATEGORIES_DIR = ROOT / "categories"
EXPECTED_HEADER = "| Name | Focus | RTL/Arabic Support | License |"
LINK_PATTERN = re.compile(r"\[([^\]]+)\]\(([^)]+)\)")


def check_categories() -> list[str]:
    errors: list[str] = []
    if not CATEGORIES_DIR.is_dir():
        return ["Missing categories/ directory."]

    category_files = sorted(CATEGORIES_DIR.glob("*.md"))
    if not category_files:
        return ["No category markdown files found."]

    readme_text = (ROOT / "README.md").read_text(encoding="utf-8")

    for file_path in category_files:
        rel = f"categories/{file_path.name}"
        if rel not in readme_text:
            errors.append(f"README.md does not link to {rel}.")

        content = file_path.read_text(encoding="utf-8")
        if EXPECTED_HEADER not in content:
            errors.append(f"{rel} is missing expected table header.")

        if "[Back to index](../README.md)" not in content:
            errors.append(f"{rel} is missing back-to-index link.")

        for _, url in LINK_PATTERN.findall(content):
            if url.startswith("http") and " " in url:
                errors.append(f"{rel} contains malformed URL: {url}")

    return errors


def main() -> int:
    errors = check_categories()
    if errors:
        for err in errors:
            print(f"ERROR: {err}", file=sys.stderr)
        return 1
    print("Structure check passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
