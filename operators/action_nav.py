import bpy
from ..properties import MLBB_QuickFix_Props

class MLBB_OT_ActionNav(bpy.types.Operator):
    """Switch to the next or previous action"""
    bl_idname = "mlbb.action_nav"
    bl_label = "Navigate Actions"

    direction: bpy.props.StringProperty()

    def execute(self, context):
        props = context.scene.mlbb_fix_props
        all_actions = list(bpy.data.actions)

        if not all_actions:
            return {'CANCELLED'}

        current_idx = -1
        if props.active_action:
            try:
                current_idx = all_actions.index(props.active_action)
            except ValueError:
                pass

        if self.direction == "NEXT":
            new_idx = (current_idx + 1) % len(all_actions)
        else:
            new_idx = (current_idx - 1) % len(all_actions)

        props.active_action = all_actions[new_idx]
        return {'FINISHED'}