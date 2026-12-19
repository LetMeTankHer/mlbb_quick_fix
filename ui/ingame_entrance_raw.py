import bpy


def draw_game_tools_section(layout, props):
    """
    MLBB-styled UI:
    Dark, compact, structured panels
    """

    # ======================
    # MAIN WRAPPER
    # ======================
    layout.separator(factor=0.3)

    main_box = layout.box()
    main_box.scale_y = 1.05

    row = main_box.row()
    row.prop(
        props,
        "show_game_tools",
        icon='TRIA_DOWN' if props.show_game_tools else 'TRIA_RIGHT',
        emboss=False,
        text="Game Tools"
    )

    if not props.show_game_tools:
        return

    col = main_box.column(align=True)

    # =====================================================
    # ACTION
    # =====================================================
    action_box = col.box()
    action_box.label(
        text="Action",
        icon='ACTION'
    )

    row_action = action_box.row(align=True)
    row_action.scale_y = 1.15

    row_action.operator(
        "mlbb.action_nav",
        text="",
        icon='TRIA_LEFT'
    ).direction = "PREV"

    row_action.prop(
        props,
        "active_action",
        text=""
    )

    row_action.operator(
        "mlbb.action_nav",
        text="",
        icon='TRIA_RIGHT'
    ).direction = "NEXT"

    action_box.prop(
        props,
        "active_slot",
        text="Slot"
    )

    col.separator(factor=0.6)

    # =====================================================
    # MODEL FIXES
    # =====================================================
    fix_box = col.box()
    fix_box.label(
        text="Model Fixes",
        icon='TOOL_SETTINGS'
    )

    fix_col = fix_box.column(align=True)
    fix_col.scale_y = 1.2

    fix_col.operator(
        "mlbb.rotate_bones",
        icon='FORCE_BOID'
    )

    fix_col.operator(
        "mlbb.fix_materials",
        icon='NODE_MATERIAL'
    )

    col.separator(factor=0.6)

    # =====================================================
    # BAKE SYSTEM
    # =====================================================
    bake_box = col.box()
    bake_box.label(
        text="Bake System",
        icon='CAMERA_DATA'
    )

    bake_col = bake_box.column(align=True)

    bake_col.operator(
        "mlbb.add_entrance_camera",
        text="Add Entrance Camera",
        icon='OUTLINER_OB_CAMERA'
    )

    bake_col.separator()

    # -----------------------------------------------------
    # Frame Range
    # -----------------------------------------------------
    range_box = bake_col.box()
    range_box.label(
        text="Frame Range",
        icon='PRESET'
    )

    range_row = range_box.row(align=True)

    range_row.prop(
        props,
        "bake_start",
        text="Start"
    )

    range_row.prop(
        props,
        "bake_end",
        text="End"
    )

    # -----------------------------------------------------
    # Naming System
    # -----------------------------------------------------
    prefix_box = bake_col.box()
    prefix_box.label(
        text="Naming System",
        icon='FONT_DATA'
    )

    prefix_box.prop(
        props,
        "action_prefix",
        text="Prefix"
    )

    bake_col.separator()

    # -----------------------------------------------------
    # Bake Buttons
    # -----------------------------------------------------
    bake_row = bake_col.row(align=True)
    bake_row.scale_y = 1.4

    bake_row.operator(
        "mlbb.bake_armature",
        text="Bake Armature",
        icon='ACTION'
    )

    bake_row.operator(
        "mlbb.bake_object",
        text="Bake Camera",
        icon='CAMERA_DATA'
    )

    col.separator(factor=0.7)

    # =====================================================
    # SETUP
    # =====================================================
    setup_box = col.box()
    setup_box.label(
        text="Setup",
        icon='PREFERENCES'
    )

    setup_col = setup_box.column(align=True)
    setup_col.scale_y = 1.2

    setup_col.operator(
        "mlbb.setup_ortho_camera",
        text="Setup Orthographic Camera",
        icon='CAMERA_DATA'
    )

    setup_col.operator(
        "mlbb.setup_hdri",
        text="Setup Environment",
        icon='WORLD'
    )

    setup_col.operator(
        "mlbb.full_scene_cleanup",
        text="Full Scene Cleanup",
        icon='FILE_REFRESH'
    )

    col.separator(factor=0.7)

    # =====================================================
    # EXPORT
    # =====================================================
    export_box = col.box()
    export_box.label(
        text="Export",
        icon='EXPORT'
    )

    export_col = export_box.column(align=True)

    export_col.label(
        text="Select Armature + Meshes before export",
        icon='INFO'
    )

    export_col.prop(
        props,
        "export_name",
        text="File Name"
    )

    export_col.separator(factor=0.3)

    export_col.operator(
        "mlbb.export_glb",
        text="Export GLB",
        icon='EXPORT'
    )