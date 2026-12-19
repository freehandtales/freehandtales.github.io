# Chithram Studio

Motion graphics for **Chithram** and its founder series, **Katha before Craft**.
Everything is drawn in HTML and SVG from the Chithram logo, then exported to video and GIF.

![Chithram logo in a breeze](exports/gifs/phone/chithram-logo.gif)

## Ready to use

| File | What it is |
|---|---|
| [`exports/video/katha-before-craft-reel.mp4`](exports/video/katha-before-craft-reel.mp4) | Full reel, 10 s: opening + envelope intro |
| [`exports/video/chithram-opening.mp4`](exports/video/chithram-opening.mp4) | Opening only, 5 s: "Watch us stitch Chithram from scratch" with a video window |
| [`exports/video/katha-before-craft-intro.mp4`](exports/video/katha-before-craft-intro.mp4) | Envelope title intro only, 5 s |
| [`exports/gifs/phone/`](exports/gifs/phone) | Looping logo and hanger for phones: 540 px, 85–790 KB |
| [`exports/gifs/`](exports/gifs) | Same GIFs at full 1080 px quality, for editing and big screens |

Videos are 1080 × 1920 at 30 fps. Full GIFs are 1080 × 1080, too heavy for many phones, so use the `phone/` copies to share. The videos have no sound, and the opening
shows a placeholder until a clip is added.

## Make your own version

You need Google Chrome (or Chromium) and ffmpeg. Tested on Linux; if Chrome is not found, set `CHROME=/path/to/chrome`.

**Add a clip and a voice-over to the reel**

1. Save the clip as `media/clip.mp4`.
2. Save the voice-over as `media/voiceover.mp3` (optional; otherwise the clip's own sound is used).
3. Run `scripts/make-reel.sh`.

The opening lasts 5 seconds, or longer if the voice-over needs it. Files in `media/` are not committed.

```bash
CROP_Y=0.3 CLIP_START=2 scripts/make-reel.sh                        # reframe or trim the clip
TOP="This is" BOTTOM="from the first stitch" scripts/make-reel.sh   # change the words
```

**Label an episode**

```bash
scripts/render.sh "Episode 2" exports/video/episode-2.mp4
```

**Export the GIFs**

```bash
scripts/make-gifs.sh                # blush artwork
INK=C70301 scripts/make-gifs.sh     # red artwork, for light backgrounds
PHONE=720 scripts/make-gifs.sh      # larger phone copies (default 540)
```

The breeze is set by `BREEZE` in `src/gifs.html` (now 0.6; 0 is still, 1.5 is windy).
The `MOVE` list below it controls each petal and leaf.

To preview a scene, open `src/envelope.html`, `src/opening.html` or `src/gifs.html` in a browser.

## Folders

| Folder | Contents |
|---|---|
| `src/` | The scenes. `src/lib/` holds the shared colours, lettering, flowers and traced logo |
| `scripts/` | Export commands |
| `tools/` | One-off Python tools that trace the logo and cut it into moving parts |
| `brand/` | Logo source picture and traced SVGs |
| `media/` | Put your clip and voice-over here |
| `exports/` | Finished videos and GIFs |

## Colours

| Red | Deep red | Wine | Blush | Paper | Card |
|---|---|---|---|---|---|
| `#C70301` | `#A90201` | `#6E0706` | `#F2CFC5` | `#F8E2D9` | `#FDF1EA` |

The logo was traced from a 340 px picture. If the original artwork turns up, replace
`brand/logo-source.png`, update the crop boxes in `tools/trace_logo.py`, and run both tools for sharper edges.
