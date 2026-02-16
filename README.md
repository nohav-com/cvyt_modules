# Modules repo
Modules for ***Cvyt*** app.

# License
GPLv3

# How to create
Take the ***module_template*** folder and copy it to folder ***modules***. Or just create folder your own.

## Alter folder name
You have to choose unique name of you module. This name will be used as id inside the ***Cvyt*** app
(id of tab, list of available modules, etc.) and prevent to its not mixup with other modules

## Alter ***modudle_config.json***
This file has to contain items(keuy+value):
1. ***"name"*** = Name of the module
2. ***"version"*** =  Version of the module in str format(e.g. 0.0.1)
3. ***"description"*** = Simple description of the module. Its used in list of available modules(overview)
4. ***"class_name"*** = Class name(main) from ***widget.py***(the widget.py is crucial --> filtering files by it). 
                        Because ***Cvyt*** is using dynamic import and needs to know name of class to import, this is one
                        way how to get this name(option n.1).

## Alter ***module_widget.py***
This file is main entry point to the whole module(e.g. filders_widget.py). Each module is managed as ***widget***, so it's expected to have one "main" class(e.g. FiltersWidget).
Check the "module_widget" in "module_template". There are some hints, comments which can help you to write yout module in the right way.
Please try to seperated UI part("widget.py") and logic behind the UI. Another way how to "say" name of the main class is fill
variable "__all__"(option n.2).
e.g. __all__ = ['FiltersWidget']

## Alter ***help.pdf***
File ***help.pdf** should be filled with global help. Please describe what can you module do, what offeres, etc. You know the drill.

## Alter ***__init__.py***
This file os more likely (not) optional. It offeres another way how "say" name of the class for import.
e.g. "from .module_windget import ModuleClass"(option n.3).

## Note
- **Choose one of three options to "say" the main class otherwise module is not going to be imported.**
- **Structure of module should be**
```
- module_folder
  |- module_widget.py
  |- module_config.json
  |- help.pdf
  |- module_logic.py
```

## Add some tests for module
It will be nice to have some code coverage.


# How to update new modules
1. If you are going to use the whole folder ***modules***
2. Create archive from folder ***modules*** and use it as update within ***Cvyt*** app.
3. If you are going to use only few, selected modules create new folder and place these folders inside.
4. Create archive from this folder and use it as update within ***Cvyt*** app. 

# Technical debt & TODO
- add modules
- add cookie cutter?
- add tests
