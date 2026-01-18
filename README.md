# Lisette Skills

A Python implementation of the [Agent Skills](https://agentskills.io) standard for use with [Lisette](https://lisette.answer.ai/).

## Overview

This repository provides a `skill()` function that allows Lisette (or any LLM agent) to discover, activate, and use bundled skills. Skills are reusable capabilities that extend an agent's abilities with specialized knowledge, tools, and workflows.

## Quick Start

```python
from lisette import Chat
import agent_skills

agent_skills.skills_dir = Path('skills')

chat = Chat(
    model='your-model',
    tools=[agent_skills.skill],
    sp=agent_skills.SKILL_SYSTEM_PROMPT
)

chat("Create a .docx file with a poem about AI")
```

## Skill API

The `skill()` function supports these actions:

- `skill(action="list")` - List all available skills
- `skill(action="activate", name="skill-name")` - Load a skill's instructions
- `skill(action="read", path="relative/path")` - Read a file from the active skill
- `skill(action="run", path="script.py", args=[...], cwd="...")` - Execute a skill script
- `skill(action="write", output_path="filename", content="...")` - Write output files

## Available Skills (from Anthropic's Agent Skills repo with acknowledgement)

| Skill | Description |
|-------|-------------|
| `docx` | Create, edit, and analyze Word documents |
| `pdf` | Extract, create, merge, split PDFs and fill forms |
| `pptx` | Create and edit PowerPoint presentations |
| `xlsx` | Create, edit, and analyze spreadsheets |
| `algorithmic-art` | Create generative art with p5.js |
| `canvas-design` | Create visual designs as PNG/PDF |
| `frontend-design` | Build production-grade web interfaces |
| `webapp-testing` | Test web apps with Playwright |
| `slack-gif-creator` | Create animated GIFs for Slack |
| `doc-coauthoring` | Structured documentation workflow |
| `internal-comms` | Internal communications templates |
| `brand-guidelines` | Apply Anthropic brand styling |
| `theme-factory` | Apply themes to artifacts |
| `mcp-builder` | Build MCP servers |
| `skill-creator` | Create new skills |
| `web-artifacts-builder` | Build complex React artifacts |

## Dependencies

Since skills run locally (not on Anthropic's servers), you need to install their dependencies. Missing packages will cause errors or agent confusion.

### Python Packages

Install with pip:

```bash
pip install -r requirements.txt
```

Or manually:

```bash
pip install pypdf pdf2image Pillow openpyxl defusedxml python-pptx imageio numpy playwright pyyaml frontmatter
```

### Node.js Packages

Some skills (docx creation, pptx) require Node.js packages:

```bash
npm install docx pptxgenjs playwright sharp
```

### System Tools

Several skills require system binaries:

| Tool | Purpose | Install (macOS) | Install (Linux) |
|------|---------|-----------------|-----------------|
| LibreOffice | Document conversion | `brew install --cask libreoffice` | `apt install libreoffice` |
| Pandoc | Markdown conversion | `brew install pandoc` | `apt install pandoc` |
| Poppler | PDF to images | `brew install poppler` | `apt install poppler-utils` |

### Playwright Browsers

For webapp-testing skill:

```bash
playwright install chromium
```

## Troubleshooting

**"Module not found" errors**: Install the missing Python package with `pip install <package>`

**"Command not found" errors**: Install the missing system tool (LibreOffice, Pandoc, etc.)

**Script execution fails**: Check that Node.js is installed and the required npm packages are available

## Third-Party Notices

The skills in the `skills/` directory are derived from [Anthropic's Skills repository](https://github.com/anthropics/skills). These skills include third-party components with their own licenses.

See [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) for complete attribution and license information, including:

- **BSD 2-Clause License**: imageio, imageio-ffmpeg
- **GNU GPL v3.0**: FFmpeg
- **MIT-CMU License (HPND)**: Pillow
- **SIL Open Font License v1.1**: Various fonts (Arsenal SC, JetBrains Mono, Work Sans, etc.)

By using this software, you agree to comply with all applicable third-party license terms.

## License

The `agent_skills.py` implementation is provided as-is. The skills themselves retain their original licenses as specified in each skill's `LICENSE.txt` file and the [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).
