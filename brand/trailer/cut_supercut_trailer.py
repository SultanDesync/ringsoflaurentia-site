#!/usr/bin/env python3
"""
Automated 4K60 cinematic supercut assembler for Rings of Laurentia.

Combines HUD-less 4K60 world captures, center-cropped ultrawide hero combat/carrier
captures, Laurentia Prime B-roll, the 7 rendered 4K PNG graphics in this directory,
and a normalized 104.5s music bed (default: 01_main_theme.wav).

Usage:
    python cut_supercut_trailer.py
    python cut_supercut_trailer.py --music "D:/path/to/google_flow_track.wav"
    python cut_supercut_trailer.py --out "D:/Null_Horizon_Trailer/custom_cut.mp4"
"""

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
DEFAULT_MUSIC = Path(r"c:\Users\jorda\OneDrive\Documents\Projects\Null_Horizon\godot\assets\audio\music\01_main_theme.wav")
DEFAULT_OUT = Path(r"D:\Null_Horizon_Trailer\Rings_of_Laurentia_Official_Supercut_4K60.mp4")

WIDTH = 3840
HEIGHT = 2160
FPS = 60
TOTAL_DUR = 104.5

# (id, source_path, in_sec, dur_sec, mode, fade_in, fade_out)
# mode: "4k" (already 3840x2160@60), "uw" (3440x1440@60 center-cropped 16:9),
#       "1080" (1920x1080@30 upscaled to 4k60), "slate" (static 4k PNG)
SHOTS = [
    # Act I — Scale Hook (0:00.0 – 0:14.0)
    ("01_orbital_reveal", r"D:\Null_Horizon_Trailer\01_orbital_ring_earth_reveal.mp4", 0.2, 7.5, "4k", 0.65, 0.0),
    ("02_valley_river",   r"D:\Null_Horizon_Trailer\04_valley_river_traffic.mp4",      0.5, 6.5, "4k", 0.0,  0.0),

    # Act II — Living Habitat (0:14.0 – 0:34.5)
    ("03_urban_skyline",  r"D:\Null_Horizon_Trailer\05_urban_skyline_windows.mp4",     0.4, 4.0, "4k", 0.0,  0.0),
    ("04_maglev",         r"D:\Null_Horizon_Trailer\10_maglev_exterior.mp4",           0.8, 3.5, "4k", 0.0,  0.0),
    ("05_ski_tricks",     r"D:\Null_Horizon_Orbital_Games_2222\06_freestyle_ski_tricks.mp4", 0.8, 3.5, "4k", 0.0, 0.0),
    ("06_hockey",         r"D:\Null_Horizon_Orbital_Games_2222\08_patinoire_hockey_match.mp4", 2.0, 3.0, "4k", 0.0, 0.0),
    ("07_canoe",          r"D:\Null_Horizon_Orbital_Games_2222\14b_coureur_des_bois_canoe.mp4", 0.5, 3.0, "4k", 0.0, 0.0),
    ("08_airfield",       r"D:\Null_Horizon_Trailer\15_airfield_flightline_sweep.mp4", 0.8, 3.5, "4k", 0.0,  0.0),

    # Act III — Two Flight Models, One Barrier (0:34.5 – 0:50.0)
    ("09_slate_barrier",  str(HERE / "03_card_barrier_slate.png"),                     0.0, 3.5, "slate", 0.0, 0.25),
    ("10_cockpit_valley", r"D:\Null_Horizon_Trailer\18_arrow_cockpit_valley.mp4",      0.6, 5.5, "4k", 0.25, 0.0),
    ("11_barrier_punch",  r"D:\Null_Horizon_Video\Game\arrow-combat-entry-clean-kill-aerodynamic-damage-retrun-to-vac-kill-death-2026-12-15 21-33-28.mkv", 62.0, 6.5, "uw", 0.0, 0.0),

    # Act IV — Carrier & Hero Dogfights (0:50.0 – 1:19.0)
    ("12_carrier_ops",    r"D:\AbsoluteControl-Video\Game\NH-Carrier-squadron-launch-retrieval-Flatscreen.mkv", 32.5, 6.0, "uw", 0.0, 0.0),
    ("13_deepspace_df",   r"D:\AbsoluteControl-Video\Game\NH-Deepspace-dogfight-Flatscreen.mkv", 84.0, 6.0, "uw", 0.0, 0.0),
    ("14_atmo_df",        r"D:\AbsoluteControl-Video\Game\Brief_Air_Combat_Demo.mkv",  52.5, 6.0, "uw", 0.0, 0.0),
    ("15_arrow_flyby",    r"D:\Null_Horizon_Trailer\19_arrow_exterior_flyby.mp4",      0.4, 5.0, "4k", 0.0, 0.0),
    ("16_ship_kill",      r"D:\Null_Horizon_Trailer\20_combat_ship_destruction.mp4",   0.6, 6.0, "4k", 0.0, 0.0),

    # Act V — Scale Frontier: Laurentia Prime (1:19.0 – 1:34.0)
    ("17_slate_prime",    str(HERE / "05_card_prime_slate.png"),                       0.0, 3.5, "slate", 0.0, 0.30),
    ("18_prime_width",    r"D:\Null_Horizon_Video\Scale_Video_WIP\broll_prime\P02_prime_orbital_width.mp4", 6.0, 6.0, "1080", 0.30, 0.0),
    ("19_prime_fullring", r"D:\Null_Horizon_Video\Scale_Video_WIP\broll_prime\P01_500km_exponential_pullback.mp4", 17.5, 5.5, "1080", 0.0, 0.50),

    # Act VI — End Slate (1:34.0 – 1:44.5)
    ("20_end_slate",      str(HERE / "06_end_slate_4k.png"),                           0.0, 10.5, "slate", 0.50, 1.00),
]


def run(cmd, desc=""):
    if desc:
        print(f"[trailer] {desc}")
    res = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    if res.returncode != 0:
        print(f"ERROR running: {' '.join(cmd)}", file=sys.stderr)
        print(res.stderr[-2500:], file=sys.stderr)
        sys.exit(res.returncode)
    return res


def has_nvenc() -> bool:
    res = subprocess.run([
        "ffmpeg", "-v", "error", "-f", "lavfi", "-i", "color=c=black:s=256x256:d=0.05",
        "-c:v", "h264_nvenc", "-f", "null", "-"
    ], capture_output=True, text=True)
    return res.returncode == 0


def vcodec_args(nvenc: bool, intermediate: bool = False):
    if nvenc:
        cq = "16" if intermediate else "19"
        preset = "p4" if intermediate else "p5"
        return ["-c:v", "h264_nvenc", "-preset", preset, "-rc", "vbr", "-cq", cq, "-b:v", "0", "-pix_fmt", "yuv420p"]
    crf = "15" if intermediate else "18"
    preset = "veryfast" if intermediate else "medium"
    return ["-c:v", "libx264", "-preset", preset, "-crf", crf, "-pix_fmt", "yuv420p"]


def probe_duration(path: Path) -> float:
    res = run([
        "ffprobe", "-v", "error", "-show_entries", "format=duration",
        "-of", "default=noprint_wrappers=1:nokey=1", str(path)
    ])
    return float(res.stdout.strip())


def build_music_bed(music_src: Path, out_wav: Path, custom_music: bool) -> None:
    raw_wav = out_wav.with_name("_music_raw.wav")
    if custom_music:
        dur = probe_duration(music_src)
        fade_out_st = max(0.5, TOTAL_DUR - 2.0)
        af = f"atrim=0:{TOTAL_DUR},asetpts=PTS-STARTPTS,afade=t=in:st=0:d=0.4,afade=t=out:st={fade_out_st:.2f}:d=2.0"
        if dur < TOTAL_DUR:
            # Loop cleanly if shorter than trailer
            cmd = [
                "ffmpeg", "-y", "-nostats", "-loglevel", "error",
                "-stream_loop", "-1", "-i", str(music_src),
                "-t", str(TOTAL_DUR), "-af", af,
                "-ar", "48000", "-ac", "2", "-c:a", "pcm_s24le", str(raw_wav)
            ]
        else:
            cmd = [
                "ffmpeg", "-y", "-nostats", "-loglevel", "error",
                "-i", str(music_src), "-t", str(TOTAL_DUR), "-af", af,
                "-ar", "48000", "-ac", "2", "-c:a", "pcm_s24le", str(raw_wav)
            ]
        run(cmd, f"Trimming custom music track ({music_src.name})")
    else:
        # 01_main_theme.wav structured cut:
        #   Seg A: 0.0 -> 86.0s with -10 dB dip at 45.2-47.4s (EM barrier crossing)
        #   Seg B: 161.0 -> 181.5s (triumphant finale + real ending chord & decay)
        #   Crossfade 2.0s => 86.0 + 20.5 - 2.0 = 104.5s exact!
        dip_expr = (
            "if(between(t,45.0,45.3), 1.0-(t-45.0)/0.3*0.68,"
            "if(between(t,45.3,47.2), 0.32,"
            "if(between(t,47.2,47.8), 0.32+(t-47.2)/0.6*0.68, 1.0)))"
        )
        fc = (
            f"[0:a]atrim=start=0:end=86.0,asetpts=PTS-STARTPTS,"
            f"volume='{dip_expr}':eval=frame[a];"
            f"[0:a]atrim=start=161.0:end=181.5,asetpts=PTS-STARTPTS[b];"
            f"[a][b]acrossfade=d=2.0:c1=tri:c2=tri,"
            f"afade=t=in:st=0:d=0.35,afade=t=out:st=103.3:d=1.2[out]"
        )
        run([
            "ffmpeg", "-y", "-nostats", "-loglevel", "error",
            "-i", str(music_src),
            "-filter_complex", fc, "-map", "[out]",
            "-ar", "48000", "-ac", "2", "-c:a", "pcm_s24le", str(raw_wav)
        ], "Building 104.5s structured score from 01_main_theme.wav")

    # Two-pass loudnorm to -14 LUFS integrated, -1.0 dBTP
    p1 = subprocess.run([
        "ffmpeg", "-hide_banner", "-nostats", "-i", str(raw_wav),
        "-af", "loudnorm=I=-14:TP=-1.0:LRA=9:print_format=json",
        "-f", "null", "-"
    ], capture_output=True, text=True)
    m = re.search(r"\{[\s\S]*?\}", p1.stderr)
    if not m:
        print("WARN: loudnorm pass 1 JSON not found; falling back to single-pass", file=sys.stderr)
        run([
            "ffmpeg", "-y", "-nostats", "-loglevel", "error",
            "-i", str(raw_wav), "-af", "loudnorm=I=-14:TP=-1.0:LRA=9",
            "-ar", "48000", "-ac", "2", "-c:a", "pcm_s24le", str(out_wav)
        ], "Normalizing audio (1-pass loudnorm)")
    else:
        stats = json.loads(m.group(0))
        ln = (
            f"loudnorm=I=-14:TP=-1.0:LRA=9:"
            f"measured_I={stats['input_i']}:"
            f"measured_TP={stats['input_tp']}:"
            f"measured_LRA={stats['input_lra']}:"
            f"measured_thresh={stats['input_thresh']}:"
            f"offset={stats['target_offset']}:linear=true"
        )
        run([
            "ffmpeg", "-y", "-nostats", "-loglevel", "error",
            "-i", str(raw_wav), "-af", ln,
            "-ar", "48000", "-ac", "2", "-c:a", "pcm_s24le", str(out_wav)
        ], "Normalizing audio to -14 LUFS / -1.0 dBTP (2-pass loudnorm)")
    raw_wav.unlink(missing_ok=True)


def render_segment(shot, tmp_dir: Path, nvenc: bool) -> Path:
    sid, src, in_s, dur, mode, fi, fo = shot
    out = tmp_dir / f"{sid}.mp4"
    fades = []
    if fi > 0:
        fades.append(f"fade=t=in:st=0:d={fi:.2f}")
    if fo > 0:
        fades.append(f"fade=t=out:st={max(0.0, dur - fo):.2f}:d={fo:.2f}")
    fade_str = ("," + ",".join(fades)) if fades else ""

    if mode == "slate":
        vf = f"scale={WIDTH}:{HEIGHT}:flags=lanczos,fps={FPS},setsar=1{fade_str}"
        cmd = [
            "ffmpeg", "-y", "-nostats", "-loglevel", "error",
            "-loop", "1", "-framerate", str(FPS), "-t", f"{dur:.3f}",
            "-i", src, "-vf", vf, "-an", *vcodec_args(nvenc, intermediate=True),
            str(out)
        ]
    else:
        if mode == "4k":
            base_vf = f"scale={WIDTH}:{HEIGHT}:flags=lanczos,fps={FPS},setsar=1"
        elif mode == "uw":
            # Center-crop 3440x1440 ultrawide to 16:9 (2560x1440), trimming corner HUD clutter
            base_vf = f"crop=2560:1440:440:0,scale={WIDTH}:{HEIGHT}:flags=lanczos,fps={FPS},setsar=1"
        elif mode == "1080":
            base_vf = f"scale={WIDTH}:{HEIGHT}:flags=lanczos,fps={FPS},setsar=1"
        else:
            raise ValueError(f"Unknown mode: {mode}")

        vf = f"{base_vf},setpts=PTS-STARTPTS{fade_str}"
        cmd = [
            "ffmpeg", "-y", "-nostats", "-loglevel", "error",
            "-ss", f"{in_s:.3f}", "-i", src,
            "-t", f"{dur:.3f}", "-vf", vf, "-an",
            *vcodec_args(nvenc, intermediate=True),
            str(out)
        ]

    run(cmd, f"Rendering {sid} ({dur:.1f}s, {mode})")
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--music", type=Path, default=DEFAULT_MUSIC, help="Path to backing music WAV/MP3/OGG")
    ap.add_argument("--out", type=Path, default=DEFAULT_OUT, help="Output 4K60 MP4 path")
    ap.add_argument("--keep-tmp", action="store_true", help="Keep intermediate files")
    args = ap.parse_args()

    total_check = sum(s[3] for s in SHOTS)
    assert abs(total_check - TOTAL_DUR) < 0.01, f"Shot sum {total_check} != {TOTAL_DUR}"
    for s in SHOTS:
        if not os.path.exists(s[1]):
            raise FileNotFoundError(f"Missing source clip for {s[0]}: {s[1]}")
    if not args.music.exists():
        raise FileNotFoundError(f"Missing music file: {args.music}")

    nvenc = has_nvenc()
    print(f"[trailer] Encoder: {'h264_nvenc' if nvenc else 'libx264'}")
    print(f"[trailer] Total target duration: {TOTAL_DUR:.1f}s ({len(SHOTS)} shots)")

    args.out.parent.mkdir(parents=True, exist_ok=True)
    tmp_dir = args.out.parent / "_tmp_supercut"
    if tmp_dir.exists():
        shutil.rmtree(tmp_dir)
    tmp_dir.mkdir(parents=True, exist_ok=True)

    try:
        # 1. Music bed
        music_wav = tmp_dir / "music_norm.wav"
        custom = args.music.resolve() != DEFAULT_MUSIC.resolve()
        build_music_bed(args.music, music_wav, custom_music=custom)

        # 2. Render each segment to uniform 3840x2160@60
        seg_paths = [render_segment(s, tmp_dir, nvenc) for s in SHOTS]
        concat_txt = tmp_dir / "concat.txt"
        concat_txt.write_text(
            "\n".join(f"file '{p.as_posix()}'" for p in seg_paths) + "\n",
            encoding="utf-8"
        )
        base_mp4 = tmp_dir / "base_concat.mp4"
        run([
            "ffmpeg", "-y", "-nostats", "-loglevel", "error",
            "-f", "concat", "-safe", "0", "-i", str(concat_txt),
            "-c", "copy", str(base_mp4)
        ], "Concatenating 20 normalized 4K60 segments")

        # 3. Composite transparent 4K overlays + corner bug + mux final master
        ov01 = str(HERE / "01_card_scale_overlay.png")
        ov02 = str(HERE / "02_card_world_overlay.png")
        ov04 = str(HERE / "04_card_combat_overlay.png")
        ov07 = str(HERE / "07_bug_corner_4k.png")

        # Clean visibility windows for corner bug (hidden on slates 03, 05 and end slate 06)
        bug_enable = "between(t,2.0,34.2)+between(t,38.3,78.7)+between(t,82.8,93.2)"

        fc = (
            "[1:v]format=rgba,fade=t=in:st=2.5:d=0.35:alpha=1,fade=t=out:st=9.15:d=0.35:alpha=1[c01];"
            "[2:v]format=rgba,fade=t=in:st=15.0:d=0.35:alpha=1,fade=t=out:st=21.65:d=0.35:alpha=1[c02];"
            "[3:v]format=rgba,fade=t=in:st=56.5:d=0.35:alpha=1,fade=t=out:st=63.65:d=0.35:alpha=1[c04];"
            "[4:v]format=rgba,fade=t=in:st=2.0:d=0.40:alpha=1,fade=t=out:st=92.8:d=0.40:alpha=1[bug];"
            "[0:v][c01]overlay=0:0:enable='between(t,2.4,9.6)'[v1];"
            "[v1][c02]overlay=0:0:enable='between(t,14.9,22.1)'[v2];"
            "[v2][c04]overlay=0:0:enable='between(t,56.4,64.1)'[v3];"
            f"[v3][bug]overlay=0:0:enable='{bug_enable}'[vout]"
        )

        # Final YouTube-ready 4K60 master
        final_v = (
            ["-c:v", "h264_nvenc", "-preset", "p5", "-rc", "vbr", "-cq", "19",
             "-b:v", "45M", "-maxrate", "65M", "-bufsize", "90M", "-pix_fmt", "yuv420p"]
            if nvenc else
            ["-c:v", "libx264", "-preset", "fast", "-crf", "18", "-pix_fmt", "yuv420p"]
        )

        run([
            "ffmpeg", "-y", "-nostats", "-loglevel", "error",
            "-i", str(base_mp4),
            "-loop", "1", "-framerate", str(FPS), "-t", f"{TOTAL_DUR:.3f}", "-i", ov01,
            "-loop", "1", "-framerate", str(FPS), "-t", f"{TOTAL_DUR:.3f}", "-i", ov02,
            "-loop", "1", "-framerate", str(FPS), "-t", f"{TOTAL_DUR:.3f}", "-i", ov04,
            "-loop", "1", "-framerate", str(FPS), "-t", f"{TOTAL_DUR:.3f}", "-i", ov07,
            "-i", str(music_wav),
            "-filter_complex", fc,
            "-map", "[vout]", "-map", "5:a",
            *final_v,
            "-c:a", "aac", "-b:a", "320k", "-ar", "48000", "-ac", "2",
            "-movflags", "+faststart",
            "-shortest",
            str(args.out)
        ], f"Compositing 4K overlays and encoding final master -> {args.out}")

    finally:
        if not args.keep_tmp and tmp_dir.exists():
            shutil.rmtree(tmp_dir, ignore_errors=True)

    size_mb = args.out.stat().st_size / (1024 * 1024)
    print(f"[trailer] DONE! {args.out} ({size_mb:.1f} MB, ~{probe_duration(args.out):.2f}s)")


if __name__ == "__main__":
    main()
