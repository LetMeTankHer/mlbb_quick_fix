import bpy
from ..properties import *

def draw_rename_section(layout, props):
    box_ren = layout.box()
    
    # Main toggle row
    row_main = box_ren.row()
    row_main.prop(
        props,
        "show_renamer",
        icon='TRIA_DOWN' if props.show_renamer else 'TRIA_RIGHT',
        emboss=False,
        text="Rename Actions"
    )

    if not props.show_renamer:
        return

    col = box_ren.column(align=True)

    # Base name + suffix
    row_in = col.row(align=True)
    row_in.prop(props, "base_name", text="Base Name")
    row_in.prop(props, "suffix_name", text="Suffix")

    col.separator(factor=0.7)

    # Scan actions
    row_scan = col.row(align=True)
    row_scan.prop(props, "rename_mode", text="Mode")
    row_scan.operator("mlbb.auto_scan", icon='FILE_REFRESH', text="Scan Actions")

    col.separator(factor=0.7)

    # Action list
    col.template_list(
        "MLBB_UL_ActionList",
        "",
        props,
        "action_checklist",
        props,
        "list_index",
        rows=6
    )

    col.separator(factor=0.4)

    # Manual rename for selected action
    if props.list_index >= 0 and props.list_index < len(props.action_checklist):
        try:
            item = props.action_checklist[props.list_index]
            col.prop(item, "manual_name", text="Custom Name")
        except Exception as e:
            print("Error accessing manual_name:", e)

    col.separator(factor=0.6)

    # Select / Delete row (smaller buttons)
    row_sel = col.row(align=True)
    row_sel.scale_y = 0.9
    row_sel.operator("mlbb.selection_control", text="Select All").action = "ALL"
    row_sel.operator("mlbb.selection_control", text="Select None").action = "NONE"
    row_sel.operator("mlbb.delete_action", text="Delete", icon='X')

    col.separator(factor=0.6)

    # Apply rename button (compact)
    apply_row = col.row()
    apply_row.scale_y = 1.0
    apply_row.operator("mlbb.unified_rename", icon='CHECKMARK', text="Apply Naming")