import bpy

# ------------------------
# Callbacks & Handlers
# ------------------------


def update_action_callback(self, context):
    """Set active action on the object when changed in addon."""
    obj = context.active_object
    if not obj or not self.active_action:
        return
    if not obj.animation_data:
        obj.animation_data_create()

    obj.animation_data.action = self.active_action

    # Update slots if any
    if hasattr(self.active_action, "slots") and len(self.active_action.slots) > 0:
        suitable = obj.animation_data.action_suitable_slots
        target = suitable[0] if suitable else self.active_action.slots[0]
        try:
            obj.animation_data.action_slot = target
            target.name_display = self.active_action.name
        except:
            pass

    for area in context.screen.areas:
        area.tag_redraw()


def update_slot_callback(self, context):
    """Set the active slot on the object when changed in addon."""
    obj = context.active_object
    if not obj or not obj.animation_data or self.active_slot == "NONE":
        return

    action = self.active_action
    if action:
        slot_obj = action.slots.get(self.active_slot)
        if slot_obj:
            try:
                obj.animation_data.action_slot = slot_obj
            except:
                pass


def mlbb_sync_with_active_object(scene):
    """Sync addon active action/slot with currently active object."""
    props = scene.mlbb_fix_props
    obj = bpy.context.active_object

    if not obj or not hasattr(obj, "animation_data") or not obj.animation_data:
        return

    if obj.animation_data.action != props.active_action:
        props.active_action = obj.animation_data.action

    slot_id = obj.animation_data.action_slot.identifier if obj.animation_data.action_slot else "NONE"
    if slot_id != props.active_slot:
        props.active_slot = slot_id


# ------------------------
# Bake Range Sync
# ------------------------

def sync_bake_range_with_timeline(scene):
    """Sync timeline -> addon properties on frame change."""
    props = scene.mlbb_fix_props
    changed = False

    if scene.frame_start != props.bake_start:
        props.bake_start = scene.frame_start
        changed = True
    if scene.frame_end != props.bake_end:
        props.bake_end = scene.frame_end
        changed = True

    if changed:
        # Redraw sidebar UI
        for window in bpy.context.window_manager.windows:
            for area in window.screen.areas:
                if area.type == 'VIEW_3D':
                    area.tag_redraw()


def sync_addon_with_timeline(scene):
    """Depsgraph handler for instant UI update of bake range."""
    props = scene.mlbb_fix_props
    frame_changed = False

    if props.bake_start != scene.frame_start:
        props.bake_start = scene.frame_start
        frame_changed = True
    if props.bake_end != scene.frame_end:
        props.bake_end = scene.frame_end
        frame_changed = True

    if frame_changed:
        # Redraw 3D View
        for window in bpy.context.window_manager.windows:
            for area in window.screen.areas:
                if area.type == 'VIEW_3D':
                    area.tag_redraw()


def update_timeline_from_addon(self, context):
    """Sync addon properties -> timeline."""
    scene = context.scene
    scene.frame_start = self.bake_start
    scene.frame_end = self.bake_end


# ------------------------
# Action Slots System
# ------------------------

def get_action_slots(self, context):
    items = []
    action = self.active_action
    if action and hasattr(action, "slots") and len(action.slots) > 0:
        for i, slot in enumerate(action.slots):
            items.append(
                (slot.identifier, slot.name_display, f"ID: {slot.identifier}", 'ANIM', i)
            )
    else:
        items.append(("NONE", "No Slots Available", "", 'ERROR', 0))
    return items


# ------------------------
# Property Groups
# ------------------------

class MLBB_ActionListItem(bpy.types.PropertyGroup):
    is_selected: bpy.props.BoolProperty(name="", default=True)
    action_name: bpy.props.StringProperty(name="")
    manual_name: bpy.props.StringProperty(name="Manual Name")

class MLBB_QuickFix_Props(bpy.types.PropertyGroup):
    # --- Section Toggles ---
    show_renamer: bpy.props.BoolProperty(name="Rename Actions", default=True)
    show_game_tools: bpy.props.BoolProperty(default=False)   
    show_utilities: bpy.props.BoolProperty(name="Utilities", default=False)

    # --- Naming ---
    base_name: bpy.props.StringProperty(name="Hero", default="")
    suffix_name: bpy.props.StringProperty(name="Extra", default="")
    export_name: bpy.props.StringProperty(name="File Name", default="")

    rename_mode: bpy.props.EnumProperty(
        name="Mode",
        items=[('in_game', "In Game", ""), ('entrance', "Entrance", "")],
        default='in_game'
    )

    action_prefix: bpy.props.StringProperty(
        name="Action Prefix",
        description="Prefix for baked action names",
        default=""
    )

    # --- Action Editor ---
    active_action: bpy.props.PointerProperty(
        name="Action",
        type=bpy.types.Action,
        update=update_action_callback
    )

    active_slot: bpy.props.EnumProperty(
        name="Slot",
        items=get_action_slots,
        update=update_slot_callback
    )

    # --- Bake Range (Armature & Objects) ---
    bake_start: bpy.props.IntProperty(
        name="Start Frame",
        default=1,
        update=update_timeline_from_addon
    )
    bake_end: bpy.props.IntProperty(
        name="End Frame",
        default=250,
        update=update_timeline_from_addon
    )

    # --- Action Checklist ---
    action_checklist: bpy.props.CollectionProperty(type=MLBB_ActionListItem)
    list_index: bpy.props.IntProperty(name="Index", default=0)

    # --- Find & Replace ---
    find_name: bpy.props.StringProperty(name="Find")
    replace_name: bpy.props.StringProperty(name="Replace")
    rename_preview_count: bpy.props.IntProperty(name="Matches", default=0)

# ------------------------
# Register / Unregister Handlers
# ------------------------

def register_handlers():
    # Frame change handler
    if sync_bake_range_with_timeline not in bpy.app.handlers.frame_change_post:
        bpy.app.handlers.frame_change_post.append(sync_bake_range_with_timeline)
    # Depsgraph handler for instant UI sync
    if sync_addon_with_timeline not in bpy.app.handlers.depsgraph_update_post:
        bpy.app.handlers.depsgraph_update_post.append(sync_addon_with_timeline)


def unregister_handlers():
    if sync_bake_range_with_timeline in bpy.app.handlers.frame_change_post:
        bpy.app.handlers.frame_change_post.remove(sync_bake_range_with_timeline)
    if sync_addon_with_timeline in bpy.app.handlers.depsgraph_update_post:
        bpy.app.handlers.depsgraph_update_post.remove(sync_addon_with_timeline)