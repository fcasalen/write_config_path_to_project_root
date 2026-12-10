# write_config_path_to_project_root
![coverage](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fraw.githubusercontent.com%2Ffcasalen%2Fwrite_config_path_to_project_root%2Frefs%2Fheads%2Fmain%2Fcoverage_state.json&query=%24.totals.percent_covered_display&suffix=%25&label=coverage
)
![versions](https://img.shields.io/badge/python-3.11+-blue)
[![license](https://img.shields.io/badge/license-MIT-green)](./LICENSE)

Save configuration path of a project so it can be used by the project easily.

A txt file will be created in specific folder pointing to the configuration file.

If the txt file already exists and pinpoints to an existing configuration file, the data from the
configuration file will be returned.

If the txt file pinpoints to a non-existing configuration file, the function will create a new
txt file and asks for the configuration file path.

If the txt file does not exist, the function will create a new txt file and asks for the
configuration file path.

## Installation
Clone the repository and install the package:

```bash
pip install .
```

## Usage Examples
```python
from write_config_path_to_project_root import handler

handler.get_config("project1", "folder_path")

# if there is a class for the config file, you can pass it as an argument to get_config function.
# The function will return an instance of the class with the data from the config file. Otherwise, it will return a dictionary with the data from the config file.

handler.get_config("project1", "folder_path", config_class=MyConfig)

# you can use get_config without config_handler_folder argument, and the txt file will be saved in the user's home directory. The return will be the config data as a dictionary.
handler.get_config("project1")

# get the folder where the config txt files indicating the path to config files are saved
handler.get_config_path_saver("project1", "folder_path")

# get the path to the txt file where the configuration file path is saved
handler.get_config_path("project1", "folder_path")

# get the path to the config file indicated by the txt file
handler.get_config_path("project1", "folder_path")
```

CLI usage:
```bash
get-configs --projects project1
```

## Notes
- If no folder_path is provided, the txt file will be created in the user's home directory with the name of the configuration file and the project name.
- Keep the folder_path argument consistent across different projects so you can easily manage the configuration files. For example, if you use "config" as the folder_path for one project, use the same folder_path for other projects as well. This way, you can easily find and manage all your configuration files in one place.
- You can have more than one config file for a project. Just make sure to use different project names for each config file so they don't overwrite each other.

## Development
Feel free to contribute! Fork the repository, make your changes, and submit a pull request.

Run the following commands to set up pre-commit hooks for code quality and security checks and to check for any secrets in the codebase before committing.

```bash
pre-commit install
detect-secrets scan > .secrets.baseline
```
