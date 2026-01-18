"""
Agent Skills for Lisette
A Python implementation of the Agent Skills standard (agentskills.io)
"""

from dataclasses import dataclass
from pathlib import Path
import subprocess
import frontmatter

# Configuration
skills_dir = Path('skills')
active_skill = None


@dataclass
class Skill:
    name: str
    description: str
    instructions: str
    path: Path

    def __repr__(self):
        return f"Skill(name={self.name!r}, description={self.description!r})"

    @classmethod
    def from_path(cls, path: Path):
        post = frontmatter.load(path / "SKILL.md")
        return cls(
            name=post.metadata['name'],
            description=post.metadata['description'],
            instructions=post.content,
            path=path
        )


def discover_skills(skills_dir):
    """Scan a directory for valid skills (folders containing SKILL.md)."""
    return [
        Skill.from_path(subdir)
        for subdir in skills_dir.iterdir()
        if subdir.is_dir() and (subdir / "SKILL.md").exists()
    ]


def skill(action: str, name: str | None = None, path: str | None = None, args: list[str] | None = None, cwd: str | None = None, content: str | None = None, output_path: str | None = None):
    '''
    Interact with agent skills.

    Args:
        action: The action to perform. One of:
            - "list": Return all available skills (no other args needed)
            - "activate": Activate a skill by name (requires `name`)
            - "read": Read a file from the active skill (requires `path`)
            - "run": Execute a script from the active skill (requires `path`, optional `args`, `cwd`)
            - "write": Write a file to user's directory (requires `output_path` and `content`)
        name: Skill name (required for "activate")
        path: Relative file/script path within the active skill (required for "read", "run")
        args: Command-line arguments to pass to the script (optional, only for "run")
        cwd: Working directory for script execution (optional, only for "run", defaults to current directory)
        content: File content to write (required for "write")
        output_path: Path for output files (required for "write"; relative paths resolve to cwd)

    Returns:
        - "list": List of Skill objects with name and description
        - "activate": The skill's full instructions
        - "read": The file contents
        - "run": The script's stdout (or stderr on error)
        - "write": Confirmation message with the written file path
    '''
    global active_skill
    
    if action == "list":
        return discover_skills(skills_dir)
    
    elif action == "activate":
        if not name:
            raise ValueError("'name' is required for 'activate'")
        active_skill = name
        return Skill.from_path(skills_dir / name).instructions
    
    elif action == "read":
        if active_skill is None:
            raise ValueError("No skill is currently active")
        if not path:
            raise ValueError("'path' is required for 'read'")
        full_path = (skills_dir / active_skill / path).resolve()
        if not full_path.is_relative_to((skills_dir / active_skill).resolve()):
            raise ValueError("Path must be inside the skill directory")
        if full_path.is_dir():
            files = [f.name + ('/' if f.is_dir() else '') for f in sorted(full_path.iterdir())]
            return f"'{path}' is a directory. Contents: {files}"
        if not full_path.exists():
            # List available files in skill directory to help the agent
            skill_dir = (skills_dir / active_skill).resolve()
            files = [f.relative_to(skill_dir).as_posix() for f in skill_dir.rglob('*') if f.is_file()]
            return f"File not found: '{path}'. Available files: {files}"
        return full_path.read_text()
    
    elif action == "run":
        if active_skill is None:
            raise ValueError("No skill is currently active")
        if not path:
            raise ValueError("'path' is required for 'run'")
        full_path = (skills_dir / active_skill / path).resolve()
        if not full_path.is_relative_to((skills_dir / active_skill).resolve()):
            raise ValueError("Script must be inside the skill directory")
        
        # Determine interpreter based on file extension
        ext = full_path.suffix
        interpreters = {
            '.py': ['python'],
            '.js': ['node'],
            '.ts': ['npx', 'tsx']
        }
        cmd = interpreters.get(ext)
        if cmd is None:
            raise ValueError(f"Unsupported file type: {ext}")
        
        result = subprocess.run(
            cmd + [str(full_path)] + (args or []),
            capture_output=True,
            text=True,
            cwd=cwd
        )
        if result.returncode != 0:
            return f"Error:\n{result.stderr}"
        return result.stdout

    elif action == "write":
        if not output_path:
            raise ValueError("'output_path' is required for 'write'")
        if content is None:
            raise ValueError("'content' is required for 'write'")
        full_path = Path(output_path).resolve()
        full_path.parent.mkdir(parents=True, exist_ok=True)
        full_path.write_text(content)
        return f"Written to {full_path}"

    else:
        raise ValueError(f"Unknown action: {action}. Must be 'list', 'activate', 'read', 'run', or 'write'")


# System prompt for Lisette
SKILL_SYSTEM_PROMPT = '''
You are a helpful concise assistant with access to agent skills - reusable capabilities bundled as tools and instructions.

## Skill API

You have one tool: `skill(action, ...)`. Available actions:

- `skill(action="list")` - List all available skills with their descriptions
- `skill(action="activate", name="skill-name")` - Load a skill's instructions (must do this before read/run)
- `skill(action="read", path="relative/path")` - Read a file from the active skill directory
- `skill(action="run", path="script.py", args=["arg1", "arg2"], cwd="/path/to/workdir")` - Execute a script from the skill
- `skill(action="write", output_path="filename.docx", content="...")` - Write a file (relative paths write to cwd)

## Workflow

1. Call `skill(action="list")` to see available skills
2. Call `skill(action="activate", name="...")` to load the skill's instructions
3. Read the instructions carefully - they tell you which files to read and scripts to run
4. Use `read`, `run`, and `write` as guided by the instructions

## Important Notes

- **IMPORTANT**: When skill instructions show bash commands like `python scripts/foo.py input.docx output/`, translate them to the skill API:
  `skill(action="run", path="scripts/foo.py", args=["input.docx", "output/"], cwd="/path/to/user/files")`
- The `cwd` parameter sets where the script runs from - use this so scripts can find user files
- Use `write` for output files (documents, images, scripts, etc.)
- Only activate a skill when the user's request matches its description
'''
