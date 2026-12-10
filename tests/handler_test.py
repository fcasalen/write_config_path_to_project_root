from dataclasses import dataclass
from pathlib import Path
from unittest.mock import patch
from uuid import uuid4

import pytest

from src.write_config_path_to_project_root import handler


@dataclass
class MockClass:
    data: str


class TestSetNewConfigPathToProjectRoot:
    def test_emtpy(self, tmp_path: Path):
        folder_path = tmp_path / "valid_project"
        folder_path.mkdir()
        with patch("tkinter.filedialog.askopenfilename", return_value=""):
            result = handler._set_new_config_path_saver_to_project_root(
                "test_projet", folder_path / "config_path_saver.txt"
            )
        assert result == ""

    def test_invalid_path(self, tmp_path: Path):
        folder_path = tmp_path / "valid_project"
        folder_path.mkdir()
        with (
            patch("tkinter.filedialog.askopenfilename", return_value="invalid_path"),
            pytest.raises(
                ValueError, match="file_path selected doesn't exist: invalid_path"
            ),
        ):
            handler._set_new_config_path_saver_to_project_root(
                "test_projet", folder_path / "config_path_saver.txt"
            )

    def test_valid_path(self, tmp_path: Path):
        folder_path = tmp_path / "valid_project"
        folder_path.mkdir()
        valid_file_path = tmp_path / "valid_file_path.json"
        valid_file_path.touch()
        with patch(
            "tkinter.filedialog.askopenfilename", return_value=str(valid_file_path)
        ):
            result = handler._set_new_config_path_saver_to_project_root(
                "test_projet", folder_path / "config_path_saver.txt"
            )
        assert result == str(valid_file_path)


class TestGetConfig:
    def test_project_name_not_provided(self, tmp_path: Path):
        with pytest.raises(AssertionError, match="config_name must be provided"):
            handler.get_config("", tmp_path)

    def test_ok(self, tmp_path: Path):
        folder_path = tmp_path / "valid_project"
        valid_file_path = tmp_path / "valid_file_path.json"
        valid_file_path.write_text('{"data": "data"}', encoding="utf-8")
        with patch(
            "tkinter.filedialog.askopenfilename", return_value=str(valid_file_path)
        ):
            result = handler.get_config("teste", str(folder_path))
        assert result == {"data": "data"}
        assert (folder_path / "teste.txt").read_text(encoding="utf-8") == str(
            valid_file_path
        )

    def test_default_folder(self, tmp_path: Path):
        config_name = str(uuid4())
        valid_file_path = tmp_path / "config.json"
        valid_file_path.write_text('{"data": "data"}', encoding="utf-8")
        with (
            patch(
                "tkinter.filedialog.askopenfilename", return_value=str(valid_file_path)
            ),
            patch("os.environ.get", return_value=str(tmp_path)),
            patch("pathlib.Path.home", return_value=tmp_path),
        ):
            result = handler.get_config(config_name)
        assert result == {"data": "data"}
        default_file = (
            tmp_path / "write_config_path_to_project_root" / f"{config_name}.txt"
        )
        assert default_file.read_text(encoding="utf-8") == str(valid_file_path)

    def test_default_folder_with_class_ok(self, tmp_path: Path):
        config_name = str(uuid4())
        valid_file_path = tmp_path / "config.json"
        valid_file_path.write_text('{"data": "data"}', encoding="utf-8")
        with (
            patch(
                "tkinter.filedialog.askopenfilename", return_value=str(valid_file_path)
            ),
            patch("os.environ.get", return_value=str(tmp_path)),
            patch("pathlib.Path.home", return_value=tmp_path),
        ):
            result = handler.get_config(config_name, config_class=MockClass)
        assert result == MockClass(data="data")

    def test_default_folder_with_class_not_ok(self, tmp_path: Path, capsys):
        config_name = str(uuid4())
        valid_file_path = tmp_path / "config.json"
        valid_file_path.write_text('{"data": "data"}', encoding="utf-8")
        invalid_file_path = tmp_path / "invalid_config.json"
        invalid_file_path.write_text('{"invalid_data": "data"}', encoding="utf-8")
        with (
            patch(
                "tkinter.filedialog.askopenfilename",
                side_effect=[str(invalid_file_path), str(valid_file_path)],
            ),
            patch("os.environ.get", return_value=str(tmp_path)),
            patch("pathlib.Path.home", return_value=tmp_path),
        ):
            result = handler.get_config(config_name, config_class=MockClass)
        assert result == MockClass(data="data")
        captured = capsys.readouterr()
        assert (
            f"Config file for {config_name} is not compatible with MockClass."
            in captured.out
        )


class TestGetConfigPathSaver:
    def test_default_folder(self, tmp_path: Path):
        config_name = str(uuid4())
        with (
            patch("os.environ.get", return_value=str(tmp_path)),
            patch("pathlib.Path.home", return_value=tmp_path),
        ):
            result = handler.get_config_path_saver(config_name)
        expected_file = (
            tmp_path / "write_config_path_to_project_root" / f"{config_name}.txt"
        )
        assert result == expected_file

    def test_custom_folder(self, tmp_path: Path):
        config_name = str(uuid4())
        custom_folder = tmp_path / "custom_folder"
        result = handler.get_config_path_saver(config_name, str(custom_folder))
        expected_file = custom_folder / f"{config_name}.txt"
        assert result == expected_file


class TestGetConfigPath:
    def test_basic(self, tmp_path: Path):
        config_name = str(uuid4())
        valid_file_path = tmp_path / "config.json"
        valid_file_path.touch()
        handler_folder = tmp_path / "write_config_path_to_project_root"
        handler_folder.mkdir(parents=True, exist_ok=True)
        config_saver_path = handler_folder / f"{config_name}.txt"
        config_saver_path.write_text(str(valid_file_path), encoding="utf-8")
        result = handler.get_config_path(
            config_name, config_handler_folder=str(handler_folder)
        )
        assert result == str(valid_file_path)

    def test_nonexistent_file(self, tmp_path: Path):
        config_name = str(uuid4())
        handler_folder = tmp_path / "write_config_path_to_project_root"
        handler_folder.mkdir(parents=True, exist_ok=True)
        result = handler.get_config_path(
            config_name, config_handler_folder=str(handler_folder)
        )
        assert result is None
