import bpy

class MLBB_OT_RemoveZeroWeightVG(bpy.types.Operator):
    bl_idname = "mlbb.remove_zero_weight_vg"
    bl_label = "Remove Zero-Weight VGs"
    bl_description = "Removes vertex groups that have no weight on the selected object(s)"
    bl_options = {'REGISTER', 'UNDO'}

    @classmethod
    def poll(cls, context):
        return context.selected_objects and any(o.type == 'MESH' and o.vertex_groups for o in context.selected_objects)

    def execute(self, context):
        removed_count = 0
        for obj in context.selected_objects:
            if obj.type != 'MESH' or not obj.vertex_groups:
                continue
            zero_vgs = [vg for vg in obj.vertex_groups if not any(vg.index in [g.group for g in v.groups if g.weight != 0] for v in obj.data.vertices)]
            for vg in zero_vgs:
                obj.vertex_groups.remove(vg)
                removed_count += 1
        self.report({'INFO'}, f"Removed {removed_count} zero-weight vertex group(s)")
        return {'FINISHED'}

    def invoke(self, context, event):
        return context.window_manager.invoke_confirm(self, event)


class MLBB_OT_SyncAllDataNames(bpy.types.Operator):
    bl_idname = "mlbb.sync_all_data_names"
    bl_label = "Sync All Data Names"
    bl_description = "Make all object data names and action slots match their parent names"
    bl_options = {'REGISTER', 'UNDO'}

    def execute(self, context):

        obj_count = 0
        slot_count = 0

        # sync object data names
        for obj in bpy.data.objects:
            if obj.data and obj.data.users == 1:
                obj.data.name = obj.name
                obj_count += 1

        # sync action slot names
        for act in bpy.data.actions:
            for slot in act.slots:
                slot.name_display = act.name
                slot_count += 1

        self.report({'INFO'}, f"Synced {obj_count} object data names and {slot_count} action slots")
        return {'FINISHED'}


class MLBB_OT_PreviewRename(bpy.types.Operator):
    bl_idname = "mlbb.preview_rename"
    bl_label = "Preview Rename"

    def execute(self, context):
        props = context.scene.mlbb_fix_props
        find = props.find_name.lower()
        count = sum(find in obj.name.lower() for obj in bpy.data.objects)
        count += sum(find in col.name.lower() for col in bpy.data.collections)
        count += sum(find in mat.name.lower() for mat in bpy.data.materials)
        props.rename_preview_count = count
        self.report({'INFO'}, f"{count} items will change")
        return {'FINISHED'}


class MLBB_OT_FindReplaceNames(bpy.types.Operator):
    bl_idname = "mlbb.find_replace_names"
    bl_label = "Find and Replace Names"

    def execute(self, context):
        props = context.scene.mlbb_fix_props
        find = props.find_name
        replace = props.replace_name

        for obj in bpy.data.objects:
            obj.name = obj.name.replace(find, replace)
        for col in bpy.data.collections:
            col.name = col.name.replace(find, replace)
        for mat in bpy.data.materials:
            mat.name = mat.name.replace(find, replace)
        for act in bpy.data.actions:
            act.name = act.name.replace(find, replace)

        self.report({'INFO'}, "Rename completed")
        return {'FINISHED'}
    
class MLBB_OT_RemoveLastSuffix(bpy.types.Operator):
    bl_idname = "mlbb.remove_last_suffix"
    bl_label = "Remove Last _Suffix"

    def execute(self, context):

        obj = context.active_object

        if not obj or obj.type != 'ARMATURE':
            self.report({'WARNING'}, "Select an armature")
            return {'CANCELLED'}

        def trim_name(name):
            if "_" in name:
                return name.rsplit("_", 1)[0]
            return name

        # Rename bones
        for bone in obj.data.bones:
            bone.name = trim_name(bone.name)

        self.report({'INFO'}, "Bone suffix removed")
        return {'FINISHED'}