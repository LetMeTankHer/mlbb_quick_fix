import bpy

def draw_utilities_section(layout, props):
    layout.separator(factor=.2)
    box_util = layout.box()
    row_toggle = box_util.row()
    row_toggle.prop(props, "show_utilities", icon='TRIA_DOWN' if props.show_utilities else 'TRIA_RIGHT', emboss=False, text="Utilities")

    if props.show_utilities:
        col = box_util.column(align=True)
        col.scale_y = 1.1
        col.operator("mlbb.bone_shape", icon='BONE_DATA')
        col.operator("mlbb.bone_scale_edit", icon='FULLSCREEN_ENTER')
        col.operator("mlbb.remove_zero_weight_vg", icon='X')

        box_find = col.box()
        box_find.label(text="Find & Replace Names", icon='SORTALPHA')

        # Inputs
        box_find.prop(props, "find_name")
        box_find.prop(props, "replace_name")

        # Main action
        row = box_find.row(align=True)
        row.operator("mlbb.find_replace_names", text="Replace", icon='FILE_REFRESH')

        # Suffix tools
        row2 = box_find.row(align=True)
        row2.operator("mlbb.remove_last_suffix", text="Remove Suffix", icon='REMOVE')

        # Sync button
        box_find.separator()
        box_find.operator("mlbb.sync_all_data_names", text="Sync All Data Names", icon='MESH_DATA')