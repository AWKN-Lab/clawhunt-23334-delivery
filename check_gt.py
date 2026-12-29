"""Blender 5: verify the delivered rest pose, extension and return. No file is saved."""
import bpy
import sys

ORDER = 23334
scene = bpy.context.scene
objects = scene.objects
root = objects.get("Drone_Root")
body_name = {23331: "BodyShell", 23334: "Hull", 23335: "BodyFrame"}[ORDER]
pairs = [("Motor", "Prop")] if ORDER != 23335 else [("MotorTop", "PropTop"), ("MotorLow", "PropLow")]
count = 6 if ORDER == 23334 else 4
rotors = [(a + str(i), b + str(i)) for i in range(count) for a,b in pairs]
names = [body_name] + [name for pair in rotors for name in pair]
valid = root is not None and all(objects.get(k) is not None and objects[k].type == "MESH"
                                 and len(objects[k].data.vertices) > 0 and not objects[k].hide_render
                                 for k in names)
packed = not bpy.utils.blend_paths(packed=False)

def snapshot():
    root.update_tag()
    bpy.context.view_layer.update()
    graph = bpy.context.evaluated_depsgraph_get()
    data = {}
    for k in names:
        part = objects[k].evaluated_get(graph)
        data[k] = (part.matrix_world.translation.copy(), part.dimensions.copy())
    return data

def verify():
    key = "arm_length"
    if not valid or root.get(key) != 1.0 or root.get("explode") != 0.0:
        return False
    initial = root[key]
    baseline = snapshot()
    ok = root.id_properties_ui(key).as_dict().get("default") == initial
    try:
        for trial in (0.8, 1.25):
            root[key] = trial
            moved = snapshot()
            ok &= supported()
            ok &= (moved[body_name][0] - baseline[body_name][0]).length < 1e-5
            for motor, prop in rotors:
                p, size = moved[motor]
                q = moved[prop][0]
                ok &= (p.xy - q.xy).length < 0.001
                ok &= (p.xy.length - baseline[motor][0].xy.length) * (trial - initial) > 0.002
                ok &= (size - baseline[motor][1]).length < 0.001
    finally:
        root[key] = initial
        restored = snapshot()
    return ok and all((restored[k][j]-baseline[k][j]).length < 1e-5 for k in names for j in (0,1))

button, port, foot_prefix, plane = {
    23331: ("GF_PowerRing", "ChargePort", "GF_Foot", "Ground"),
    23334: ("PowerButton", "SidePort1", "FootCap", "Ground"),
    23335: ("TopButton", "PortUSB1", "Foot", "GrassGround")
}[ORDER]
feet = [o for o in objects if o.name.startswith(foot_prefix) and not o.hide_render]
valid &= len(feet) == 4 and all(objects.get(k) is not None for k in (button, port, plane))
valid &= any(c.type == "LIMIT_ROTATION" and not c.mute for o in objects for c in o.constraints)

def supported():
    graph = bpy.context.evaluated_depsgraph_get()
    def bottom(source):
        obj = source.evaluated_get(graph)
        return min((obj.matrix_world @ v.co).z for v in obj.data.vertices)
    floor = bottom(objects[plane])
    return max(abs(bottom(o) - floor) for o in feet) < 1e-6

def lighting():
    if not valid or root.get("led_power") != 1.0:
        return False
    tree = objects[button].active_material.node_tree
    groups = [node for node in tree.nodes if node.type == "GROUP" and node.node_tree.name == "Status | LED response"]
    if len(groups) != 1 or not groups[0].outputs[0].is_linked:
        return False
    try:
        for power in (0.0, 2.0, 1.0):
            root["led_power"] = power
            snapshot()
            if abs(groups[0].inputs[0].default_value - power) > 1e-6:
                return False
    finally:
        root["led_power"] = 1.0
        snapshot()
    return True

parameters = verify() and supported() and lighting()
for key, passed in (("objects", valid), ("parameters", parameters), ("packed-resources", packed)):
    print("PASS" if passed else "FAIL", key)
sys.exit(0 if valid and parameters and packed else 1)
