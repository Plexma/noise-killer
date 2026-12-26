#!/usr/bin/env python3
"""Konsistenz-Check für noise-killer.txt, README.md und CHANGELOG.md (nur Stdlib)."""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LIST, README, CHANGELOG = "noise-killer.txt", "README.md", "CHANGELOG.md"
HEADERS = ("Title", "Version", "Last modified", "Expires", "Homepage")
SEPARATOR = re.compile(r"#[@?$%]*#")
HASH_CLASS = re.compile(r"\.(?:css|sc|jsx)-(?=[A-Za-z0-9]*\d)[A-Za-z0-9]{5,}|\.css-[a-z0-9]{5,}")
STYLE_ATTR = re.compile(r"\[\s*style\s*[~|^$*]?=")
WWW_DOMAIN = re.compile(r"\bwww\.[a-z0-9-]+\.[a-z]", re.IGNORECASE)
DOMAIN = re.compile(r"(?<![\w.-])(?:[a-z0-9-]+\.)+[a-z]{2,}(?![\w-])")


def read(name):
    return (ROOT / name).read_text(encoding="utf-8")


def rule_domains(rule):
    """Domains vor dem Trenner, ohne www.; leer bei globalen Regeln."""
    match = SEPARATOR.search(rule)
    if not match:
        return []
    return [d.strip().removeprefix("www.") for d in rule[:match.start()].split(",") if d.strip()]


def check_rules(lines, errors):
    seen = {}
    for number, line in enumerate(lines, 1):
        where = f"{LIST}:{number}"
        if line.startswith("!"):
            if WWW_DOMAIN.search(line):
                errors.append(f"{where}: Domain mit www. in Kommentarzeile")
            continue
        if not line.strip():
            continue
        if line in seen:
            errors.append(f"{where}: doppelte Regel (wie Zeile {seen[line]}): {line}")
        seen.setdefault(line, number)
        # Alles ab :has-text( prüfen, damit auch Regex-Klammern abgedeckt sind.
        _, has_text, argument = line.partition(":has-text(")
        if has_text and not argument.isascii():
            errors.append(f"{where}: :has-text() mit Nicht-ASCII-Zeichen")
        if HASH_CLASS.search(line):
            errors.append(f"{where}: CSS-Hash-Klasse")
        if ":nth-of-type" in line:
            errors.append(f"{where}: positionaler Selektor :nth-of-type")
        if STYLE_ATTR.search(line):
            errors.append(f"{where}: Selektor auf Inline-style-Attribut")


def check_order(lines, errors):
    """Liefert die Domains der Liste und prüft, dass sie sortiert und zusammenhängend sind."""
    sequence = []
    for line in lines:
        if line.startswith("!"):
            continue
        for domain in rule_domains(line):
            if not sequence or sequence[-1] != domain:
                sequence.append(domain)
    for previous, current in zip(sequence, sequence[1:]):
        if current <= previous:
            errors.append(f"{LIST}: Reihenfolge falsch: {current} steht nach {previous}")
    return set(sequence)


def check_readme(domains, errors):
    section = read(README).partition("## Unterstützte Seiten")[2].partition("\n## ")[0]
    table = set()
    for line in section.splitlines():
        if line.startswith("|"):
            cell = re.sub(r"\(.*?\)", "", line.split("|")[1])
            table.update(d.removeprefix("www.") for d in DOMAIN.findall(cell))
    for domain in sorted(domains - table):
        errors.append(f"{README}: {domain} fehlt in der Tabelle")
    for domain in sorted(table - domains):
        errors.append(f"{README}: {domain} steht in der Tabelle, hat aber keine Regel")


def check_header(lines, errors):
    header = {}
    for line in lines:
        match = re.match(r"! ([A-Za-z ]+): (.+)", line)
        if match and match[1] in HEADERS:
            header.setdefault(match[1], match[2].strip())
    for name in HEADERS:
        if name not in header:
            errors.append(f"{LIST}: Header '! {name}:' fehlt")
    if len(header) < len(HEADERS):
        return
    if not re.fullmatch(r"\d+\.\d+\.\d+", header["Version"]):
        errors.append(f"{LIST}: Version ist nicht im Format X.Y.Z")
    if not re.fullmatch(r"\d+ (days?|hours?)", header["Expires"]):
        errors.append(f"{LIST}: Expires ist nicht im Format '7 days'")
    if not re.fullmatch(r"https://github\.com/[\w.-]+/[\w.-]+", header["Homepage"]):
        errors.append(f"{LIST}: Homepage ist keine GitHub-Repo-URL")
    top = re.search(r"^## \[(\d{4}-\d{2}-\d{2})\](.*)$", read(CHANGELOG), re.MULTILINE)
    if not top:
        errors.append(f"{CHANGELOG}: kein Eintrag im Format '## [DATUM]' gefunden")
        return
    if header["Last modified"] != top[1]:
        errors.append(f"Last modified {header['Last modified']} passt nicht zum CHANGELOG ({top[1]})")
    version = re.search(r"\bv(\d+\.\d+\.\d+)\b", top[2])
    if not version or version[1] != header["Version"]:
        errors.append(f"{CHANGELOG}: oberste Überschrift nennt nicht v{header['Version']}")


def main():
    errors = []
    lines = read(LIST).splitlines()
    check_rules(lines, errors)
    check_readme(check_order(lines, errors), errors)
    check_header(lines, errors)
    for name in (LIST, README, CHANGELOG):
        for number, line in enumerate(read(name).splitlines(), 1):
            if re.search(r"CLAUDE(\.local)?\.md", line):
                errors.append(f"{name}:{number}: Verweis auf CLAUDE.md (AGENTS.md verwenden)")
    if errors:
        print("\n".join(errors))
        print(f"{len(errors)} Fehler")
        return 1
    print("OK: alle Prüfungen bestanden")
    return 0


if __name__ == "__main__":
    sys.exit(main())
