from pathlib import Path
from urllib.parse import urlparse
import shutil

from git import Repo
from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter


SUPPORTED_EXTENSIONS = {
    ".py",
    ".js",
    ".jsx",
    ".ts",
    ".tsx",
    ".java",
    ".cpp",
    ".c",
    ".h",
    ".hpp",
    ".go",
    ".rs",
    ".php",
    ".rb",
    ".swift",
    ".kt",
    ".kts",
    ".sql",
    ".html",
    ".css",
    ".scss",
    ".md",
    ".json",
    ".yaml",
    ".yml",
}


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
    "coverage",
}


def validate_github_url(
    repo_url: str,
) -> bool:

    parsed = urlparse(
        repo_url.strip()
    )

    if parsed.scheme not in {
        "http",
        "https",
    }:
        return False

    if parsed.netloc.lower() != "github.com":
        return False

    parts = [
        part
        for part in parsed.path.strip(
            "/"
        ).split("/")
        if part
    ]

    return len(parts) >= 2


def get_repository_name(
    repo_url: str,
) -> str:

    path = urlparse(
        repo_url
    ).path.strip("/")

    name = path.split("/")[-1]

    if name.endswith(".git"):
        name = name[:-4]

    return name


def remove_readonly(
    func,
    path,
    exc_info,
):
    import os
    import stat

    os.chmod(
        path,
        stat.S_IWRITE,
    )

    func(
        path
    )


def clone_repository(
    repo_url: str,
    base_directory: str = "data/repositories",
) -> Path:

    if not validate_github_url(
        repo_url
    ):
        raise ValueError(
            "Please provide a valid public "
            "GitHub repository URL."
        )

    repo_name = get_repository_name(
        repo_url
    )

    base_path = Path(
        base_directory
    )

    base_path.mkdir(
        parents=True,
        exist_ok=True,
    )

    repository_path = (
        base_path / repo_name
    )

    if repository_path.exists():

        try:
            shutil.rmtree(
                repository_path,
                onerror=remove_readonly,
            )

        except PermissionError:

            raise PermissionError(
                "The previous repository is "
                "still being used by another "
                "process. Close Git/VS Code "
                "operations using the repository "
                "and try again."
            )

    Repo.clone_from(
        repo_url,
        repository_path,
    )

    return repository_path


def should_ignore(
    path: Path,
) -> bool:

    return any(
        part in IGNORED_DIRECTORIES
        for part in path.parts
    )


def find_code_files(
    repository_path: Path,
) -> list[Path]:

    files = []

    for path in repository_path.rglob("*"):

        if not path.is_file():
            continue

        if should_ignore(path):
            continue

        if (
            path.suffix.lower()
            not in SUPPORTED_EXTENSIONS
        ):
            continue

        files.append(path)

    return sorted(files)


def read_source_file(
    file_path: Path,
    repository_path: Path,
):

    try:

        content = file_path.read_text(
            encoding="utf-8",
            errors="ignore",
        )

    except Exception:

        return None

    if not content.strip():
        return None

    relative_path = (
        file_path.relative_to(
            repository_path
        )
    )

    return Document(
        page_content=content,
        metadata={
            "file": str(
                relative_path
            ).replace("\\", "/"),
            "language": (
                file_path.suffix
                .lower()
                .lstrip(".")
            ),
            "absolute_path": str(
                file_path
            ),
        },
    )


def load_repository(
    repository_path: Path,
) -> list[Document]:

    documents = []

    code_files = find_code_files(
        repository_path
    )

    for file_path in code_files:

        document = read_source_file(
            file_path,
            repository_path,
        )

        if document is not None:
            documents.append(
                document
            )

    return documents


def split_code_documents(
    documents: list[Document],
    chunk_size: int = 1500,
    chunk_overlap: int = 200,
) -> list[Document]:

    splitter = (
        RecursiveCharacterTextSplitter(
            chunk_size=chunk_size,
            chunk_overlap=chunk_overlap,
            separators=[
                "\nclass ",
                "\ndef ",
                "\nasync def ",
                "\nfunction ",
                "\nconst ",
                "\n\n",
                "\n",
                " ",
                "",
            ],
        )
    )

    chunks = []

    for document in documents:

        split_documents = (
            splitter.split_documents(
                [document]
            )
        )

        search_position = 0

        for chunk in split_documents:

            original_text = (
                document.page_content
            )

            chunk_text = (
                chunk.page_content
            )

            position = (
                original_text.find(
                    chunk_text,
                    search_position,
                )
            )

            if position == -1:
                position = search_position

            start_line = (
                original_text[
                    :position
                ].count("\n")
                + 1
            )

            end_line = (
                start_line
                + chunk_text.count("\n")
            )

            metadata = dict(
                document.metadata
            )

            metadata.update(
                {
                    "start_line": start_line,
                    "end_line": end_line,
                    "chunk_length": len(
                        chunk_text
                    ),
                }
            )

            chunks.append(
                Document(
                    page_content=chunk_text,
                    metadata=metadata,
                )
            )

            search_position = max(
                position
                + len(chunk_text)
                - chunk_overlap,
                position + 1,
            )

    return chunks