"""Convert the payload syntax published by Loyalsoldier/clash-rules."""

import ipaddress
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

DOMAINS = {
    "apple", "direct", "gfw", "google", "greatfire", "icloud", "private",
    "proxy", "reject", "tld-not-cn",
}
NETWORKS = {"cncidr", "lancidr", "telegramcidr"}
EXPECTED = DOMAINS | NETWORKS | {"applications"}
DOMAIN = re.compile(r"[A-Za-z0-9_-]+(?:\.[A-Za-z0-9_-]+)*")


def match_item(name, item):
    if name in DOMAINS:
        suffix = item.startswith("+.")
        host = item[2:] if suffix else item
        if not DOMAIN.fullmatch(host):
            raise ValueError(f"unsupported domain: {item!r}")
        return ("domain_suffix" if suffix else "domain"), host.lower()
    if name in NETWORKS:
        if "/" not in item:
            raise ValueError(f"expected CIDR: {item!r}")
        return "ip_cidr", str(ipaddress.ip_network(item))
    kind, _, process = item.partition(",")
    if kind != "PROCESS-NAME" or not process or "," in process:
        raise ValueError(f"unsupported process rule: {item!r}")
    return "process_name", process


def convert(source, destination):
    fields = defaultdict(set)
    lines = source.read_text(encoding="utf-8-sig").splitlines()
    if not lines or lines[0].strip() != "payload:":
        raise ValueError(f"{source}: missing payload header")
    for number, line in enumerate(lines[1:], 2):
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        if not line.startswith("- "):
            raise ValueError(f"{source}:{number}: expected a list entry")
        item = line[2:].strip()
        if item.startswith("'") and item.endswith("'"):
            item = item[1:-1].replace("''", "'")
        try:
            key, value = match_item(source.stem, item)
        except ValueError as error:
            raise ValueError(f"{source}:{number}: {error}") from error
        fields[key].add(value)
    if not fields:
        raise ValueError(f"{source}: empty rule set")
    rule = {key: sorted(values) for key, values in sorted(fields.items())}
    data = {"version": 2, "rules": [rule]}
    destination.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")


def main(source, output):
    files = {p.stem for p in source.glob("*.txt")}
    if files != EXPECTED:
        raise ValueError(f"missing: {EXPECTED - files}, unexpected: {files - EXPECTED}")
    output.mkdir(parents=True, exist_ok=True)
    for name in sorted(files):
        convert(source / f"{name}.txt", output / f"{name}.json")


if __name__ == "__main__":
    main(Path(sys.argv[1]), Path(sys.argv[2]))
