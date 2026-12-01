from pathlib import Path
import re

MOTION = re.compile(r"\\b(animation(?:-[a-z-]+)?|transition(?:-[a-z-]+)?|scroll-behavior)\\s*:", re.I)
SMOOTH = re.compile(r"\\bscroll-behavior\\s*:\\s*smooth\\b", re.I)
REDUCE = re.compile(r"prefers-reduced-motion\\s*:\\s*reduce", re.I)


def scan_css(path: Path) -> list[dict]:
    findings = []
    depth = 0
    reduce_depths = []
    for line_number, line in enumerate(path.read_text(encoding="utf-8", errors="replace").splitlines(), start=1):
        in_reduce = any(depth >= marker for marker in reduce_depths)
        if REDUCE.search(line) and "{" in line:
            depth += line.count("{") - line.count("}")
            reduce_depths.append(depth)
            continue
        match = MOTION.search(line)
        if match and not in_reduce:
            property_name = match.group(1).lower()
            if property_name != "scroll-behavior" or SMOOTH.search(line):
                findings.append({"file": str(path), "line": line_number, "property": property_name, "text": line.strip()})
        depth += line.count("{") - line.count("}")
        reduce_depths = [marker for marker in reduce_depths if depth >= marker]
    return findings


def scan_paths(paths: list[Path]) -> list[dict]:
    files = []
    for path in paths:
        if path.is_file() and path.suffix.lower() == ".css":
            files.append(path)
        elif path.is_dir():
            files.extend(sorted(path.rglob("*.css")))
    findings = []
    for file in sorted(set(files)):
        findings.extend(scan_css(file))
    return findings
