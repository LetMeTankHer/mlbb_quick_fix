import bpy
from .lists import *
from .rename_section import draw_rename_section
from .ingame_entrance_raw import draw_game_tools_section
from .utilities_section import draw_utilities_section

class VIEW3D_PT_MLBB_MainPanel(bpy.types.Panel):
    bl_label = "MLBB QuickFix"
    bl_idname = "VIEW3D_PT_mlbb_main"
    bl_space_type = 'VIEW_3D'
    bl_region_type = 'UI'
    bl_category = 'MLBB'

    def draw(self, context):
        layout = self.layout
        props = context.scene.mlbb_fix_props

        draw_rename_section(layout, props)
        draw_game_tools_section(layout, props)
        draw_utilities_section(layout, props)