<p align="center"><img src="https://capsule-render.vercel.app/api?type=waving&color=0:111827,100:be123c&height=180&section=header&text=reduced-motion-audit&fontSize=38&fontColor=ffffff&animation=fadeIn" alt="Animated wave header"/></p>
<p align="center"><img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=22&duration=3000&pause=900&color=14B8A6&center=true&vCenter=true&width=720&lines=Audit+CSS+motion+declarations;Check+reduced-motion+coverage" alt="Animated typing title"/></p>
<p align="center"><img src="https://img.shields.io/github/license/CyberLoop-dev/reduced-motion-audit" alt="License"/> <img src="https://img.shields.io/github/languages/top/CyberLoop-dev/reduced-motion-audit" alt="Language"/> <img src="https://img.shields.io/github/stars/CyberLoop-dev/reduced-motion-audit?style=flat" alt="Stars"/> <img src="https://img.shields.io/github/last-commit/CyberLoop-dev/reduced-motion-audit" alt="Last commit"/></p>
<p align="center"><img src="assets/mark.svg" width="112" alt="Project mark"/></p>

# 🧭 Overview
A read-only Python CSS scanner that flags animation, transition, and smooth-scroll declarations outside prefers-reduced-motion reduce blocks. It is a lightweight heuristic, not a full CSS parser: it tracks brace nesting and recognizes common motion properties inside explicit reduced-motion media blocks. Review findings manually before changing styles.

# ✨ Features
- 🔎 Scans CSS files or directories recursively
- 🎞️ Finds common animation, transition, and smooth-scroll declarations
- ♿ Recognizes declarations nested in `prefers-reduced-motion: reduce` media blocks
- 📄 Prints file and line numbers or JSON
- 🛡️ Reads files only and never rewrites stylesheets

# 🎬 Demo
```bash
reduced-motion-audit examples
```
The sample stylesheet contains one unguarded motion declaration and one reduced-motion override. No hosted demo is provided.

# 🚀 Quick Start
Requires Python 3.10+.
```bash
python -m venv .venv
# Windows PowerShell: .venv\Scripts\Activate.ps1
# macOS/Linux: source .venv/bin/activate
python -m pip install -e .
reduced-motion-audit path/to/styles
```
Exit code is 1 when findings exist, 0 when clean, and 2 for input errors.

# 🧰 Tech Stack
- 🐍 Python 3.10+
- 📦 Standard library only
- ♿ Static accessibility review

# 🗂️ Folder Structure
```text
src/reduced_motion_audit/  scanner and CLI
examples/                  sample CSS fixture
tests/                     scanner tests
assets/                    custom SVG mark
```

# 🗺️ Roadmap
- [ ] Add support for CSS custom-property motion tokens
- [ ] Improve handling of nested and multiline at-rules
- [ ] Add an optional SARIF report format

# 🤝 Contributing
Issues and pull requests are welcome. Treat findings as review hints, document parser limitations, and add fixtures for new CSS patterns.

# 📄 License
MIT License. See [LICENSE](LICENSE).

<p align="center"><img src="https://capsule-render.vercel.app/api?type=waving&color=0:be123c,100:111827&height=100&section=footer" alt="Animated wave footer"/></p>
