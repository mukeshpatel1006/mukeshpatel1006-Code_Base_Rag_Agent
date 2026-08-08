from pathlib import Path

from backend.loader import (
    get_repository_name,
    validate_github_url,
    find_code_files,
)


def test_valid_github_url():

    assert validate_github_url(
        "https://github.com/user/project"
    )


def test_invalid_github_url():

    assert not validate_github_url(
        "https://example.com/user/project"
    )


def test_repository_name():

    assert get_repository_name(
        "https://github.com/user/my-project"
    ) == "my-project"


def test_find_code_files(tmp_path):

    (tmp_path / "main.py").write_text(
        "print('hello')"
    )

    (tmp_path / "README.md").write_text(
        "# Test"
    )

    files = find_code_files(
        tmp_path
    )

    names = {
        file.name
        for file in files
    }

    assert "main.py" in names
    assert "README.md" in names