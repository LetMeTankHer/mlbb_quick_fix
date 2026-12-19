import bpy

class MLBB_OT_BakeArmature(bpy.types.Operator):
    bl_idname = "mlbb.bake_armature"
    bl_label = "Bake Armature"
    bl_description = "Bake selected armature as a new action"
    bl_options = {'REGISTER', 'UNDO'}

    @classmethod
    def poll(cls, context):
        obj = context.active_object
        return obj and obj.type == 'ARMATURE'

    def execute(self, context):
        obj = context.active_object
        scene = context.scene

        if not obj.animation_data or not obj.animation_data.action:
            self.report({'ERROR'}, "No active action to bake from!")
            return {'CANCELLED'}

        # -------------------------
        # SOURCE ACTION (IMPORTANT)
        # -------------------------
        old_action = obj.animation_data.action
        original_name = old_action.name.replace("_baked", "")  # clean only baked tag

        start = scene.frame_start
        end = scene.frame_end

        # -------------------------
        # Ensure correct context
        # -------------------------
        context.view_layer.objects.active = obj
        obj.select_set(True)

        bpy.ops.object.mode_set(mode='POSE')

        # -------------------------
        # BAKE
        # -------------------------
        bpy.ops.nla.bake(
            frame_start=int(start),
            frame_end=int(end),
            only_selected=False,
            visual_keying=True,
            clear_constraints=False,
            use_current_action=False,
            bake_types={'POSE'}
        )

        bpy.ops.object.mode_set(mode='OBJECT')

        # -------------------------
        # GET NEW ACTION
        # -------------------------
        baked_action = obj.animation_data.action

        if baked_action:
            props = context.scene.mlbb_fix_props
            prefix = props.action_prefix.strip()

            # -------------------------
            # SAFE NAMING
            # -------------------------
            if prefix:
                baked_action.name = f"{prefix}_{original_name}"
            else:
                baked_action.name = f"{original_name}"

            baked_action.use_fake_user = True

            self.report({'INFO'}, f"Baked action: {baked_action.name}")
        else:
            self.report({'ERROR'}, "Bake failed: No action created")
            return {'CANCELLED'}

        return {'FINISHED'}

class MLBB_OT_BakeObject(bpy.types.Operator):
    bl_idname = "mlbb.bake_object"
    bl_label = "Bake Object"
    bl_description = "Bake selected object (camera/empty) with visual keying"
    bl_options = {'REGISTER', 'UNDO'}

    @classmethod
    def poll(cls, context):
        obj = context.active_object
        return obj and obj.type != 'ARMATURE'

    def execute(self, context):
        obj = context.active_object
        if not obj.animation_data:
            obj.animation_data_create()

        old_action = obj.animation_data.action
        props = context.scene.mlbb_fix_props
        prefix = props.action_prefix.strip()

        base_name = old_action.name if old_action else obj.name
        base_name = base_name.split("_")[-1]

        name = f"{prefix}_{base_name}" if prefix else base_name + "_baked"

        new_action = bpy.data.actions.new(name=name)
        new_action.use_fake_user = True
        obj.animation_data.action = new_action

        # Use timeline frames instead of addon props
        start = context.scene.frame_start
        end = context.scene.frame_end

        bpy.ops.nla.bake(frame_start=int(start), frame_end=int(end),
                         only_selected=True, visual_keying=True,
                         clear_constraints=False, use_current_action=True,
                         bake_types={'OBJECT'})

        self.report({'INFO'}, f"Baked object action: {new_action.name}")
        return {'FINISHED'}