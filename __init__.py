bl_info = {
    "name": "CustomView",
    "author": "CustomView",
    "version": (1, 0, 0),
    "blender": (4, 0, 0),
    "location": "3D View > Pie Menu (default: Alt+V)",
    "description": "打破世界坐标束缚，重新定义你的专属 3D 视图基准",
    "category": "3D View",
}

import bpy
from . import operators
from . import pie_menu
from . import keymaps


def register():
    operators.register()
    pie_menu.register()
    keymaps.register()


def unregister():
    keymaps.unregister()
    pie_menu.unregister()
    operators.unregister()
