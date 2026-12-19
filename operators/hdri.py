import bpy
import os


class MLBB_OT_SetupHDRI(bpy.types.Operator):
    bl_idname = "mlbb.setup_hdri"
    bl_label = "Setup Environment"
    bl_description = "Set the HDRI environment, transparent render, and color management"
    bl_options = {'REGISTER', 'UNDO'}

    def execute(self, context):

        # =====================================================
        # FIND HDRI
        # =====================================================

        addon_dir = os.path.dirname(
            os.path.dirname(os.path.abspath(__file__))
        )

        hdri_path = os.path.join(
            addon_dir,
            "assets",
            "hdri",
            "abandoned_slipway_2k.exr"
        )

        # =====================================================
        # CHECK HDRI EXISTS
        # =====================================================

        if not os.path.exists(hdri_path):
            self.report(
                {'ERROR'},
                f"HDRI not found: {hdri_path}"
            )
            return {'CANCELLED'}

        # =====================================================
        # GET / CREATE WORLD
        # =====================================================

        world = context.scene.world

        if world is None:
            world = bpy.data.worlds.new("World")
            context.scene.world = world

        world.use_nodes = True

        # =====================================================
        # WORLD NODES
        # =====================================================

        nodes = world.node_tree.nodes
        links = world.node_tree.links

        nodes.clear()

        output = nodes.new("ShaderNodeOutputWorld")
        background = nodes.new("ShaderNodeBackground")
        environment = nodes.new("ShaderNodeTexEnvironment")

        # =====================================================
        # LOAD HDRI
        # =====================================================

        environment.image = bpy.data.images.load(
            hdri_path,
            check_existing=True
        )

        # =====================================================
        # HDRI STRENGTH
        # =====================================================

        background.inputs["Strength"].default_value = 2.0

        # =====================================================
        # CONNECT WORLD
        # =====================================================

        links.new(
            environment.outputs["Color"],
            background.inputs["Color"]
        )

        links.new(
            background.outputs["Background"],
            output.inputs["Surface"]
        )

        # =====================================================
        # RENDER SETTINGS
        # =====================================================

        context.scene.render.film_transparent = True

        # =====================================================
        # COLOR MANAGEMENT
        # =====================================================

        context.scene.view_settings.view_transform = 'Standard'
        context.scene.view_settings.look = 'High Contrast'

        # =====================================================
        # PACK HDRI INTO BLEND
        # =====================================================

        if environment.image and not environment.image.packed_file:
            environment.image.pack()

        # =====================================================
        # REPORT
        # =====================================================

        self.report(
            {'INFO'},
            "Environment setup complete"
        )

        return {'FINISHED'}