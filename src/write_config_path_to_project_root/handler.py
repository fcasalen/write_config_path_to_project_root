import json
import os
from pathlib import Path
from tkinter import filedialog
from typing import Any


def _set_new_config_path_saver_to_project_root(
    config_name: str, config_path_saver: str
) -> str:
    """write a file_path in a txt file in a project, so the project can use this saved
    path without the need to implement a function in each project

    Args:
        config_name (str): name of the config.
        config_path_saver (str): txt file where the path to config_path_saver
            will be saved.

    Raises:
        ValueError: if file_path selected doesn't exist

    Returns:
        str: returns the config_path_saver so it can be used outside this method
    """
    file_path = filedialog.askopenfilename(
        title=f"Select config file for project {config_name}"
    )
    if file_path != "":
        if not Path(file_path).exists():
            raise ValueError(f"file_path selected doesn't exist: {file_path}")
        with open(config_path_saver, "w", encoding="utf-8") as f:
            f.write(file_path)
    return file_path


def get_config(
    config_name: str,
    config_handler_folder: str = None,
    config_class: Any = None,
):
    """load config file for the project. If config_class is None, returns the json
    as a dict, otherwise returns an instance of config_class.

    Args:
        config_name (str): name of the config. This will be used as the name of the
            txt file where the path to config file will be saved.
        config_handler_folder (str): folder where the txt files with the paths to
            config files will be saved. Defaults to None, which means it will be saved
            in the user's home directory
        config_class (Any): config class to load the json file. Defaults to None.

    :return: config_class instance or dict or list
    :rtype: dict | list | config_class
    """
    assert config_name != "", "config_name must be provided"
    config_path_saver = get_config_path_saver(
        config_name=config_name, config_handler_folder=config_handler_folder
    )
    if not config_path_saver.exists():
        config_path_saver.touch()
    file_path = None
    while file_path is None:
        with open(config_path_saver, "r", encoding="utf-8") as f:
            file_path = f.read().strip()
        if file_path in ["", ".", ".."] or not Path(file_path).exists():
            print(
                f"Saved config file for {config_name} not found! "
                "You will be asked to pass a new one."
            )
            _set_new_config_path_saver_to_project_root(
                config_name=config_name,
                config_path_saver=str(config_path_saver),
            )
            file_path = None
            continue
        with open(file_path, "r", encoding="utf-8") as f:
            data = json.load(f)
        if config_class is None:
            return data
        try:
            data = config_class(**data)
            return data
        except Exception as e:
            print(
                f"Config file for {config_name} is not compatible with "
                f"{config_class.__name__}. {e}"
            )
            _set_new_config_path_saver_to_project_root(
                config_name=config_name,
                config_path_saver=str(config_path_saver),
            )
            file_path = None


def get_config_handler_folder(config_handler_folder: str = None) -> Path:
    """Get config_handler_folder path. If the config_handler_folder is not
    provided, it will be set to the default location in the user's home directory.

    Args:
        config_handler_folder (str, optional): Folder where the txt files with the
            paths to the config files will be saved. Defaults to None, which means it
            will be saved in the user's home directory.

    Returns:
        Path: the config_handler_folder path.
    """
    if config_handler_folder is None:
        config_handler_folder = (
            Path(os.environ.get("APPDATA") or Path.home() / ".local/share")
            / "write_config_path_to_project_root"
        )
    else:
        config_handler_folder: Path = Path(config_handler_folder)
    config_handler_folder.mkdir(parents=True, exist_ok=True)
    return config_handler_folder


def get_config_path_saver(config_name: str, config_handler_folder: str = None) -> Path:
    """
    Get the path to the config path saver file. If the config_handler_folder is not
    provided, it will be set to the default location in the user's home directory.

    Args:
        config_name (str): The name of the config. This will be used as the name of
            the txt file where the path to the config file will be saved.
        config_handler_folder (str, optional): Folder where the txt files with the
            paths to the config files will be saved. Defaults to None, which means it
            will be saved in the user's home directory.

    Returns:
        Path: The path to the config path saver file.
    """
    config_handler_folder = get_config_handler_folder(config_handler_folder)
    return config_handler_folder / f"{config_name}.txt"


def get_config_path(config_name: str, config_handler_folder: str = None) -> str | None:
    """
    Get the path to the config file for the project. If the config path saver file
    does not exist, return None.

    Args:
        config_name (str): The name of the config. This will be used as the name of
            the txt file where the path to the config file will be saved.
        config_handler_folder (str, optional): Folder where the txt files with the
            paths to the config files will be saved. Defaults to None, which means it
            will be saved in the user's home directory.

    Returns:
        str | None: The path to the config file, or None if the config path saver
            file does not exist.
    """
    config_path_saver = get_config_path_saver(
        config_name=config_name, config_handler_folder=config_handler_folder
    )
    if not config_path_saver.exists():
        return None
    with open(config_path_saver, "r", encoding="utf-8") as f:
        file_path = f.read().strip()
    return file_path
