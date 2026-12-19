import bpy

class MLBB_UL_ActionList(bpy.types.UIList):
    def draw_item(self, context, layout, data, item, icon, active_data, active_propname):
        row = layout.row(align=True)
        row.prop(item, "is_selected", text="")
        row.label(text=item.action_name, icon='ACTION')

