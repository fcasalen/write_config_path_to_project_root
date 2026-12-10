from pathlib import Path

from click.testing import CliRunner

from src.write_config_path_to_project_root.cli import cli


def test_cli_no_projects(tmp_path: Path):
    config_handler_folder = tmp_path / "config_handler"
    config_handler_folder.mkdir()
    (config_handler_folder / "project1.txt").write_text("/path/to/config1.json")
    (config_handler_folder / "project2.txt").write_text("/path/to/config2.json")
    runner = CliRunner(echo_stdin=True)
    result = runner.invoke(cli, ["--config-handler-folder", str(config_handler_folder)])
    assert result.exit_code == 0
    assert "project1" in result.output
    assert "project2" in result.output
    assert "/path/to/config1.json" in result.output
    assert "/path/to/config2.json" in result.output


def test_cli_with_projects(tmp_path: Path):
    config_handler_folder = tmp_path / "config_handler"
    config_handler_folder.mkdir()
    (config_handler_folder / "project1.txt").write_text("/path/to/config1.json")
    (config_handler_folder / "project2.txt").write_text("/path/to/config2.json")
    (config_handler_folder / "project3.txt").write_text("/path/to/config3.json")
    runner = CliRunner(echo_stdin=True)
    result = runner.invoke(
        cli,
        [
            "--projects",
            "project1, project2",
            "--config-handler-folder",
            str(config_handler_folder),
        ],
    )
    assert result.exit_code == 0
    assert "project1" in result.output
    assert "/path/to/config1.json" in result.output
    assert "project2" in result.output
    assert "/path/to/config2.json" in result.output
    assert "project3" not in result.output


def test_cli_with_wrong_projects(tmp_path: Path):
    config_handler_folder = tmp_path / "config_handler"
    config_handler_folder.mkdir()
    (config_handler_folder / "project1.txt").write_text("/path/to/config1.json")
    (config_handler_folder / "project2.txt").write_text("/path/to/config2.json")
    runner = CliRunner(echo_stdin=True)
    result = runner.invoke(
        cli,
        [
            "--projects",
            "project3",
            "--config-handler-folder",
            str(config_handler_folder),
        ],
    )
    assert result.exit_code == 0
    assert result.output.strip() == "No configuration files found!"
