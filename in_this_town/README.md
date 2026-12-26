# In This Town (20 vertical shorts)

| File | What it is |
| --- | --- |
| `SCRIPTS.md` | All 20 scripts with timed shot lists, camera angles and narration |
| `stories.py` | The same scripts as data. Edit the text here |
| `voice.py` | Records the narrator (Kokoro, Apache 2.0) and times every word and camera cut |
| `voice/` | Narration, caption files (`.srt`) and timing data for each story |
| `make_scripts.py` | Rebuilds `SCRIPTS.md` and the captions after `voice.py` |
| `town.py` | The 3D town for Blender: day, sunset, night and storm. No characters |
| `town_still.py` | Test pictures of the town |
| `rig.py` | The figures: body, face and every move. Plain grey stand-ins for now; the final looks go in `Figure.build()` |
| `props.py`, `stage.py` | Props, indoor sets, camera moves |
| `shots_*.py` | The animation of every shot in all 20 stories |
| `sound.py` | Music bed and sound effects, mixed with the narration |
| `make.py` | `make.py preview 1 2 3` or `make.py final 1 2 3` makes finished videos with captions and sound |
| `check.py` | Contact sheet of chosen shots |
| `previews/`, `final/` | Where `make.py` puts the videos (not stored in git, they are large and can be rebuilt) |

Needs: `pip install bpy scipy`, ffmpeg, the Inter font, and (for final renders without a graphics card) `mesa-vulkan-drivers`.

Characters: waiting for reference pictures. The old cast in `scripts/shots/cast.py` is not used here.
