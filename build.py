#   -*- coding: utf-8 -*-
"""metodo build"""
from pybuilder.core import use_plugin, init


use_plugin("python.core")
use_plugin("python.unittest")
use_plugin("python.coverage")


NAME = "G8X.2025.TYY.GE2"
DEFAULT_TASK = "publish"


@init
def set_properties(project):
    """funcion set_properties"""
    return project
