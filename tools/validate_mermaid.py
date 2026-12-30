"""Standalone Mermaid and local image gate used by CI and contributors."""

from __future__ import annotations

from validate_lectures import validate_markdown_images, validate_mermaid_blocks


def main() -> int:
    errors = validate_mermaid_blocks() + validate_markdown_images()
    if errors:
        print("\n".join(errors))
        return 1
    print("validated Mermaid fences and Markdown image paths")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
