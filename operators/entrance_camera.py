import bpy

class MLBB_OT_AddEntranceCamera(bpy.types.Operator):
    bl_idname = "mlbb.add_entrance_camera"
    bl_label = "Add Entrance Camera"
    bl_description = "Creates a camera with Copy Transforms and Track To constraints"
    bl_options = {'REGISTER', 'UNDO'}

    @classmethod
    def poll(cls, context):
        return context.active_object is not None

    def execute(self, context):
        target = context.active_object
        bpy.ops.object.camera_add()
        cam = context.active_object
        cam.name = "Entrance_Camera"
        cam.data.type = 'PERSP'
        cam.data.lens = 30.0

        copy = cam.constraints.new(type='COPY_TRANSFORMS')
        copy.target = target

        track = cam.constraints.new(type='TRACK_TO')
        track.target = target
        track.track_axis = 'TRACK_NEGATIVE_Z'
        track.up_axis = 'UP_Y'
        return {'FINISHED'}