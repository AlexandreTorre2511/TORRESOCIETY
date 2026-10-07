# Hero video

`hero-monaco.mp4` — 1920×1080, 9 s, H.264. Plays as the home hero background.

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

**It currently weighs 4.8 MB**, which is heavy. `avconvert` (the only video tool
on this machine) cannot target a bitrate — its resize presets *inflate* the file
and its quality presets drop to 568×320. Two ways down:

1. **Trim, without re-encoding** — lossless, roughly proportional:

   ```bash
   avconvert --preset PresetPassthrough --source in.mp4 --output out.mp4 --duration 6
   ```

   9 s → 6 s takes it to about 3.3 MB.

2. **Compress properly** with [HandBrake](https://handbrake.fr) (free): preset
   *Web → Vimeo YouTube HQ 1080p60*, set *Constant Quality* to RF 28 and remove
   the audio track. Expect 1.2–1.8 MB with no visible loss behind the scrim.

The audio track is dead weight here — the video is always muted.

## Good source material

8 to 12 seconds, slow movement, and a last frame close to the first so the loop
does not jump.
