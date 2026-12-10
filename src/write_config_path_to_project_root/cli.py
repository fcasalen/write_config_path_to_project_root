import rich_click as click
from rich.console import Console
from rich.table import Table
from rich.text import Text

from .handler import get_config_handler_folder, get_config_path_saver


@click.command(
    help="Check the config file paths for given projects. It produces a "
    "table showing the project name, the path to the config saver file (the txt file "
    "where the path to the config file is saved), and the path to the config file."
)
@click.option(
    "--projects",
    default=None,
    help="Project names to retrieve the config file paths (comma separated)."
    " Defaults to None (retrieve all packages)",
)
@click.option(
    "--config-handler-folder",
    default=None,
    help="folder where the txt files with the paths to config files were saved. "
    "Defaults to None, which means it will use the user's home "
    "directory",
)
def cli(projects: str = None, config_handler_folder: str = None):
    folder = get_config_handler_folder(config_handler_folder)
    console = Console()
    table = Table("Project", "Config Saver", "Config File")
    if not projects:
        projects_files = folder.glob("*.txt")
    else:
        projects_list = [p.strip() for p in projects.split(",")]
        projects_files = [
            get_config_path_saver(p, config_handler_folder) for p in projects_list
        ]
        projects_files = [p for p in projects_files if p.exists()]
    for project_file in projects_files:
        with open(project_file, "r", encoding="utf-8") as f:
            file = f.read()
        table.add_row(
            Text(project_file.stem, style="blue"),
            Text(str(project_file), style="yellow"),
            Text(file, style="green"),
        )
    if table.row_count == 0:
        console.print("No configuration files found!")
        return
    console.print(table)
