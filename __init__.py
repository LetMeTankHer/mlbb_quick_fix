bl_info = {
    "name": "MLBB QuickFix",
    "author": "LetMeTankHer",
    "version": (1, 0, 1),
    "blender": (5, 0, 1),
    "location": "View 3D > Sidebar > MLBB",
    "description": "Naming, Navigation, Slots, Bake, Camera, Export, and Utilities",
    "category": "Object",
}

import bpy

# ------------------------
# Import submodules
# ------------------------
from .properties import *
from .operators import *
from .ui import *

# ------------------------
# Class registration order
# ------------------------
classes = (
    # Properties (register PropertyGroups first!)
    MLBB_ActionListItem,
    MLBB_QuickFix_Props,

    # UI
    MLBB_UL_ActionList,
    VIEW3D_PT_MLBB_MainPanel,

    # Operators
    MLBB_OT_AutoScan,
    MLBB_OT_DeleteAction,
    MLBB_OT_SelectionControl,
    MLBB_OT_UnifiedRename,
    MLBB_OT_RotateBones,
    MLBB_OT_FixInGameMaterials,
    MLBB_OT_ExportGLB,
    MLBB_OT_AddEntranceCamera,
    MLBB_OT_SetupOrthoCamera,
    MLBB_OT_SetupHDRI,
    MLBB_OT_BakeArmature,
    MLBB_OT_BakeObject,
    MLBB_OT_BoneShape,
    MLBB_OT_BoneScaleEdit,
    MLBB_OT_ActionNav,
    MLBB_OT_FullSceneCleanup,
    MLBB_OT_RemoveZeroWeightVG,
    MLBB_OT_SyncAllDataNames,
    MLBB_OT_PreviewRename,
    MLBB_OT_FindReplaceNames,
    MLBB_OT_RemoveLastSuffix,
)

# ------------------------
# Register / Unregister
# ------------------------
def register():
    for cls in classes:
        try:
            bpy.utils.register_class(cls)
        except ValueError:
            # Already registered, safe to skip
            pass

    bpy.types.Scene.mlbb_fix_props = bpy.props.PointerProperty(type=MLBB_QuickFix_Props)
    register_handlers()

    if mlbb_sync_with_active_object not in bpy.app.handlers.depsgraph_update_post:
        bpy.app.handlers.depsgraph_update_post.append(mlbb_sync_with_active_object)


def unregister():
    if mlbb_sync_with_active_object in bpy.app.handlers.depsgraph_update_post:
        bpy.app.handlers.depsgraph_update_post.remove(mlbb_sync_with_active_object)

    unregister_handlers()

    if hasattr(bpy.types.Scene, "mlbb_fix_props"):
        del bpy.types.Scene.mlbb_fix_props

    for cls in reversed(classes):
        try:
            bpy.utils.unregister_class(cls)
        except ValueError:
            pass

if __name__ == "__main__":
    register()