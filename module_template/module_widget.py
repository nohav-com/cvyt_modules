# -*- coding: utf-8 -*-
"""This file is required.

Why:
- file needs to be named '<something>widget.py'(the 'widget' is crutial, used as hook)
- you should fill '__all__' with name of the class
  (helps to detect name of class to be imported)
"""
# import dependencies
import sys
from PySide6 import QtWidgets


# Name of the main class
# TODO
# - rename it
__all__ = ['ModuleClass']


# Change the name as you are pleased
# TODO
# - please rename it
class ModuleClass(QtWidgets.QWidget):
    """Description fo class"""
    def __init__(self, *args, **kwargs):
        # Init for parent class
        super().__init__()
        # Every imported module recive via **kwargs
        # Kwargs 'app_config', 'app'.
        # Arg 'app_config' = object with config file for app
        self.app_config = kwargs.get("app_config", None)
        # Arg 'app' = cvyt_main 'self'. You can use global methods
        # to open help or config for module(see README or HOWTO).
        self.app = kwargs.get("app", None)


# This part helps you to debug/develop your module.
# Module is handled as widget
if __name__ == '__main__':
    # Just open the widget
    app = QtWidgets.QApplication(sys.argv)
    # TODO
    # - please rename it
    widget = ModuleClass()
    widget.show()
    sys.exit(app.exec())
