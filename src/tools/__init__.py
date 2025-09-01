import os
import importlib

class Tool:
    pass

all_tools = []

tools_dir = os.path.dirname(__file__)

for filename in os.listdir(tools_dir):
    if filename.endswith(".py") and not filename.startswith("__"):
        module_name = f"src.tools.{filename[:-3]}"
        module = importlib.import_module(module_name)

        for item_name in dir(module):
            item = getattr(module, item_name)
            if isinstance(item, Tool):
                all_tools.append(item)