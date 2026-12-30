"""Camera, light rigs and Cycles settings."""
import os
from .core import *

# % of 720x1280, samples, true 3D motion blur (beautiful, about 5x slower on a CPU; the others get it in post.py)
QUALITY = {'draft': (25, 6, False), 'preview': (50, 10, False), 'final': (100, 14, False), 'max': (150, 48, True)}

def setup(quality='final', fps=24, size=(720, 1280), exposure=0.0, view='Khronos PBR Neutral', gpu=True):
    bpy.ops.preferences.addon_enable(module='cycles')
    sc = bpy.context.scene; r, c = sc.render, sc.cycles; pct, spp, mb = QUALITY[quality]
    r.engine = 'CYCLES'; c.device = 'CPU'
    if gpu:
        try:
            pr = bpy.context.preferences.addons['cycles'].preferences
            for kind in ('OPTIX', 'CUDA', 'HIP', 'METAL', 'ONEAPI'):
                try: pr.compute_device_type = kind
                except TypeError: continue
                pr.get_devices(); dv = [d for d in pr.devices if d.type == kind]
                if dv:
                    for d in pr.devices: d.use = d.type == kind
                    c.device = 'GPU'; break
        except Exception: pass
    r.resolution_x, r.resolution_y, r.resolution_percentage, r.fps = *size, pct, fps
    c.samples = spp; c.use_adaptive_sampling = True; c.adaptive_threshold = .06; c.adaptive_min_samples = max(4, spp // 3)
    c.use_denoising = True; c.denoiser = 'OPENIMAGEDENOISE'; c.denoising_input_passes = 'RGB_ALBEDO_NORMAL'; c.denoising_prefilter = 'FAST'
    c.max_bounces = 3; c.diffuse_bounces = 2; c.glossy_bounces = 2; c.transmission_bounces = 2; c.transparent_max_bounces = 6
    c.caustics_reflective = c.caustics_refractive = False; c.sample_clamp_indirect = 3; c.sample_clamp_direct = 12; c.use_light_tree = False
    r.use_persistent_data = True; r.use_motion_blur = mb; r.motion_blur_shutter = .45
    r.image_settings.file_format = 'JPEG'; r.image_settings.quality = 96; r.use_file_extension = True
    try: sc.view_settings.view_transform = view
    except TypeError: sc.view_settings.view_transform = 'AgX'
    sc.view_settings.exposure = exposure
    return sc

class Cam:
    """A camera you aim by naming two points: where it is and what it looks at. lens in mm, fstop small = blurry background."""
    def __init__(s, lens=40, fstop=2.8):
        d = bpy.data.cameras.new('cam'); s.d = d; s.o = link(bpy.data.objects.new('cam', d)); bpy.context.scene.camera = s.o
        d.sensor_fit = 'VERTICAL'; d.sensor_height = 36; d.lens = lens; d.dof.use_dof = True; d.dof.aperture_fstop = fstop; d.clip_end = 2000; d.clip_start = .02
    def track(s, T): T.add(s.o); T.val(s.d, 'lens'); T.val(s.d.dof, 'focus_distance'); return s
    def look(s, pos, at, lens=None, focus=None, roll=0.0, shake=0.0, t=0.0, seed=0):
        pos, at = Vector(pos), Vector(at)
        if shake:
            pos = pos + Vector((noise1(t * 19, seed), noise1(t * 17, seed + 5) * .4, noise1(t * 23, seed + 9))) * shake; at = at + Vector((noise1(t * 21, seed + 2), 0, noise1(t * 18, seed + 7))) * shake * .8
        s.o.location = pos; q = (at - pos).to_track_quat('-Z', 'Y'); e = q.to_matrix().to_4x4() @ Matrix.Rotation(roll, 4, 'Z'); s.o.rotation_euler = e.to_euler()
        if lens: s.d.lens = lens
        s.d.dof.focus_distance = (Vector(focus) - pos).length if focus is not None else (at - pos).length

def still(path, frame=None):
    sc = bpy.context.scene
    if frame is not None: sc.frame_set(int(frame))
    sc.render.filepath = path; bpy.ops.render.render(write_still=True)
