import os
import importlib


def load_commands():

    folder = "commands"

    for file in os.listdir(folder):

        if file.endswith(".py") and file != "__init__.py" and file != "registry.py":

            module_name = file[:-3]

            importlib.import_module(
                f"commands.{module_name}"
            )
