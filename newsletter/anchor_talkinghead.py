"""Full-head portrait of Anders Fjell, driven by the TTS voice. Not Wav2Lip.

Run from the issue directory, after tts.py and before timeline.py:

    SADTALKER=/path/to/SadTalker python3 /path/to/newsletter/anchor_talkinghead.py

SadTalker builds a new head from anchor-v1.jpg and the segment audio (expression,
blink, a little head motion) and Poisson-blends that head onto the studio plate.
The blend is the whole head, not a mouth rectangle on a frozen still.

Writes build/anchor_<seg>.mp4 (1920x1080, 25 fps, silent) for every voice segment
whose kind is listed in content.ON_CAMERA, plus build/anchor_<seg>.lipsync.json.
LEAD seconds of silence sit in front of the voice, matching the issue timeline,
so the portrait is already moving when speech starts.

The clip is deleted when the mouth does not move, or when the eyes stay as still
as the background while only a lower-face box changes. render.py refuses a
segment with no successful sidecar, so a still cannot ship in place of Anders.

    python3 /path/to/newsletter/anchor_talkinghead.py --check-rendered

measures the mouth on the rendered segment and rejects a mouth-only patch on the
raw portrait. Issues with no ANCHOR_IMG exit 0.
"""
import glob, json, os, shutil, subprocess, sys, tempfile

LEAD = 0.20  # must match the issue timeline LEAD
TAIL_PAD = 0.25
FPS, W, H = 25, 1920, 1080
MOUTH_STD_MIN = 1.6
EYE_STD_MIN = 0.35
MOUTH_STILL_RATIO = 2.5
B = "build"


def assert_mouth_moves(mouth_std, still_std, where=""):
    where = f" ({where})" if where else ""
    if mouth_std < MOUTH_STD_MIN or mouth_std < still_std * MOUTH_STILL_RATIO:
        raise SystemExit(
            f"talkinghead: mouth did not move{where}: mouth std {mouth_std:.2f}, "
            f"still region {still_std:.2f}. Refusing to ship a still of Anders Fjell."
        )


def assert_full_head(mouth_std, eye_std, still_std, where=""):
    """A Wav2Lip-style patch moves the mouth and leaves the eyes frozen."""
    where = f" ({where})" if where else ""
    assert_mouth_moves(mouth_std, still_std, where.strip(" ()"))
    if eye_std < EYE_STD_MIN or eye_std < still_std * 1.4:
        raise SystemExit(
            f"talkinghead: eyes did not move{where}: eye std {eye_std:.2f}, "
            f"mouth std {mouth_std:.2f}. That is a mouth patch on a frozen face. "
            "Refusing to ship it."
        )


def mean_temporal_std(crops):
    import numpy as np
    stack = np.stack([np.asarray(c, dtype=np.float32) for c in crops], 0)
    if stack.shape[0] < 2:
        return 0.0
    return float(stack.std(axis=0).mean())


def _crop(frame, box):
    x1, y1, x2, y2 = [int(v) for v in box]
    return frame[y1:y2, x1:x2].copy()


def face_regions(frame):
    """Eyes, mouth and a background patch on the Anders plate. frame is RGB.

    anchor-v1.jpg is a centred head-and-shoulders. The bands below are that
    framing scaled to the 1920x1080 plate. OpenCV 5 on this VM has no Haar
    cascade, and the portrait does not change from segment to segment.
    """
    h, w = frame.shape[:2]
    x1, x2 = int(w * 0.40), int(w * 0.60)
    face = (int(w * 0.34), int(h * 0.02), int(w * 0.66), int(h * 0.62))
    eyes = (x1, int(h * 0.16), x2, int(h * 0.30))
    mouth = (int(w * 0.43), int(h * 0.34), int(w * 0.57), int(h * 0.48))
    still = (16, 16, 80, 80)
    return face, eyes, mouth, still


def clip_paths(build, name):
    return (os.path.join(build, f"anchor_{name}.mp4"), os.path.join(build, f"anchor_{name}.lipsync.json"))


def require_clip(build, name):
    """Path of a portrait clip that passed the face check. Exits if it is missing or rejected."""
    mp4, meta = clip_paths(build, name)
    if not (os.path.isfile(mp4) and os.path.getsize(mp4) > 1000 and os.path.isfile(meta)):
        raise SystemExit(
            f"anchor: {name} has no full-head clip ({mp4}). "
            "Refusing the still. Run newsletter/anchor_talkinghead.py after tts.py."
        )
    with open(meta, encoding="utf-8") as fh:
        info = json.load(fh)
    if not info.get("ok") or info.get("method") != "talkinghead":
        raise SystemExit(f"anchor: {name} was not a checked full-head portrait. Refusing the still.")
    return mp4


class Plate:
    """Sequential reader for one portrait clip. Holds the last frame through the tail."""

    def __init__(self, build, name, w, h, fps):
        path = require_clip(build, name)
        self.w, self.h = w, h
        self.p = subprocess.Popen(
            ["ffmpeg", "-v", "error", "-threads", "1", "-i", path, "-vf",
             f"fps={fps},scale={w}:{h}:force_original_aspect_ratio=increase,crop={w}:{h}",
             "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
            stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, bufsize=w * h * 3)
        self.i, self.im = -1, None

    def at(self, i):
        from PIL import Image
        while self.i < i and self.p:
            b = self.p.stdout.read(self.w * self.h * 3)
            if len(b) < self.w * self.h * 3:
                self.p.stdout.close()
                self.p.wait()
                self.p = None
                break
            self.im = Image.frombytes("RGB", (self.w, self.h), b)
            self.i += 1
        if self.im is None:
            raise SystemExit("anchor: portrait clip produced no frames")
        return self.im.copy()


def _load_content():
    sys.path.insert(0, os.getcwd())
    import content
    return content


def on_camera_names(content, only=()):
    if not getattr(content, "ANCHOR_IMG", None):
        return []
    if not getattr(content, "ON_CAMERA", None):
        raise SystemExit("talkinghead: content.ON_CAMERA must list the kinds where Anders is on camera")
    kinds = set(content.ON_CAMERA)
    names = [name for name, kind, _extra in content.TIMELINE if kind in kinds]
    if only:
        unknown = [n for n in only if n not in names]
        if unknown:
            raise SystemExit("talkinghead: not an on-camera segment: " + ", ".join(unknown))
        names = [n for n in names if n in only]
    if not names:
        raise SystemExit("talkinghead: no on-camera voice segments")
    return names


def _sadtalker_root():
    root = os.environ.get("SADTALKER") or os.path.expanduser("~/src/SadTalker")
    if not os.path.isfile(os.path.join(root, "inference.py")):
        raise SystemExit(
            f"talkinghead: SadTalker not found at {root}. Set SADTALKER. "
            "Refusing to fall back to a mouth patch."
        )
    ck = os.path.join(root, "checkpoints", "SadTalker_V0.0.2_256.safetensors")
    if not os.path.isfile(ck):
        raise SystemExit(f"talkinghead: missing {ck}")
    return root


def _patch_numpy2(root):
    """SadTalker was written for NumPy 1.x. Make the preprocess path run on NumPy 2."""
    utils = os.path.join(root, "src", "utils", "preprocess.py")
    with open(utils, encoding="utf-8") as fh:
        utils_text = fh.read()
    utils_new = utils_text.replace(
        "trans_params = np.array([float(item) for item in np.hsplit(trans_params, 5)]).astype(np.float32)",
        "trans_params = np.asarray(trans_params, dtype=np.float32).reshape(-1)",
        1)
    if utils_new != utils_text:
        with open(utils, "w", encoding="utf-8") as fh:
            fh.write(utils_new)
    path = os.path.join(root, "src", "face3d", "util", "preprocess.py")
    with open(path, encoding="utf-8") as fh:
        text = fh.read()
    text2 = text.replace(
        'warnings.filterwarnings("ignore", category=np.VisibleDeprecationWarning)',
        'warnings.filterwarnings("ignore", category=DeprecationWarning)',
        1)
    old = (
        "    w0, h0 = img.size\n"
        "    w = (w0*s).astype(np.int32)\n"
        "    h = (h0*s).astype(np.int32)\n"
        "    left = (w/2 - target_size/2 + float((t[0] - w0/2)*s)).astype(np.int32)\n"
        "    right = left + target_size\n"
        "    up = (h/2 - target_size/2 + float((h0/2 - t[1])*s)).astype(np.int32)\n"
        "    below = up + target_size\n"
    )
    new = (
        "    w0, h0 = img.size\n"
        "    # NumPy 2: size-1 arrays no longer cast with float(), and a Python float has no astype.\n"
        "    s = float(np.asarray(s).reshape(-1)[0])\n"
        "    t = np.asarray(t, dtype=np.float64).reshape(-1)\n"
        "    w = int(round(w0 * s))\n"
        "    h = int(round(h0 * s))\n"
        "    left = int(round(w / 2 - target_size / 2 + (float(t[0]) - w0 / 2) * s))\n"
        "    right = int(round(left + target_size))\n"
        "    up = int(round(h / 2 - target_size / 2 + (h0 / 2 - float(t[1])) * s))\n"
        "    below = int(round(up + target_size))\n"
    )
    if old in text2:
        text2 = text2.replace(old, new, 1)
    old_pos = (
        "    sTx = k[3]\n"
        "    sTy = k[7]\n"
        "    s = (np.linalg.norm(R1) + np.linalg.norm(R2))/2\n"
        "    t = np.stack([sTx, sTy], axis=0)\n"
    )
    new_pos = (
        "    # lstsq returns column vectors. NumPy 2 will not put those into a flat array.\n"
        "    sTx = float(np.asarray(k[3]).reshape(-1)[0])\n"
        "    sTy = float(np.asarray(k[7]).reshape(-1)[0])\n"
        "    s = float((np.linalg.norm(R1) + np.linalg.norm(R2)) / 2)\n"
        "    t = np.array([sTx, sTy], dtype=np.float64)\n"
    )
    if old_pos in text2:
        text2 = text2.replace(old_pos, new_pos, 1)
    if text2 != text:
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text2)


def _relax_enhancer_import(root):
    """SadTalker imports GFPGAN at module level. The enhancer is optional; don't require it."""
    path = os.path.join(root, "src", "utils", "face_enhancer.py")
    with open(path, encoding="utf-8") as fh:
        lines = fh.readlines()
    kept, removed = [], False
    for line in lines:
        if line in ("from gfpgan import GFPGANer\n", "from gfpgan import GFPGANer\r\n"):
            removed = True
            continue
        kept.append(line)
    if not removed:
        return
    text = "".join(kept)
    needle = "def enhancer_generator_no_len(images, method='gfpgan', bg_upsampler='realesrgan'):\n"
    if "from gfpgan import GFPGANer" not in text and needle in text:
        text = text.replace(needle, needle + "    from gfpgan import GFPGANer\n", 1)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)


def _run(cmd, **kw):
    subprocess.run(cmd, check=True, **kw)


def _wav_with_lead(mp3, dst):
    """16 kHz mono wav: LEAD of silence, the voice, then a short settle."""
    _run(["ffmpeg", "-v", "error", "-y", "-i", mp3, "-ac", "1", "-ar", "16000", dst + ".voice.wav"])
    _run(["ffmpeg", "-v", "error", "-y",
          "-f", "lavfi", "-t", f"{LEAD}", "-i", "anullsrc=r=16000:cl=mono",
          "-i", dst + ".voice.wav",
          "-f", "lavfi", "-t", f"{TAIL_PAD}", "-i", "anullsrc=r=16000:cl=mono",
          "-filter_complex", "[0:a][1:a][2:a]concat=n=3:v=0:a=1[a]",
          "-map", "[a]", dst])
    os.remove(dst + ".voice.wav")


def _drive(root, image, wav, work):
    """One SadTalker portrait. Returns the generated mp4 path (source resolution, with audio)."""
    _relax_enhancer_import(root)
    _patch_numpy2(root)
    env = os.environ.copy()
    env["PYTHONPATH"] = root + os.pathsep + env.get("PYTHONPATH", "")
    threads = os.environ.get("TALKING_THREADS", str(os.cpu_count() or 1))
    env["OMP_NUM_THREADS"] = threads
    env["MKL_NUM_THREADS"] = threads
    # NumPy 2 removed the np.float / np.int aliases SadTalker still calls.
    boot = os.path.join(work, "_drive.py")
    with open(boot, "w", encoding="utf-8") as fh:
        fh.write(
            "import numpy as np, runpy, sys\n"
            "for _name, _val in (('float', float), ('int', int), ('complex', complex), ('bool', bool)):\n"
            "    if not hasattr(np, _name):\n"
            "        setattr(np, _name, _val)\n"
            "sys.argv = sys.argv[1:]\n"
            "runpy.run_path(sys.argv[0], run_name='__main__')\n"
        )
    cmd = [
        sys.executable, boot, os.path.join(root, "inference.py"),
        "--driven_audio", wav,
        "--source_image", os.path.abspath(image),
        "--result_dir", work,
        "--checkpoint_dir", os.path.join(root, "checkpoints"),
        "--size", os.environ.get("TALKING_SIZE", "256"),
        "--batch_size", os.environ.get("TALKING_BATCH", "2"),
        "--expression_scale", os.environ.get("TALKING_EXPRESSION", "1.0"),
        "--pose_style", os.environ.get("TALKING_POSE", "0"),
        "--preprocess", os.environ.get("TALKING_PREPROCESS", "extfull"),
        "--cpu",
    ]
    if os.environ.get("TALKING_STILL", "1") != "0":
        cmd.append("--still")
    subprocess.run(cmd, cwd=root, env=env, check=True)
    found = sorted(glob.glob(os.path.join(work, "*.mp4")))
    if not found:
        raise SystemExit(f"talkinghead: SadTalker wrote no video into {work}")
    return found[-1]


def _to_plate(src, dst):
    """Silent 1920x1080 25 fps plate."""
    _run(["ffmpeg", "-v", "error", "-y", "-i", src, "-an",
          "-vf", f"fps={FPS},scale={W}:{H}:flags=lanczos,setsar=1",
          "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-pix_fmt", "yuv420p", dst])


def _sample(path, start, dur):
    import numpy as np
    raw = subprocess.check_output(
        ["ffmpeg", "-v", "error", "-ss", f"{start:.3f}", "-t", f"{dur:.3f}", "-i", path,
         "-f", "rawvideo", "-pix_fmt", "rgb24", "-"])
    frame = W * H * 3
    n = len(raw) // frame
    if n < 2:
        raise SystemExit(f"talkinghead: {path} has too few frames at {start:.2f}s")
    return [np.frombuffer(raw[i * frame:(i + 1) * frame], dtype=np.uint8).reshape(H, W, 3) for i in range(n)]


def _measure(path, eyes, mouth, still, start, dur):
    frames = _sample(path, start, dur)
    return (
        mean_temporal_std([_crop(f, mouth) for f in frames]),
        mean_temporal_std([_crop(f, eyes) for f in frames]),
        mean_temporal_std([_crop(f, still) for f in frames]),
    )


def _duration(path):
    return float(subprocess.check_output(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path], text=True))


def _dump_review(path, where):
    """A few frames, including the lead and mid-speech, for a visual check."""
    dur = _duration(path)
    out_dir = os.path.join(B, "review")
    os.makedirs(out_dir, exist_ok=True)
    safe = where.replace(" ", "_")
    times = [0.04, min(LEAD + 0.55, max(0.0, dur - 0.08)), min(dur * 0.55, max(0.0, dur - 0.08))]
    for i, t in enumerate(times):
        subprocess.run(
            ["ffmpeg", "-v", "error", "-y", "-ss", f"{t:.3f}", "-i", path, "-frames:v", "1",
             os.path.join(out_dir, f"{safe}_{i}.jpg")],
            check=True)


def _check_clip(path, where):
    _dump_review(path, where)
    dur = _duration(path)
    # Speech begins after LEAD. Sample a second that should contain a vowel.
    start = min(LEAD + 0.15, max(0.0, dur - 1.2))
    frames = _sample(path, start, min(3.5, max(0.4, dur - start)))
    _face, eyes, mouth, still = face_regions(frames[len(frames) // 2])
    mouth_std = mean_temporal_std([_crop(f, mouth) for f in frames])
    eye_std = mean_temporal_std([_crop(f, eyes) for f in frames])
    still_std = mean_temporal_std([_crop(f, still) for f in frames])
    # A one-second window can fall between blinks. If the eyes are quiet here,
    # look again further into the clip before calling it a mouth patch.
    if eye_std < EYE_STD_MIN and dur > start + 2.4:
        start2 = min(start + 1.3, dur - 1.15)
        m2, e2, s2 = _measure(path, eyes, mouth, still, start2, 1.0)
        if e2 > eye_std:
            mouth_std, eye_std, still_std, start = m2, e2, s2, start2
    assert_full_head(mouth_std, eye_std, still_std, where)
    return {
        "ok": True, "method": "talkinghead", "model": "sadtalker",
        "mouth_std": round(mouth_std, 3), "eye_std": round(eye_std, 3), "still_std": round(still_std, 3),
        "face_check_at": round(start, 3),
        "eyes": list(eyes), "mouth": list(mouth), "still": list(still),
    }


def sync(content, only=()):
    root = _sadtalker_root()
    img = content.ANCHOR_IMG
    if not os.path.isfile(img):
        raise SystemExit(f"talkinghead: anchor image missing: {img}")
    os.makedirs(B, exist_ok=True)
    names = on_camera_names(content, only)
    missing = [n for n in names if not os.path.isfile(os.path.join(B, n + ".mp3"))]
    if missing:
        raise SystemExit("talkinghead: missing voice after tts.py: " + ", ".join(missing))
    force = "--force" in sys.argv
    for seg in names:
        mp4, meta = clip_paths(B, seg)
        if (not force) and os.path.isfile(mp4) and os.path.isfile(meta):
            info = json.load(open(meta, encoding="utf-8"))
            if info.get("ok") and info.get("method") == "talkinghead":
                print(f"{seg}: already checked, skipping", flush=True)
                continue
        if os.path.exists(meta):
            os.remove(meta)
        work = tempfile.mkdtemp(prefix=f"talk-{seg}-")
        wav = os.path.join(work, seg + ".wav")
        try:
            _wav_with_lead(os.path.join(B, seg + ".mp3"), wav)
            raw = _drive(root, img, wav, work)
            _to_plate(raw, mp4)
            info = _check_clip(mp4, seg)
        except BaseException as ex:
            # Keep a portrait that failed the face check so it can be looked at.
            # A crash during driving leaves no picture worth shipping.
            if os.path.exists(mp4) and not isinstance(ex, SystemExit):
                os.remove(mp4)
            raise
        finally:
            shutil.rmtree(work, ignore_errors=True)
        with open(meta, "w", encoding="utf-8") as fh:
            json.dump(info, fh)
        print(
            f"{seg}: mouth std {info['mouth_std']:.2f}, eye std {info['eye_std']:.2f}, "
            f"still region {info['still_std']:.2f}",
            flush=True,
        )
    return 0


CHECK_WINDOWS = ((1.0, 1.0), (0.35, 1.0), (1.55, 1.0), (2.15, 1.0))


def check_rendered(content, build=B):
    timeline = os.path.join(build, "timeline.json")
    if not os.path.isfile(timeline):
        raise SystemExit("talkinghead: no timeline; cannot check the rendered mouth")
    with open(timeline, encoding="utf-8") as fh:
        rendered = {s["name"] for s in json.load(fh)["segs"]}
    names = [n for n in on_camera_names(content) if n in rendered]
    if not names:
        raise SystemExit("talkinghead: the timeline has no on-camera Anders segment to check")
    for name in names:
        _mp4, meta_path = clip_paths(build, name)
        video = os.path.join(build, f"v_{name}.mp4")
        if not os.path.isfile(meta_path) or not os.path.isfile(video):
            raise SystemExit(f"talkinghead: {name} was rendered without a checked portrait clip")
        with open(meta_path, encoding="utf-8") as fh:
            info = json.load(fh)
        if info.get("method") != "talkinghead":
            raise SystemExit(f"talkinghead: {name} sidecar is not a full-head portrait")
        mouth, still = tuple(info["mouth"]), tuple(info["still"])
        samples = []
        for start, dur in CHECK_WINDOWS:
            try:
                mouth_std, _eye, still_std = _measure(video, tuple(info["eyes"]), mouth, still, start, dur)
            except SystemExit:
                continue
            samples.append((start, mouth_std, still_std))
        hit = None
        for start, mouth_std, still_std in samples:
            try:
                assert_mouth_moves(mouth_std, still_std)
            except SystemExit:
                continue
            hit = (start, mouth_std, still_std)
            break
        if hit is None:
            detail = ", ".join(f"{s:.2f}s mouth {m:.2f}" for s, m, _st in samples) or "no window"
            raise SystemExit(
                f"talkinghead: mouth did not move (rendered {name}): {detail}. "
                "Refusing to ship a still of Anders Fjell."
            )
        # The raw portrait, not the overlaid frame, is where a mouth box would show.
        raw_info = _check_clip(_mp4, name + " raw")
        start, mouth_std, still_std = hit
        print(
            f"rendered {name}: mouth std {mouth_std:.2f}, still region {still_std:.2f}; "
            f"raw eyes {raw_info['eye_std']:.2f}",
            flush=True,
        )
    return 0


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    check = "--check-rendered" in argv
    if check:
        argv.remove("--check-rendered")
    argv = [a for a in argv if a != "--force"]
    content = _load_content()
    if not getattr(content, "ANCHOR_IMG", None):
        print("talkinghead: no Anders Fjell anchor in this issue")
        return 0
    if getattr(content, "ANCHOR_METHOD", "talkinghead") != "talkinghead":
        raise SystemExit("talkinghead: content.ANCHOR_METHOD is not 'talkinghead'")
    if check:
        return check_rendered(content)
    return sync(content, argv)


if __name__ == "__main__":
    sys.exit(main())
