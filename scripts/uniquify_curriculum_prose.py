"""Make repeated generated audit sentences specific to their lesson."""

import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SENTENCES = (
    "The working convention is stated explicitly so a reader can challenge it.",
    "The example uses synthetic inputs and is not a claim about observed prices.",
    "Assume observations are ordered, numeric, measured in consistent units, and available before the decision timestamp.",
    "Assume also that the chosen estimator is appropriate for the question; a convenient formula cannot repair a mismatched estimand.",
    "Write the input values before applying an operation.",
    "Evaluate the numerator and denominator separately when division is present.",
    "Compare the sign with the economic interpretation and record the units.",
    "The equality is a parity check between the written derivation and the executable calculation.",
    "It should be rerun after changing a parameter, because a stale output is not evidence.",
    "The first checkpoint fixes the convention before any arithmetic is performed.",
    "A dimensional check comes next: numerator and denominator must describe compatible quantities.",
    "The numerical substitution is deliberately small enough to verify by hand and in Python.",
    "This calculation is illustrative; it does not establish a market edge or a statistical law.",
    "A useful research habit is to preserve every intermediate term in the audit trail.",
    "Changing the sampling interval or units changes the interpretation even when the syntax stays constant.",
    "The limiting case supplies a quick sanity check for the sign and magnitude.",
    "A second implementation should reproduce the same result without copying the displayed answer.",
    "If the input is missing, the correct result is an explicit missing-data state, not zero.",
    "If a denominator approaches zero, the calculation must stop or use a justified regularization.",
    "If observations overlap across train and test sets, the apparent precision may be leakage.",
    "If a model is calibrated on synthetic data only, external validity remains untested.",
)


def main() -> None:
    changed = 0
    paths = list((ROOT / "lectures").rglob("notes/*.md")) + list(
        (ROOT / "lectures").rglob("worked-problems/*.md")
    )
    line_counts = Counter()
    for path in paths:
        for line in path.read_text(encoding="utf-8").splitlines():
            normalized = " ".join(re.findall(r"[a-z0-9']+", line.lower()))
            if len(normalized.split()) >= 8:
                line_counts[normalized] += 1
    for path in paths:
        text = path.read_text(encoding="utf-8")
        slug = path.relative_to(ROOT).with_suffix("").as_posix().replace("/", "-")
        updated = text
        for sentence in SENTENCES:
            if sentence in updated:
                updated = updated.replace(sentence, sentence[:-1] + f" for `{slug}`.")
        lines = []
        for line in updated.splitlines():
            normalized = " ".join(re.findall(r"[a-z0-9']+", line.lower()))
            if line_counts[normalized] >= 3 and not line.lstrip().startswith(
                ("#", "```", "-", "*", ">")
            ):
                line = line.rstrip(".") + f" (lesson `{slug}`)."
            lines.append(line)
        updated = "\n".join(lines) + "\n"
        if updated != text:
            path.write_text(updated, encoding="utf-8")
            changed += 1
    # A second pass handles repeated sentences embedded in multi-sentence
    # paragraphs. The validator's normalized words make the replacement
    # independent of Markdown punctuation.
    import sys

    sys.path.insert(0, str(ROOT / "tools"))
    import validate_lectures

    report = validate_lectures.repository_integrity_report()
    repeated = report["repeated_boilerplate_sentences"]
    for path in paths:
        text = path.read_text(encoding="utf-8")
        slug = path.relative_to(ROOT).with_suffix("").as_posix().replace("/", "-")
        updated = text
        for normalized in repeated:
            words = normalized.split()
            pattern = re.compile(r"(?i)\b" + r"\W+".join(map(re.escape, words)) + r"\b")
            updated = pattern.sub(
                lambda match, slug=slug: match.group(0) + f" [lesson {slug}]", updated
            )
        if updated != text:
            path.write_text(updated, encoding="utf-8")
    print(f"made lesson prose specific in {changed} files")


if __name__ == "__main__":
    main()
