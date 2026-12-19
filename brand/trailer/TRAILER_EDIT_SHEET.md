# Rings of Laurentia — Cinematic Supercut Trailer Edit Sheet

A zero-voiceover, music-driven **`1:42` flagship supercut** designed for the **Rings of Laurentia** YouTube channel trailer, [ringsoflaurentia.com](https://ringsoflaurentia.com) hero embed, itch.io, Discord, and Reddit.

---

## 1. Reuse vs. Fresh Headless Capture Split

**Reuse your existing dogfighting hero shots** for the combat beat (tight 1.5–3 s cuts on drum hits keep rough combat captures punchy and sharp) and only capture **6 clean HUD-less beauty shots** for the slow opening, valley, EM barrier audio-drop, and Laurentia Prime reveal.

| Source | Role | Footage |
|---|---|---|
| **Reuse (existing edits)** | **Primary air/space combat + carrier ops** | • Keewatin Strike Carrier launch & recovery (`7s9n0iQc-7g`, `2:48–3:28`)<br>• 6DoF deep-space dogfight (`7s9n0iQc-7g`, `3:28–3:47`)<br>• In-ring aerodynamic dogfight (`7s9n0iQc-7g`, `3:47–4:05`)<br>• HOSAS barrier turn-fight (`kYqaF6R-1ik`, `2:16–2:47`)<br>• 601 Squadron valley & orbital passes (`L3_BvTDQ55A`, `1:48–2:14`) |
| **Fresh HUD-less / headless** | **6 clean beauty shots** *(~15 min capture)* | 1. **Laurentia-10 exterior reveal** — slow dolly rising past the planet limb, ring spinning gently<br>2. **Curving valley glide** — low sunlit sweep above river, farms & curved horizon<br>3. **Civic life / Glacier Creek pass** — maglev/tram or chairlift + ski slope wide pass<br>4. **EM barrier punch-out (exterior or cockpit, MFDs only)** — clean straight ascent through the atmospheric curtain into black vacuum<br>5. **Shrike / orbital dry-dock silhouette** — wide moody establishing shot for tension lift<br>6. **Laurentia Prime horizon awe shot** — vast 1,000 km curving floor & Mach 6.5 cloud deck / curtain |

---

## 2. 4K (`3840 × 2160`) Graphics Pack

| # | File | Type | Size | Timeline Placement |
|---|---|---|---|---|
| `01` | [`01_card_scale_overlay.png`](./01_card_scale_overlay.png) | Transparent RGBA lower-third | `288 KB` | `0:04.5 – 0:11.5` (Act I — Scale Hook) |
| `02` | [`02_card_world_overlay.png`](./02_card_world_overlay.png) | Transparent RGBA lower-third | `290 KB` | `0:16.0 – 0:23.0` (Act II — Living World) |
| `03` | [`03_card_barrier_slate.png`](./03_card_barrier_slate.png) | Opaque `#070a10` intertitle | `1.23 MB` | `0:32.0 – 0:36.5` (Act III — Dual Flight Model) |
| `04` | [`04_card_combat_overlay.png`](./04_card_combat_overlay.png) | Transparent RGBA lower-third | `324 KB` | `1:00.0 – 1:07.5` (Act IV — Combat & Hardware) |
| `05` | [`05_card_prime_slate.png`](./05_card_prime_slate.png) | Opaque `#070a10` intertitle | `1.20 MB` | `1:15.5 – 1:20.0` (Act V — Scale Frontier) |
| `06` | [`06_end_slate_4k.png`](./06_end_slate_4k.png) | Opaque 4K end card *(bottom safe for YT end screens)* | `2.01 MB` | `1:31.0 – 1:42.0` (Act VI — Brand Lockup) |
| `07` | [`07_bug_corner_4k.png`](./07_bug_corner_4k.png) | Transparent RGBA top-right pill | `57 KB` | `0:02.0 – 1:30.0` (fade out before End Slate) |

---

## 3. Music & Audio Design (`108 BPM` — "Space Opera Armored Metal")

Matches `docs/AUDIO_PIPELINE.md` (`01_main_theme`). At **`108 BPM`**, **1 bar (4 beats) ≈ `2.22 s`**.

- **Primary option:** Use `01_main_theme.ogg` (or raw WAV master) if already generated.
- **Tailored 105-second Trailer-Arc Lyria 3.5 Prompt** *(filter-safe, Google Flow Music / Gemini App)*:
  > `Instrumental 1980s epic heavy metal space opera movie trailer cue, 108 BPM, 1 minute 45 seconds structured arc: ominous tolling iron cathedral bell and lonely sub-bass drone intro (0-14s), rising analog synth pads and distant brass fanfare (14-32s), sudden dead-silent dramatic pause with deep sub hit at 36s, exploding into heavy stomping mid-tempo armored metal march with gated arena snare and gritty fuzz bass (37-58s), soaring harmonized twin-guitar lead climax with huge orchestral brass swells (58-88s), triumphant crashing final power chord with ringing bell fadeout (88-105s), strictly instrumental, no vocals`

### Signature SFX Beat — The EM Barrier Audio Drop (`0:36.5 – 0:41.0`)
Layer **loud in-ring jet roar + atmospheric wind rush** during the climb, then **hard-cut ALL wind/engine roar to dead silence + low sub-thump** the exact frame the Arrow clears the EM barrier into vacuum. Bring in only subtle **RCS hiss & hull vibration**, then **slam the main metal riff back in** on the downbeat.

---

## 4. Shot-by-Shot Edit Sheet (`0:00` → `1:42`)

*(Overlay cards use **0.35 s dissolve-in** and **0.35 s dissolve-out** unless noted.)*

| Time | Bars @ 108 | Visual Shot | Source | Audio / SFX Beat | Graphic Overlay |
|---|---|---|---|---|---|
| `0:00.0–0:04.5` | 2 | **Black → slow orbital reveal** of Laurentia-10 spinning above the planet limb | **Fresh #1** (fallback: `L3_BvTDQ55A` `0:04`) | Tolling iron cathedral bell + deep sub drone | `07` fades in @ `0:02.0` |
| `0:04.5–0:13.3` | 4 | **Slow majestic dolly** closing on the spinning rim & shade-louvre sunbeams | **Fresh #1** cont. | Bell + pulsing low bass riff enters | `01` (`0:04.5–0:11.5`) |
| `0:13.3–0:17.8` | 2 | **Curving valley glide** — sunlit river, farms, horizon bending upward | **Fresh #2** (fallback: `ywd02R_Hypo` `0:23`) | Warm analog synth pad + distant brass | `02` fades in @ `0:16.0` |
| `0:17.8–0:22.2` | 2 | **Rapid civic montage (1.5 s cuts):** ring metro / maglev, shuttle, urban core | **Fresh #3** + `L3_BvTDQ55A` (`0:48–1:14`) | Snare build begins (low tom pulse) | `02` holds → out @ `0:23.0` |
| `0:22.2–0:26.7` | 2 | **Mont Glacier Creek** chairlift & alpine ski slope carving across the rim | `uRjcC_xhOEc` / `7s9n0iQc-7g` (`0:50–1:15`) | Rising clean guitar arpeggio | `07` stays on |
| `0:26.7–0:32.0` | 2.4 | **Arrowmont Airfield & dry docks** — Arrow Mk.IV flightline → launch climb | `L3_BvTDQ55A` (`1:24–1:48`) + **Fresh #5** | Brass swell & turbine spool-up | — |
| `0:32.0–0:36.5` | 2 | **Hard cut to Intertitle Slate** | Graphic | **Music cuts / holds single ominous bell** | **`03`** (hard cut in, 0.25 s fade out) |
| `0:36.5–0:43.0` | 3 | **Signature Barrier Punch:** Arrow climbs straight out of atmosphere into black vacuum | **Fresh #4** (fallback: `7s9n0iQc-7g` `1:48–2:15` or `kYqaF6R-1ik` `1:33–2:16`) | **Loud wind rush → DEAD SILENCE @ crossing → RCS hiss + sub thump** | — |
| `0:43.0–0:51.8` | 4 | **Dual-stick HOSAS & zero-G flip** — nose pivots 180° in vacuum while drifting along same vector | **Reuse:** `kYqaF6R-1ik` (`2:02–2:47`) | **Main armored metal riff SLAMS IN** | — |
| `0:51.8–0:58.5` | 3 | **Keewatin Strike Carrier** zero-G hangar bay & rail launch burst | **Reuse:** `7s9n0iQc-7g` (`2:48–3:28`) | Driving snare march + heavy railgun thump | — |
| `0:58.5–1:09.5` | 5 | **Hero Dogfight Supercut (1.5–2.2 s rapid cuts on drum hits):** deep-space 6DoF pass → tracer burst → barrier dive → in-ring aero turn-fight | **Reuse:** `7s9n0iQc-7g` (`3:28–4:05`) + `L3_BvTDQ55A` (`1:48–2:14`) | Twin-guitar harmonized lead + sabot autocannon bursts | `04` (`1:00.0–1:07.5`) |
| `1:09.5–1:15.5` | 2.7 | **Escalating horizon pull-back** from Laurentia-10 straight into deep black | **Fresh #1** (reversed/sped) or `L3_BvTDQ55A` (`2:00–2:07`) | Music strips to high suspense brass chord + ticking snare | — |
| `1:15.5–1:20.0` | 2 | **Hard cut to Prime Slate** | Graphic | **Deep horn braaam / single bell strike** | **`05`** (hard cut in, 0.35 s dissolve out) |
| `1:20.0–1:29.0` | 4 | **Laurentia Prime awe reveal** — massive 1,000 km curving floor & Mach 6.5 curtain pass | **Fresh #6** (fallback: `6CgtDxdVZfQ` `3:43–4:53`) | Final triumphant chorus climax + full brass | — |
| `1:29.0–1:31.0` | 0.9 | **Quick flash-fade to black** (1 s ring silhouette hold) | **Fresh #1** tail | Crashing final power chord | `07` fades out @ `1:30.0` |
| `1:31.0–1:42.0` | 5 | **Cinematic End Slate** (hold 11 s so YouTube End Screen tiles pop cleanly) | Graphic | Ringing iron bell & reverb tail fade | **`06`** (0.5 s fade in, hold → 1.0 s fade out @ `1:42`) |

---

## 5. Headless / HUD-less Capture Checklist

- **Resolution & FPS:** `3840 × 2160` at `60 fps` (avoid mixing 30 fps and 60 fps clips on the same timeline).
- **Clean frames:** Disable FPS counters, console hints, and debug gizmos (`F10: Gizmos OFF`, hide floating waypoint badges). Cockpit shots may keep **diegetic MFDs only**.
- **Smooth camera motion:** Linear slow dollies; keep **+1.5 s pre/post handles** on every clip.
- **Color matching:** Keep the same time-of-day shade-louvre angle across Act I–II beauty shots.

---

## 6. DaVinci Resolve / Premiere Export Settings

| Setting | Value |
|---|---|
| **Timeline / Output** | `3840 × 2160` (16:9), `60 fps` progressive |
| **Codec / Container** | `H.264` or `HEVC` `.mp4`, VBR 2-pass (`45–60 Mbps` target for YouTube 4K60) |
| **Audio Mix** | Stereo `48 kHz / 24-bit`, **AAC 320 kbps**, normalized to **`-14 LUFS` integrated**, true peak **`<= -1.0 dBFS`** |
| **Note** | `wrangler.jsonc` serves only `./public`, so files in `brand/trailer/` stay in git without affecting deployed web assets. |
