import bpy
import os

class MLBB_OT_ExportGLB(bpy.types.Operator):
    bl_idname = "mlbb.export_glb"
    bl_label = "Export GLB"
    bl_description = "Export Mesh + Armature + All Actions to GLB"

    def execute(self, context):
        props = context.scene.mlbb_fix_props
        if not context.selected_objects:
            self.report({'ERROR'}, "Nothing selected! Select Armature and Mesh.")
            return {'CANCELLED'}

        base_dir = os.path.dirname(bpy.data.filepath) if bpy.data.is_saved else os.path.join(os.path.expanduser("~"), "Desktop")
        filepath = os.path.join(base_dir, f"{props.export_name or 'export'}.glb")
        bpy.ops.export_scene.gltf(filepath=filepath, export_format='GLB', use_selection=True,
                                  export_animations=True, export_apply=True)
        self.report({'INFO'}, f"Saved: {props.export_name or 'export'}.glb")
        return {'FINISHED'}