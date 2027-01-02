# Random Spawn: creepy history videos for TikTok

Each video drops "you" into a random real place and date where something creepy happened. Vertical 1080x1920, 62 to 85 seconds, narrated, drawn entirely in code. This branch (`tiktok`) holds the kit. Finished videos wait on the `tiktok-media` branch. `main` belongs to a different project (aviation Shorts): never touch it from here.

## Make one
1. `sh setup.sh`
2. `episodes/<slug>/script.json`: title, place, country, date, caption, sources, voice, speed, `lines` (16 to 19 short spoken lines, one scene each)
3. `python3 make.py episodes/<slug> voice` records it and prints when each line starts and ends. The last line must end between 61 and 84 s.
4. `episodes/<slug>/scenes.py`: `from creepy import *`, then `scene(c,t,i)` draws scene `i` at time `t`. `A[i]`/`E[i]` = line i starts/ends, `S[i]` = its scene starts. `NOCAP` = lines without captions.
5. `episodes/<slug>/sound.py`: `DRONE` and `fx(k)`
6. `python3 make.py episodes/<slug> stills 1.2 4.9 ...` two stills per line. Tile them with ffmpeg and LOOK at every one. `sh sheet.sh <slug>` does both (sheetN.png); `sh sheet.sh <slug> final` tiles the finished video.
7. `python3 make.py episodes/<slug> render` -> `videos/<slug>.mp4` (about 3 minutes)

Study `episodes/dancing-plague` and `episodes/flannan-isles` first: they set the quality bar.

## True stories only (the owner's firm rule)
- Every event in every line must be documented. Nothing invented: no added scary moments, people, dialogue, sounds, feelings or details, in words or pictures.
- "You" is only a point of view: a bystander where real witnesses stood, or a real named person doing what the record says they did (Joseph Moore in flannan-isles).
- `script.json` has `facts`: each spoken line with the source that backs it. Popular retellings are full of inventions: find them and leave them out, or debunk them on screen as flannan-isles does with the overturned chair.
- No legends, folklore, hoaxes or ghost stories.

## Story shape
- Line 0 is always "Where, and when, do you wake up tonight?" over the spinning globe and the year reel. Line 1 is the place and date with the country lit in red (names as in lib/countries.json). Vary colors, pointer, spin and typography.
- Then second person, present tense, short plain sentences. An ordinary detail, something slightly wrong, then worse. Concrete things to see and hear. Build to the strangest DOCUMENTED detail.
- Near the end say plainly that it's true, then what is still unknown, with honest hedges ("reportedly", "around"), and a last line that lands.
- Something must move in every shot, with a new shot at least every 2.5 seconds or so. Change place, palette, voice, drone and sound palette from the last several episodes.

## Screen layout
- Captions sit at y=1270: keep faces' mouths above y=1190. Titles between y=230 and 560. Keep key art out of the bottom 380 px and, between y=900 and 1500, out of the right 130 px (TikTok buttons).
- Call `c.identity_matrix()` before drawing titles if `cam()` was used, or they drift off screen.
- No rapid flashing: never more than 3 flashes a second.

## Kit (lib/creepy.py)
people: `head`, `bust`, `figure` (poses, `back=True`), `dance`, `crowd`, `limb` | places: `street`, `house`, `room`, `sky`, `sea`, `rain`, `fog`, `moon`, `stars`, `lighthouse`, `globe`, `bony`, `ripples`, `pine`, `pines`, `felled`, `nave`, `candle`, `robed`, `palm`, `steamer`, `clockface`, `tent`, `campfire`, `thorns`, `acacia`, `eyes`, `lionface`, `lionside` | tools: `ink`, `poly`, `blob`, `line`, `oval`, `rect`, `text`, `glow`, `cam`, `talk`, `ez`, `on`, `mix`. Add good new pieces here so later episodes can use them, without changing how existing ones look.
voices: am_onyx, bm_george, am_michael, bm_lewis, af_nicole (whisper), bf_emma. sounds: `put drum tap bell boom riser whoosh pluck bp`.

## Queue
`queue.csv`: slug,place,date,title,slot,status,tiktok_id. Status: ready, posting, posted, unclear, dropped. Slots are 1 PM, 5 PM and 8 PM New York time. `slots.py` shows open slots and what is due. `host.sh add` uploads a video, `host.sh prune` removes posted ones. `topics.md` = unused ideas.
