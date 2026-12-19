import bpy
import os

class MLBB_OT_FullSceneCleanup(bpy.types.Operator):
    bl_idname = "mlbb.full_scene_cleanup"
    bl_label = "Full Scene Cleanup"
    bl_description = "Remove armatures, cameras, actions, clean meshes, remove _entrance names, purge orphans"
    bl_options = {'REGISTER', 'UNDO'}

    def execute(self, context):

        # -------------------------
        # Mesh cleanup
        # -------------------------
        for obj in bpy.data.objects:
            if obj.type == 'MESH':

                # Remove armature modifiers
                for mod in [m for m in obj.modifiers if m.type == 'ARMATURE']:
                    obj.modifiers.remove(mod)

                # Clear vertex groups
                obj.vertex_groups.clear()

                # Rename object
                if "_entrance" in obj.name:
                    obj.name = obj.name.replace("_entrance", "")

                # Rename mesh data
                if obj.data and "_entrance" in obj.data.name:
                    obj.data.name = obj.data.name.replace("_entrance", "")

                # Rename materials
                for i, mat in enumerate(obj.data.materials):

                    if mat and "_entrance" in mat.name:
                        mat.name = mat.name.replace("_entrance", "")

                    slot_name = obj.material_slots[i].name
                    if "_entrance" in slot_name:
                        obj.material_slots[i].name = slot_name.replace("_entrance", "")

        # -------------------------
        # Collection rename fix
        # -------------------------
        for col in bpy.data.collections:
            if "_entrance" in col.name:
                col.name = col.name.replace("_entrance", "")

        # -------------------------
        # Remove armatures & cameras
        # -------------------------
        for obj in list(bpy.data.objects):
            if obj.type in {'ARMATURE', 'CAMERA'}:
                bpy.data.objects.remove(obj, do_unlink=True)

        # -------------------------
        # Delete actions
        # -------------------------
        for action in list(bpy.data.actions):
            bpy.data.actions.remove(action)

        # -------------------------
        # Pack textures
        # -------------------------
        try:
            bpy.ops.file.pack_all()
        except RuntimeError as e:
            self.report({'WARNING'}, f"Pack skipped: {e}")

        # -------------------------
        # Unpack textures
        # -------------------------
        try:
            base_dir = os.path.dirname(bpy.data.filepath) or os.path.expanduser("~")
            textures_dir = os.path.join(base_dir, "textures")

            if not os.path.exists(textures_dir):
                os.makedirs(textures_dir)

            bpy.ops.file.unpack_all(method='WRITE_LOCAL')

        except RuntimeError as e:
            self.report({'WARNING'}, f"Unpack skipped: {e}")

        # -------------------------
        # Purge orphans
        # -------------------------
        for _ in range(5):
            bpy.ops.outliner.orphans_purge(do_recursive=True)

        bpy.ops.wm.save_mainfile()

        self.report({'INFO'}, "✅ Full scene cleanup complete")

        return {'FINISHED'}