import bpy

addon_keymaps = []


def register():
    wm = bpy.context.window_manager
    kc = wm.keyconfigs.addon
    if kc is None:
        return

    km = kc.keymaps.new(name='3D View', space_type='VIEW_3D')

    # ` (backtick/grave) — open the CustomView pie menu
    # This replaces the default "Switch View" or is additive alongside it
    kmi = km.keymap_items.new(
        'wm.call_menu_pie',
        type='ACCENT_GRAVE',
        value='PRESS',
    )
    kmi.properties.name = 'CUSTOMVIEW_MT_pie_menu'
    addon_keymaps.append((km, kmi))

    # Shift+` — anchor current view directly without opening pie
    kmi_anchor = km.keymap_items.new(
        'customview.anchor_view',
        type='ACCENT_GRAVE',
        value='PRESS',
        shift=True,
    )
    addon_keymaps.append((km, kmi_anchor))


def unregister():
    for km, kmi in addon_keymaps:
        km.keymap_items.remove(kmi)
    addon_keymaps.clear()
