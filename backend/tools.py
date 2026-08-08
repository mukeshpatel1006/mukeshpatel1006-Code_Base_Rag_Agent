"""
Tools for the Codebase RAG Agent.
"""

from pathlib import Path
from typing import Optional

from langchain.tools import tool


IGNORED_DIRECTORIES = {
    ".git",
    ".github",
    "node_modules",
    "venv",
    ".venv",
    "env",
    "myenv",
    "myenv312",
    "__pycache__",
    "dist",
    "build",
    ".idea",
    ".vscode",
}


def build_tools(
    retriever,
    repository_path: Path,
):
    """
    Build a list of tools for the agent to use.
    """

    repository_path = Path(
        repository_path
    ).resolve()

    # ========================================================
    # Tool 1: Search code
    # ========================================================

    @tool
    def search_code(query: str) -> str:
        """
        Search the repository for semantically relevant code.
        Use this to find code related to a specific concept or functionality.
        Always use this tool to search for code patterns and imports.
        """

        try:
            documents = retriever.invoke(query)

        except Exception as exc:
            return f"Code search failed: {exc}"

        if not documents:
            return "No relevant code was found."

        results = []

        for index, document in enumerate(
            documents,
            start=1,
        ):

            metadata = document.metadata

            file_name = metadata.get(
                "file",
                "Unknown file",
            )

            language = metadata.get(
                "language",
                "Unknown",
            )

            start_line = metadata.get(
                "start_line",
                "?",
            )

            end_line = metadata.get(
                "end_line",
                "?",
            )

            results.append(
                f"""
RESULT {index}

File: {file_name}

Language: {language}

Lines: {start_line} - {end_line}

Code:

```text
{document.page_content}
```
"""
            )

        return "\n".join(results)

    # ========================================================
    # Tool 2: List repository files
    # ========================================================

    @tool
    def list_repository_files() -> str:
        """
        List all source code files in the repository with their paths.
        """

        try:
            files = []

            for path in repository_path.rglob("*"):

                if not path.is_file():
                    continue

                if any(
                    part in IGNORED_DIRECTORIES
                    for part in path.parts
                ):
                    continue

                relative_path = (
                    path.relative_to(
                        repository_path
                    )
                )

                files.append(
                    str(relative_path).replace(
                        "\\",
                        "/",
                    )
                )

            if not files:
                return "No files found in repository."

            file_list = "\n".join(
                sorted(files)[:50]
            )

            return f"Files in repository:\n\n{file_list}"

        except Exception as exc:
            return f"Error listing files: {exc}"

    # ========================================================
    # Tool 3: Repository structure
    # ========================================================

    @tool
    def get_repository_structure() -> str:
        """
        Get the directory structure of the repository.
        Shows the folder hierarchy and important directories.
        """

        try:
            structure = []
            structure.append("Repository Structure:\n")

            def add_directory(
                path: Path,
                prefix: str = "",
                max_depth: int = 3,
                current_depth: int = 0,
            ):

                if current_depth >= max_depth:
                    return

                try:
                    items = sorted(path.iterdir())

                except PermissionError:
                    return

                dirs = [
                    item
                    for item in items
                    if item.is_dir()
                    and not any(
                        part in IGNORED_DIRECTORIES
                        for part in item.parts
                    )
                ][:10]

                for index, item in enumerate(
                    dirs
                ):

                    is_last = (
                        index == len(dirs) - 1
                    )

                    connector = (
                        "└── "
                        if is_last
                        else "├── "
                    )

                    structure.append(
                        f"{prefix}{connector}{item.name}/"
                    )

                    extension = (
                        "    "
                        if is_last
                        else "│   "
                    )

                    add_directory(
                        item,
                        prefix + extension,
                        max_depth,
                        current_depth + 1,
                    )

            add_directory(repository_path)

            return "\n".join(structure)

        except Exception as exc:
            return f"Error getting structure: {exc}"

    # ========================================================
    # Tool 4: Read specific file
    # ========================================================

    @tool
    def read_file(file_path: str) -> str:
        """
        Read the contents of a specific file in the repository.
        Provide the file path relative to the repository root.
        Use this to view complete file content when needed.
        """

        try:
            full_path = (
                repository_path / file_path
            )

            if not full_path.exists():
                return f"File not found: {file_path}"

            if not full_path.is_file():
                return f"Path is not a file: {file_path}"

            content = full_path.read_text(
                encoding="utf-8",
                errors="ignore",
            )

            lines = content.split("\n")

            if len(lines) > 100:
                preview = "\n".join(
                    lines[:50]
                )

                return f"""
File: {file_path}

Preview (first 50 lines):

```
{preview}
```

(File has {len(lines)} total lines)
"""

            return f"""
File: {file_path}

Content:

```
{content}
```
"""

        except Exception as exc:
            return f"Error reading file: {exc}"

    # ========================================================
    # Return all tools
    # ========================================================

    return [
        search_code,
        list_repository_files,
        get_repository_structure,
        read_file,
    ]
