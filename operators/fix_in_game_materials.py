import bpy

class MLBB_OT_FixInGameMaterials(bpy.types.Operator):
    bl_idname = "mlbb.fix_materials"
    bl_label = "Fix Materials"
    bl_description = "Cleans metallic and alpha settings for MLBB compatibility"

    def execute(self, context):
        for slot in context.active_object.material_slots:
            mat = slot.material
            if mat and mat.use_nodes:
                bsdf = next((n for n in mat.node_tree.nodes if n.type == 'BSDF_PRINCIPLED'), None)
                if bsdf:
                    bsdf.inputs['Metallic'].default_value = 0.0
                    alpha_in = bsdf.inputs['Alpha']
                    if alpha_in.is_linked:
                        for l in alpha_in.links:
                            mat.node_tree.links.remove(l)
                    alpha_in.default_value = 1.0
                mat.blend_method = 'OPAQUE'
        return {'FINISHED'}