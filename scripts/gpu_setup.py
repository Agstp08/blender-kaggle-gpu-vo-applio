# gpu_setup.py - run inside Blender with -P.
# Turns on Cycles GPU rendering. Tries OptiX first (fastest on T4),
# falls back to CUDA when OptiX is not offered.
# Usage:
#   blender -b scene.blend -E CYCLES -P gpu_setup.py -o /kaggle/working/frame_#### -f 1

import bpy


def enable_gpu():
    prefs = bpy.context.preferences
    cycles_prefs = prefs.addons["cycles"].preferences

    # Try OptiX first, then CUDA. Both are GPU back ends for Cycles.
    for backend in ("OPTIX", "CUDA"):
        try:
            cycles_prefs.compute_device_type = backend
        except Exception:
            continue
        cycles_prefs.get_devices()
        devices = [d for d in cycles_prefs.devices if d.type in ("OPTIX", "CUDA")]
        if devices:
            for d in devices:
                d.use = True
            print(f"GPU backend active: {backend} ({len(devices)} device(s))")
            break
    else:
        print("WARNING: no GPU device found, rendering will fall back to CPU")

    scene = bpy.context.scene
    scene.cycles.device = "GPU"
    # Keep denoising on for the cleaner look the reference video uses.
    scene.cycles.use_denoising = True


enable_gpu()
