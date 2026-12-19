import bpy
import math
from mathutils import Matrix
from bpy_extras import anim_utils

class MLBB_OT_BoneShape(bpy.types.Operator):
    bl_idname = "mlbb.bone_shape"
    bl_label = "Bone Shape (Stick)"
    bl_description = "Set armature display to Stick and enable In Front"
    bl_options = {'REGISTER', 'UNDO'}

    @classmethod
    def poll(cls, context):
        return context.active_object and context.active_object.type == 'ARMATURE'

    def execute(self, context):
        obj = context.active_object
        obj.data.display_type = 'STICK'
        obj.show_in_front = True
        return {'FINISHED'}


class MLBB_OT_BoneScaleEdit(bpy.types.Operator):
    bl_idname = "mlbb.bone_scale_edit"
    bl_label = "Bone Scale Mode"
    bl_description = "Switch to Edit Mode, select all bones, set pivot to Individual Origins"
    bl_options = {'REGISTER', 'UNDO'}

    @classmethod
    def poll(cls, context):
        return context.active_object and context.active_object.type == 'ARMATURE'

    def execute(self, context):
        bpy.ops.object.mode_set(mode='EDIT')
        bpy.ops.armature.select_all(action='SELECT')
        context.scene.tool_settings.transform_pivot_point = 'INDIVIDUAL_ORIGINS'
        return {'FINISHED'}

class MLBB_OT_RotateBones(bpy.types.Operator):
    bl_idname = "mlbb.rotate_bones"
    bl_label = "Rotate Selected Bones (90° X)"
    bl_description = "Correctly rotate selected bones on ALL keyframes (Blender 5.x safe)"
    bl_options = {'REGISTER', 'UNDO'}

    @classmethod
    def poll(cls, context):
        obj = context.active_object
        return (
            obj and
            obj.type == 'ARMATURE' and
            obj.animation_data and
            context.mode == 'POSE' and
            context.selected_pose_bones
        )

    def execute(self, context):

        obj = context.active_object
        bones = context.selected_pose_bones
        anim_data = obj.animation_data

        action = anim_data.action
        slot = getattr(anim_data, "action_slot", None)

        if not action or slot is None:
            self.report({'ERROR'}, "No Action or Slot found")
            return {'CANCELLED'}

        # -----------------------------------------
        # Blender 5.x ChannelBag access
        # -----------------------------------------
        channelbag = anim_utils.action_get_channelbag_for_slot(action, slot)

        if not channelbag:
            self.report({'ERROR'}, "No ChannelBag found")
            return {'CANCELLED'}

        # -----------------------------------------
        # FIXED: robust frame collection
        # (THIS FIXES 32 / 64 MISSING ISSUE)
        # -----------------------------------------
        frames = set()

        for fc in channelbag.fcurves:

            # only pose bones
            if "pose.bones" not in fc.data_path:
                continue

            # must belong to selected bones
            belongs = False
            for b in bones:
                if f'pose.bones["{b.name}"]' in fc.data_path:
                    belongs = True
                    break

            if not belongs:
                continue

            # collect keyframes safely
            for kp in fc.keyframe_points:
                frames.add(int(round(kp.co.x)))

        if not frames:
            self.report({'INFO'}, "No keyframes found for selected bones")
            return {'FINISHED'}

        frames = sorted(frames)

        # -----------------------------------------
        # rotation matrix (90° X)
        # -----------------------------------------
        rot = Matrix.Rotation(math.radians(90.0), 4, 'X')

        bpy.ops.object.mode_set(mode='POSE')

        # -----------------------------------------
        # apply per frame (NO accumulation)
        # -----------------------------------------
        for frame in frames:
            context.scene.frame_set(frame)
            context.view_layer.update()

            for bone in bones:
                pb = obj.pose.bones.get(bone.name)
                if not pb:
                    continue

                # IMPORTANT: snapshot per frame (prevents stacking)
                base_matrix = pb.matrix.copy()

                pb.matrix = rot @ base_matrix

                pb.keyframe_insert("location", frame=frame)
                pb.keyframe_insert("rotation_quaternion", frame=frame)
                pb.keyframe_insert("scale", frame=frame)

        self.report({'INFO'}, f"Rotated {len(bones)} bones on {len(frames)} frames")
        return {'FINISHED'}


