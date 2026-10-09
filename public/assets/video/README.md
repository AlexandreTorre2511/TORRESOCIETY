# Hero video

`hero-monaco.mp4` — 1920×1080, 9 s, H.264, 2.0 MB. Home hero background.

## How it loads

The markup contains no `<video>` tag. `site.js` creates one after `window.load`
and only when **all** of these hold:

- the visitor has not asked for reduced motion
- the browser does not report `Save-Data`
- `connection.effectiveType` is not 2G

Phones play it too. Safari reports no `effectiveType`, so there it always
loads — which is why the file has to stay small enough to be fair on cellular.

If autoplay is refused — power saving, browser policy — the element removes
itself and the poster stays. Nothing about the page depends on the video.

That is why `hero-monaco-dusk.jpg` must always look finished on its own: for a
large share of visitors it is the only thing they will see.

## Replacing it

Keep the filename. `build.py` appends a content hash to the URL, so a new file
reaches returning visitors even though `/assets/` is served `immutable` for a
year — without that hash they would keep the old video until 2027.

The master is `Vidéo Monaco.mp4`: 1920×1080, 8.97 s, **4479 kbps**. That is the
ceiling. No encode can put back detail the master never had, and there is no
4K original — the long drone file is 1080p despite its name.

The shipped file was cut from that master with [HandBrake](https://handbrake.fr):
preset *Fast 1080p30*, *Constant Quality*, encoder preset *Slow*, profile
*High*, audio track set to none, *Web Optimized* ticked, cropping off.

**RF is the only dial that matters.** The first pass used RF 30, which is a
preview setting: it landed at 1874 kbps, 58 % below the master, and the loss
shows in the sky and under the navy scrims, where smooth gradients band.

| RF | Roughly | Use |
|----|---------|-----|
| 30 | 1.9 Mbps · 2.0 MB | too soft for a hero |
| 22 | ~3 Mbps · ~3.3 MB | good compromise |
| 20 | ~4.3 Mbps · ~4.8 MB | at the master's ceiling |

Lower RF means higher quality and a bigger file. Below RF 20 the file keeps
growing while the picture stops improving, because the master runs out.

The weight is affordable: the video is fetched after `window.load`, the poster
JPG is the Largest Contentful Paint, and the three gates above skip it
entirely. It costs nothing in Core Web Vitals. It does cost cellular data, so
do not go past about 5 MB.

## Why not do it on this machine

`avconvert` is the only video tool here and it cannot target a bitrate.
Measured on this master:

| Preset | Result |
|--------|--------|
| `Preset1920x1080` | 4479 kbps, 4.8 MB — but keeps the audio track |
| `PresetHEVC1920x1080` | 8927 kbps, 9.6 MB — twice the master, for nothing |
| `PresetHighestQuality` | same as `Preset1920x1080` |
| `PresetHEVCHighestQuality` | same as the HEVC preset |

There is no flag to drop an audio track. `avconvert` is useful only for a
lossless trim:

```bash
avconvert --preset PresetPassthrough --source in.mp4 --output out.mp4 --duration 6
```

Never ship a video with an audio track here — it is always played muted.

## Good source material

8 to 12 seconds, slow movement, and a last frame close to the first so the loop
does not jump.
