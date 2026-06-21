import bpy
from .operators import get_anchored_quaternion


class CUSTOMVIEW_MT_pie_menu(bpy.types.Menu):
    bl_label = "CustomView 视图切换"
    bl_idname = "CUSTOMVIEW_MT_pie_menu"

    def draw(self, context):
        layout = self.layout
        pie = layout.menu_pie()

        anchored = get_anchored_quaternion() is not None

        # Pie slot order: Left, Right, Bottom, Top, Top-Left, Top-Right, Bottom-Left, Bottom-Right

        # LEFT
        op = pie.operator(
            "customview.set_view" if anchored else "customview.numpad_view",
            text="左视图",
            icon='TRIA_LEFT',
        )
        op.direction = 'LEFT'

        # RIGHT
        op = pie.operator(
            "customview.set_view" if anchored else "customview.numpad_view",
            text="右视图",
            icon='TRIA_RIGHT',
        )
        op.direction = 'RIGHT'

        # BOTTOM
        op = pie.operator(
            "customview.set_view" if anchored else "customview.numpad_view",
            text="底视图",
            icon='TRIA_DOWN',
        )
        op.direction = 'BOTTOM'

        # TOP
        op = pie.operator(
            "customview.set_view" if anchored else "customview.numpad_view",
            text="顶视图",
            icon='TRIA_UP',
        )
        op.direction = 'TOP'

        # TOP-LEFT — 前视图
        op = pie.operator(
            "customview.set_view" if anchored else "customview.numpad_view",
            text="前视图",
            icon='AXIS_FRONT',
        )
        op.direction = 'FRONT'

        # TOP-RIGHT — 后视图
        op = pie.operator(
            "customview.set_view" if anchored else "customview.numpad_view",
            text="后视图",
            icon='AXIS_SIDE',
        )
        op.direction = 'BACK'

        # BOTTOM-LEFT — 清除锚定（仅已锚定时有意义）
        if anchored:
            pie.operator(
                "customview.clear_anchor",
                text="清除锚定",
                icon='X',
            )
        else:
            pie.separator()

        # BOTTOM-RIGHT — 锚定 / 重新锚定
        pie.operator(
            "customview.anchor_view",
            text="重新锚定" if anchored else "锚定视角",
            icon='ANCHOR_CENTER',
        )


def draw_anchor_status(self, context):
    """在 3D 视图 Header 显示锚定状态按钮"""
    layout = self.layout
    anchored = get_anchored_quaternion() is not None

    if anchored:
        # 已锚定：绿色高亮按钮，点击 = 清除锚定
        layout.operator(
            "customview.clear_anchor",
            text="● CustomView 已锚定",
            icon='ANCHOR_CENTER',
            emboss=True,
        )
    else:
        # 未锚定：普通按钮，点击 = 锚定当前视角
        layout.operator(
            "customview.anchor_view",
            text="○ CustomView 未锚定",
            icon='ANCHOR_CENTER',
            emboss=True,
        )


classes = [
    CUSTOMVIEW_MT_pie_menu,
]


def register():
    for cls in classes:
        bpy.utils.register_class(cls)
    bpy.types.VIEW3D_HT_header.append(draw_anchor_status)


def unregister():
    bpy.types.VIEW3D_HT_header.remove(draw_anchor_status)
    for cls in reversed(classes):
        bpy.utils.unregister_class(cls)
