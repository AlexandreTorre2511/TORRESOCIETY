# Hero video

`hero-monaco.mp4` — 1920×1080, 9 s, H.264, 2.0 MB. Home hero background.

## How it loads

The markup contains no `<video>` tag. `site.js` creates one after `window.load`
and only when **all** of these hold:

- viewport is at least 48rem wide (mobile keeps the still image)
- the visitor has not asked for reduced motion
- the browser does not report `Save-Data`

If autoplay is refused — power saving, browser policy — the element removes
itself and the poster stays. Nothing about the page depends on the video.

That is why `hero-monaco-dusk.jpg` must always look finished on its own: for a
large share of visitors it is the only thing they will see.

## Replacing it

Keep the filename, or update `data-hero-video` in `build.py`.

**It weighs 2.0 MB** at 1920x1080, 1874 kbps, no audio track, with the `moov`
atom at the front so playback can start before the file has finished arriving.

That came out of [HandBrake](https://handbrake.fr): preset *Fast 1080p30*,
*Constant Quality* RF 30, encoder preset *Slow*, profile *High*, audio track set
to none, *Web Optimized* ticked, cropping off. Reuse those settings for any
replacement.

Do not try to compress with `avconvert` — the only video tool on this machine
cannot target a bitrate. Its resize presets *inflate* the file (720p came out at
8.4 MB) and its quality presets collapse to 568x320. It is useful only for a
lossless trim:

```bash
avconvert --preset PresetPassthrough --source in.mp4 --output out.mp4 --duration 6
```

Never ship a video with an audio track here — it is always played muted.

## Good source material

8 to 12 seconds, slow movement, and a last frame close to the first so the loop
does not jump.
