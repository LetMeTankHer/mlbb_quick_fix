import bpy


class MLBB_OT_SetupOrthoCamera(bpy.types.Operator):
    bl_idname = "mlbb.setup_ortho_camera"
    bl_label = "Setup Orthographic Camera"
    bl_description = "Delete all cameras and create a new orthographic camera"
    bl_options = {'REGISTER', 'UNDO'}

    def execute(self, context):

        # -------------------------
        # Delete all existing cameras
        # -------------------------
        for obj in list(bpy.data.objects):
            if obj.type == 'CAMERA':
                bpy.data.objects.remove(obj, do_unlink=True)

        # -------------------------
        # Create camera data
        # -------------------------
        cam_data = bpy.data.cameras.new("MLBB_Ortho_Camera")

        # -------------------------
        # Create camera object
        # -------------------------
        cam_obj = bpy.data.objects.new(
            "MLBB_Ortho_Camera",
            cam_data
        )

        # Link to current collection
        context.collection.objects.link(cam_obj)

        # -------------------------
        # Orthographic settings
        # -------------------------
        cam_data.type = 'ORTHO'
        cam_data.ortho_scale = 4.0

        # -------------------------
        # Camera transform
        # -------------------------
        cam_obj.location = (
            0.0,   # X
            -5.0,  # Y
            1.0    # Z
        )

        cam_obj.rotation_euler = (
            1.57079632679,  # X = 90 degrees
            0.0,            # Y
            0.0             # Z
        )

        # -------------------------
        # Make active scene camera
        # -------------------------
        context.scene.camera = cam_obj

        self.report(
            {'INFO'},
            "Orthographic camera created"
        )

        return {'FINISHED'}