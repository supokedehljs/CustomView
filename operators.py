import bpy
import math
from mathutils import Quaternion


_anchored_quaternion = None


def get_anchored_quaternion():
    return _anchored_quaternion


def set_anchored_quaternion(q):
    global _anchored_quaternion
    _anchored_quaternion = q.copy()


def make_view_rotation(anchor: Quaternion, direction: str) -> Quaternion:
    """
    Compute target view_rotation relative to the anchored front view.

    Blender view_rotation: camera points along its local -Z.
    Right-multiplying anchor by a local-space offset rotates the view
    around the anchor's own axes, which is exactly what we want.

    Local axes convention at anchor-front:
        X = right,  Y = up,  Z = toward viewer (out of screen)
    """
    H = math.pi / 2  # 90 degrees

    offsets = {
        'FRONT':  None,                               # identity, no rotation
        'BACK':   Quaternion((0.0, 1.0, 0.0), math.pi),  # 180° around local Y
        'RIGHT':  Quaternion((0.0, 1.0, 0.0),  H),   # +90° around local Y
        'LEFT':   Quaternion((0.0, 1.0, 0.0), -H),   # -90° around local Y
        'TOP':    Quaternion((1.0, 0.0, 0.0), -H),   # -90° around local X
        'BOTTOM': Quaternion((1.0, 0.0, 0.0),  H),   # +90° around local X
    }

    offset = offsets.get(direction)
    if offset is None:
        return anchor.copy()
    return anchor @ offset


class CUSTOMVIEW_OT_anchor_view(bpy.types.Operator):
    """将当前视角锚定为自定义前视图基准"""
    bl_idname = "customview.anchor_view"
    bl_label = "锚定当前视角"
    bl_description = "以当前 3D 视角作为自定义前视图的基准，后续切换均基于此方向"
    bl_options = {'REGISTER', 'UNDO'}

    @classmethod
    def poll(cls, context):
        return context.space_data and context.space_data.type == 'VIEW_3D'

    def execute(self, context):
        rv3d = context.region_data
        if rv3d is None:
            self.report({'WARNING'}, "未找到 3D 视图区域数据")
            return {'CANCELLED'}

        set_anchored_quaternion(rv3d.view_rotation)
        self.report({'INFO'}, "视角已锚定！可通过饼图菜单切换自定义方向视图。")

        for area in context.screen.areas:
            if area.type == 'VIEW_3D':
                area.tag_redraw()

        return {'FINISHED'}


class CUSTOMVIEW_OT_set_view(bpy.types.Operator):
    """切换到基于锚定基准的指定方向视图"""
    bl_idname = "customview.set_view"
    bl_label = "切换自定义方向视图"
    bl_description = "切换到以锚定视角为基准的指定方向"
    bl_options = {'REGISTER', 'UNDO'}

    direction: bpy.props.EnumProperty(
        name="方向",
        items=[
            ('FRONT',  "前视图", "基准前视图"),
            ('BACK',   "后视图", "基准后视图"),
            ('LEFT',   "左视图", "基准左视图"),
            ('RIGHT',  "右视图", "基准右视图"),
            ('TOP',    "顶视图", "基准顶视图"),
            ('BOTTOM', "底视图", "基准底视图"),
        ],
        default='FRONT',
    )

    @classmethod
    def poll(cls, context):
        return context.space_data and context.space_data.type == 'VIEW_3D'

    def execute(self, context):
        anchor = get_anchored_quaternion()
        if anchor is None:
            self.report({'WARNING'}, "尚未锚定视角，请先使用「锚定当前视角」。")
            return {'CANCELLED'}

        rv3d = context.region_data
        if rv3d is None:
            self.report({'WARNING'}, "未找到 3D 视图区域数据")
            return {'CANCELLED'}

        rv3d.view_rotation = make_view_rotation(anchor, self.direction)

        for area in context.screen.areas:
            if area.type == 'VIEW_3D':
                area.tag_redraw()

        return {'FINISHED'}


class CUSTOMVIEW_OT_clear_anchor(bpy.types.Operator):
    """清除已锚定的视角基准，恢复为世界坐标模式"""
    bl_idname = "customview.clear_anchor"
    bl_label = "清除锚定"
    bl_description = "清除自定义视角基准，饼图菜单将恢复为世界坐标视图"
    bl_options = {'REGISTER', 'UNDO'}

    def execute(self, context):
        global _anchored_quaternion
        _anchored_quaternion = None
        self.report({'INFO'}, "已清除视角锚定。")

        for area in context.screen.areas:
            if area.type == 'VIEW_3D':
                area.tag_redraw()

        return {'FINISHED'}


class CUSTOMVIEW_OT_numpad_view(bpy.types.Operator):
    """未锚定时使用 Blender 原生正交视图"""
    bl_idname = "customview.numpad_view"
    bl_label = "原生正交视图"
    bl_description = "使用 Blender 原生方向视图（未锚定时的回退）"
    bl_options = {'REGISTER', 'UNDO'}

    direction: bpy.props.EnumProperty(
        name="方向",
        items=[
            ('FRONT',  "前视图", ""),
            ('BACK',   "后视图", ""),
            ('LEFT',   "左视图", ""),
            ('RIGHT',  "右视图", ""),
            ('TOP',    "顶视图", ""),
            ('BOTTOM', "底视图", ""),
        ],
        default='FRONT',
    )

    @classmethod
    def poll(cls, context):
        return context.space_data and context.space_data.type == 'VIEW_3D'

    def execute(self, context):
        bpy.ops.view3d.view_axis(type=self.direction)
        return {'FINISHED'}


classes = [
    CUSTOMVIEW_OT_anchor_view,
    CUSTOMVIEW_OT_set_view,
    CUSTOMVIEW_OT_clear_anchor,
    CUSTOMVIEW_OT_numpad_view,
]


def register():
    for cls in classes:
        bpy.utils.register_class(cls)


def unregister():
    for cls in reversed(classes):
        bpy.utils.unregister_class(cls)
