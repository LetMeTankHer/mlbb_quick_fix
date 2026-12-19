import bpy
from ..properties import MLBB_QuickFix_Props

class MLBB_OT_AutoScan(bpy.types.Operator):
    bl_idname = "mlbb.auto_scan"
    bl_label = "Scan Actions"
    bl_description = "Refreshes the rename list with all project actions"

    def execute(self, context):
        props = context.scene.mlbb_fix_props
        props.action_checklist.clear()
        for action in bpy.data.actions:
            props.action_checklist.add().action_name = action.name
        return {'FINISHED'}


class MLBB_OT_DeleteAction(bpy.types.Operator):
    bl_idname = "mlbb.delete_action"
    bl_label = "Delete Action"
    bl_description = "Delete selected actions from Blender"

    @classmethod
    def poll(cls, context):
        return context.scene.mlbb_fix_props.action_checklist

    def execute(self, context):
        props = context.scene.mlbb_fix_props
        to_delete = [item.action_name for item in props.action_checklist if item.is_selected]

        for name in to_delete:
            act = bpy.data.actions.get(name)
            if act:
                bpy.data.actions.remove(act)

        bpy.ops.mlbb.auto_scan()
        self.report({'INFO'}, f"Deleted {len(to_delete)} action(s)")
        return {'FINISHED'}


class MLBB_OT_SelectionControl(bpy.types.Operator):
    bl_idname = "mlbb.selection_control"
    bl_label = "Toggle Selection"
    bl_description = "Check or uncheck all actions for renaming"
    action: bpy.props.StringProperty()

    def execute(self, context):
        for item in context.scene.mlbb_fix_props.action_checklist:
            item.is_selected = (self.action == "ALL")
        return {'FINISHED'}


class MLBB_OT_UnifiedRename(bpy.types.Operator):
    bl_idname = "mlbb.unified_rename"
    bl_label = "Apply Naming"
    bl_description = "Applies naming convention to all checked actions"

    def execute(self, context):
        props = context.scene.mlbb_fix_props
        hero = props.base_name.lower().replace(" ", "_")
        extra = props.suffix_name.lower().replace(" ", "_")
        mode = props.rename_mode

        for item in props.action_checklist:
            if item.is_selected:
                act = bpy.data.actions.get(item.action_name)
                if act:
                    if item.manual_name.strip():  # <-- manual rename takes priority
                        new_name = item.manual_name.strip()
                    else:
                        hero = props.base_name.lower().replace(" ", "_")
                        extra = props.suffix_name.lower().replace(" ", "_")
                        mode = props.rename_mode

                        parts = act.name.split("|")
                        core = parts[1].strip().lower().replace(" ", "_") if len(parts) >= 2 else act.name.strip().lower().replace(" ", "_")

                        name_parts = [hero] if hero else []
                        name_parts.append(mode)
                        if extra:
                            name_parts.append(extra)
                        name_parts.append(core)
                        new_name = "_".join(name_parts)

                    # Apply new name
                    act.name = new_name

                    # Update slots
                    for slot in act.slots:
                        slot.name_display = new_name

        bpy.ops.mlbb.auto_scan()
        return {'FINISHED'}