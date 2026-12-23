# Aviation Shorts kit

Makes vertical, narrated, captioned animated Shorts (1080x1920, 30 fps) that answer popular aviation questions.

## Make one
1. `sh setup.sh` (installs packages, downloads the open Kokoro voice)
2. Create `episodes/<slug>/` with:
   - `script.json`: title, description, tags, publish_at, sources, `lines` (one narration sentence per scene, 6 to 8 lines, 25 to 40 seconds)
   - `scenes.py`: `from kit import *`, then `scene(c,t,i)` which draws scene `i` at time `t` with cairo, and `GROUP` (a view change happens where the number changes)
   - `sound.py`: `CHORDS` (4 chords as MIDI notes) and `fx(k)` for sound effects
3. `python3 make.py episodes/<slug> voice` writes timing.json. In scenes, `A[i]` is when line i starts and `S[i]` when its scene starts.
4. `python3 make.py episodes/<slug> stills 0.5 4 9 ...` and look at every scene
5. `python3 make.py episodes/<slug> render` writes `videos/<slug>.mp4`

`episodes/lightning` and `episodes/engines-fail` are the reference examples.

## Layout
- Captions sit at y=1400. Keep other art above y=1290. Keep headlines and labels between y=230 and y=560 or beside what they point at. Leave the bottom 400 px empty: YouTube covers it.
- Useful pieces in `lib/kit.py`: `field` (sky), `plane` (generic airliner, optional cabin cutaway), `bolt`, `spark`, `head` (two-line question), `big` (large number), `pill` (label), `arr` (arrow), `rain`, `on`/`ez` (timing). `lib/draw.py` has the cabin window and window cross-section.

## Files
- `topics.md`: ideas not used yet. `log.csv`: every Short scheduled.
- `videos/`: hosted so the uploader can fetch them by public link.

## Upload limits
- On December 22, 2026 the Windsor account was on a trial that allows 1 YouTube upload a day (resets at midnight Pacific). Paid plans allow more. Check the plan at the start of a run (`get_current_user`).
- Upload "pending upload" rows first. If their publish time has passed, move them to the next open slot.
- Only make as many new Shorts as can still be uploaded that day, so unposted videos don't pile up. On a 1-a-day plan with one row pending, upload that row and make no new Short. When only one Short a day is possible, use the 7 PM slot. Tell the owner that the plan is the reason.
