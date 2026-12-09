"""Render the standard reference views of the v7 coop into models/renders_v7/.
Run headless: blender -b -P render_views_v7.py (opens chicken_coop_v7.blend itself)
Rebuild the model first (chicken_coop_model_v7.py) if the design changed.
Temporarily poses the openable parts (window, nest lid, wheel arms, ramp) and restores them."""
import math
import os
import bpy
from mathutils import Vector

OUT = r"C:\Lucho\rancho\IA\chicken_coop\models\renders_v7"
os.makedirs(OUT, exist_ok=True)
sc = bpy.context.scene
for eng in ("BLENDER_EEVEE", "BLENDER_EEVEE_NEXT", "BLENDER_WORKBENCH"):
    try:
        sc.render.engine = eng
        break
    except TypeError:
        pass
sc.render.resolution_x, sc.render.resolution_y = 1600, 900
bpy.ops.wm.open_mainfile(filepath=OUT.replace("renders_v7", "chicken_coop_v7.blend"))
sc = bpy.context.scene
for eng in ("BLENDER_EEVEE", "BLENDER_EEVEE_NEXT", "BLENDER_WORKBENCH"):
    try:
        sc.render.engine = eng
        break
    except TypeError:
        pass
sc.render.resolution_x, sc.render.resolution_y = 1600, 900
cam = sc.camera
O = bpy.data.objects
SHELL = bpy.data.collections["Coop_House_Shell"]

# name: (camera location, look-at target, pose)
VIEWS = {
    "01_photo_match_back_west": ((-1.4, 3.6, 1.7), (0.7, 2.0, 0.7), None),
    "02_overview_front": ((-3.8, -6.2, 3.4), (2.0, 1.0, 0.8), None),
    "03_overview_back": ((7.5, 7.0, 3.6), (1.8, 1.0, 0.7), None),
    "04_back_window_closed": ((0.5, 3.8, 1.2), (0.5, 2.0, 0.7), None),
    "05_back_window_open": ((0.5, 3.8, 1.2), (0.5, 2.0, 0.7), "bwin_open"),
    "06_west_end_window": ((-3.0, -2.2, 1.8), (0.0, 1.0, 0.9), None),
    "07_two_rooms_from_above": ((0.5, 1.1, 4.2), (0.5, 1.1, 0.3), "no_roof"),
    "08_two_rooms_cutaway_side": ((3.5, 1.1, 1.6), (0.5, 1.1, 0.5), "no_roof_east"),
    "09_house_floor_structure": ((-2.8, 3.8, 1.9), (0.5, 1.0, 0.35), "no_shell"),
    "10_ramp_parked": ((3.6, -2.2, 1.3), (2.2, 0.5, 0.5), None),
    "11_back_door_closed": ((3.6, 5.6, 1.4), (2.9, 2.0, 0.7), None),
    "12_roof_from_above": ((-2.0, -2.5, 4.2), (1.0, 1.0, 1.6), None),
}

for name, (loc, tgt, pose) in VIEWS.items():
    undo = []
    if pose == "bwin_open":
        h = O["back_window_hinge"]
        undo.append((h, "rotation_euler", h.rotation_euler.copy()))
        h.rotation_euler.z = math.radians(75)
    if pose in ("no_roof", "no_roof_east"):
        for o in SHELL.objects:
            if o.name.startswith("house_roof") or (pose == "no_roof_east" and o.name == "house_east"):
                undo.append((o, "hide_render", o.hide_render))
                o.hide_render = True
    if pose == "no_shell":
        for o in SHELL.objects:
            undo.append((o, "hide_render", o.hide_render))
            o.hide_render = True
    cam.location = loc
    cam.rotation_euler = (Vector(tgt) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
    sc.render.filepath = OUT + "\\" + name + ".png"
    for attempt in range(4):        # Blender sometimes fails to save a still intermittently
        try:
            bpy.ops.render.render(write_still=True)
            break
        except RuntimeError:
            if attempt == 3:
                raise
    for o, attr, val in undo:
        setattr(o, attr, val)

cam.location = VIEWS["02_overview_front"][0]
cam.rotation_euler = (Vector(VIEWS["02_overview_front"][1]) - Vector(cam.location)).to_track_quat("-Z", "Y").to_euler()
print("rendered", len(VIEWS), "views to", OUT)
