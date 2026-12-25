# Project brief: "They Kicked Him Out, Then They Needed Him"

You are building Episode 1 of a Roblox-style animated story series for YouTube.
Read this whole file before you write any code.

## 1. What we are making

- A 3D animated story movie in the style of popular Roblox story channels
- Episode 1: about 4 minutes, 42 shots, 1920x1080, 30 fps
- 20 episodes total, later joined into one video of 1 hour or more
- Audience: kids and teens on YouTube
- Feeling: drama, betrayal, comeback, a cliffhanger at the end

A first try at this was rejected as low quality. It used simple 3D shapes drawn
with code in a web browser. Do not repeat that.

## 2. Quality rules

1. Use **Blender** for animation and rendering. Do not use three.js, 2D canvas or slideshows.
2. Use real 3D assets: avatars and maps exported from Roblox Studio, or properly licensed models. Do not build characters out of basic cubes and spheres.
3. If the `assets/` folder is missing something you need, stop and ask me for it. Do not swap in placeholder shapes without telling me.
4. Characters need full arm and leg bones, clear facial expressions, and mouths that match the voice audio.
5. Nobody stands frozen. Everyone breathes, blinks, shifts weight and reacts while others talk.
6. Movement needs wind-up, follow-through and settle. No robotic sliding.
7. Change the camera about every 4-5 seconds. Mix wide shots, close-ups and over-the-shoulder shots.
8. Use movie lighting: a main light, a softer fill light, a rim light, soft shadows and background blur in close-ups.
9. Nothing may clip through anything else: hands, hair, clothes, doors, walls.
10. Use original characters and story. The reference video is for style only. Do not copy its characters, logos, script or maps.

## 3. Work in this order

Stop after each step and show me the result. Do not go on until I say yes.

1. Check my computer: Blender version, graphics card, ffmpeg, free disk space. Tell me what is missing.
2. List every asset you need and which ones you already found in `assets/`.
3. Show still pictures of all 5 characters, front and side.
4. Show one still picture of each map with final lighting.
5. Make the voice lines (section 6) and let me listen.
6. Make a **10-second test**: shots 9 and 10, fully finished, with voices. This is the quality check for the whole project.
7. Make a rough preview of all 42 shots with voices and timing.
8. Render the final shots one at a time, so one fix never means redoing everything.
9. Add music, sound effects and subtitles, then export the finished episode.

## 4. Folder setup

```
project/
  ROBLOX_MOVIE_BRIEF.md
  .env                  <- ELEVENLABS_API_KEY goes here, never in chat or code
  reference/            <- the example video, style only
  assets/characters/
  assets/maps/
  assets/props/
  audio/voices/
  audio/music/
  audio/sfx/
  shots/                <- one rendered file per shot
  final/
```

## 5. Characters

There are **5 speaking characters**: 4 male and 1 female.

| Character | Age | Look | Personality |
| --- | --- | --- | --- |
| **Milo** (hero) | 16 | Messy brown hair, teal hoodie, brown apron, red shoes | Kind, talented, ignored by his dad |
| **Jace** (villain) | 19 | Slick blond hair, white chef jacket with gold buttons, gold chain | Charming in public, cruel in private |
| **Dad / Victor** | 48 | Big build, dark hair, mustache, dark red suit, black tie | Proud, loud, blind to the truth |
| **The Critic** | 45 | Grey hair in a bun, round black glasses, grey suit, purple bow | Snobby and hard to impress |
| **Old Ray** | 68 | White beard, yellow raincoat, flat cap | Grumpy outside, warm inside |

Background people: 10-15 different restaurant guests. They cheer, gasp and laugh, but have no lines.

## 6. Voices (ElevenLabs)

| Character | Gender | Voice type | Lines in Ep 1 | Voice ID |
| --- | --- | --- | --- | --- |
| Milo | Boy | Teen, medium-high, soft, emotional | 14 | PASTE_ID_HERE |
| Jace | Boy | Young man, medium, smooth, cocky | 7 | PASTE_ID_HERE |
| Dad | Man | Very deep, loud, powerful | 7 | PASTE_ID_HERE |
| Old Ray | Man | Old, low, raspy, slow | 2 | PASTE_ID_HERE |
| Critic | Woman | Adult, sharp, posh, dramatic | 1 | PASTE_ID_HERE |

If I only give you 4 voices, use the Dad voice for Old Ray, slower and quieter.

Voice rules:

- Read the key from `.env`. Never print it, and never save it in a script.
- Make 3 takes of every line and let me pick.
- Save files as `shot09_milo_take1.mp3`.
- Milo should sound hurt, not whiny. Dad should sound scary when he is quiet too.
- Jace has two voices: warm in front of people, cold when he is alone with Milo.
- The words in *(brackets)* in the script are acting directions. Never speak them out loud.
- Build the mouth movement and shot length from the final audio, not the other way around.

## 7. Maps

1. **The Golden Pan restaurant**: kitchen, dining room with a red carpet and brick walls, and the front door
2. **Milo's bedroom**: small, plain, above the restaurant
3. **Jace's bedroom**: big, trophies everywhere, a window over the front door
4. **Junkyard street**: rain, street lights, scrap metal, a rusty old food truck

## 8. Props

Fancy plate of food, fork, golden trophy, worn red notebook, stack of dirty dishes,
fire extinguisher, travel bag, flashlight, rusty food truck.

## 9. Episode 1 script: "The Fire"

### Scene 1: The kitchen, night

| Shot | What we see | Who | Line |
| --- | --- | --- | --- |
| 1 | Wide. Milo alone at the counter, pans steaming. He adds one careful drop of sauce. | Milo | *(proud, quiet)* One more drop of sauce... perfect. |
| 2 | Jace walks in through the swinging doors, spotless white jacket. | Jace | *(rushed)* Is it done? The food critic is here! |
| 3 | Over Jace's shoulder, on Milo. | Milo | *(hopeful)* Tell them I made it this time. You promised. |
| 4 | Close on Jace. Big fake smile. As he turns away, it becomes a smirk. | Jace | *(too sweet)* Of course, little bro. I promise. |

### Scene 2: The dining room

| Shot | What we see | Who | Line |
| --- | --- | --- | --- |
| 5 | Wide. Full tables. Jace holds the plate up high. | Jace | *(showman)* Ladies and gentlemen... MY new creation! |
| 6 | The critic takes a bite. She freezes. Her eyes go wide. | Critic | *(amazed)* This is the best food in the whole city! |
| 7 | The crowd jumps up and cheers. Dad throws his arms up. | Dad | *(bursting with pride)* THAT'S my son! |
| 8 | Milo in the kitchen doorway, watching. His smile fades. | Milo | *(crushed)* That was my recipe... |
| 9 | Milo walks up to Dad. The room goes quiet. | Milo | *(nervous)* Dad... I made that dish. |
| 10 | Dad leans over him, angry. | Dad | *(low, cold)* You? You wash the dishes, Milo. |
| 11 | Dad points at the kitchen door. The guests laugh. | Dad | *(shouting)* Get back in the kitchen! |
| 12 | Slow push in on Milo. One tear. The laughing fades out. | | |
| 13 | Title card: THEY KICKED HIM OUT, THEN THEY NEEDED HIM. | | |

### Scene 3: The kitchen, after closing

| Shot | What we see | Who | Line |
| --- | --- | --- | --- |
| 14 | Milo scrubs a mountain of plates, alone. | | |
| 15 | Jace leans in the doorway, tossing a trophy from hand to hand. | Milo | *(hurt)* You promised me, Jace. |
| 16 | Close on Jace. | Jace | *(laughing at him)* And you believed me? That's so cute. |
| 17 | Milo pulls out a worn red notebook. | Milo | *(standing up for himself)* Every recipe is in here. In my handwriting. I'm showing Dad tomorrow. |
| 18 | Jace stops tossing the trophy. The smile is gone. | Jace | *(ice cold)* ...Tomorrow, huh. |
| 19 | Milo turns off the light and leaves. Jace stays in the dark. | | |

### Scene 4: The fire

| Shot | What we see | Who | Line |
| --- | --- | --- | --- |
| 20 | Milo asleep upstairs. Orange light flickers on his wall. | Milo | *(half asleep)* What's that smell? |
| 21 | He runs down. The kitchen is burning. | Milo | *(screaming)* FIRE! DAD! JACE! WAKE UP! |
| 22 | He grabs the extinguisher and sprays. | | |
| 23 | The fire dies. Milo stands in the smoke, extinguisher in hand. | | |
| 24 | Dad and Jace burst in and see only him. | Dad | *(furious)* WHAT DID YOU DO?! |
| 25 | Milo turns, covered in soot. | Milo | *(out of breath)* I put it out! I heard it and I... |
| 26 | Jace puts a hand on Dad's shoulder. | Jace | *(fake sad)* Dad... he said he'd make you sorry. I heard him. |
| 27 | Close on Milo. | Milo | *(shocked)* What? I never said that! |
| 28 | Quick close-up: a corner of the red notebook sticks out of Jace's back pocket. Nobody notices. | | |

### Scene 5: The front door, rain

| Shot | What we see | Who | Line |
| --- | --- | --- | --- |
| 29 | A bag lands in a puddle. | Dad | *(bitter)* Twenty years I built this place. You burned it in one night. |
| 30 | Milo in the rain, looking up at him. | Milo | *(begging)* Dad, please. Just look at the notebook. |
| 31 | Dad doesn't move. | Dad | *(flat)* What notebook? |
| 32 | Milo digs through the bag. It isn't there. | Milo | *(panicking)* No... no, no, no. |
| 33 | Low angle on Dad. | Dad | *(quiet, final)* I only have one son. |
| 34 | The door slams. Upstairs, Jace waves from his window. | | |

### Scene 6: The junkyard

| Shot | What we see | Who | Line |
| --- | --- | --- | --- |
| 35 | Milo walks alone. The street lights go out behind him, one by one. | | |
| 36 | He crawls under a rusty old food truck to stay dry. | | |
| 37 | A flashlight hits his face. | Old Ray | *(gruff)* Hey! Who's under my truck? |
| 38 | Milo, shaking. | Milo | *(scared)* Sorry, sir. I'll go. I just needed somewhere dry. |
| 39 | Ray lowers the light. His stomach growls. | Old Ray | *(softer)* ...Kid. Can you cook? |
| 40 | Milo looks up at the truck. For the first time tonight, he smiles. | Milo | *(small smile)* Yeah. I can cook. |
| 41 | Cut to Jace in his room, reading the red notebook. He turns to the last page and goes pale. | Jace | *(whisper)* Oh no. What did he write? |
| 42 | Black screen: TO BE CONTINUED. | | |

## 10. Sound and subtitles

- Music: warm in the kitchen, upbeat jazz in the restaurant, sad piano when Dad rejects him, tense strings for the fire, one hopeful note in shot 40, a dark hit in shot 41
- Effects: sizzling pans, crowd cheer, laughing, fire, extinguisher, rain, door slam, footsteps, stomach growl
- Use only music and effects that are allowed on a monetized YouTube channel. Keep a list of where each one came from.
- Voices must always be louder than the music
- Subtitles: big, white, black outline, bottom of the screen, never covering a face

## 11. The full story, so Episode 1 sets it up right

**The big secret:** Jace started the fire to stop Milo from showing Dad the notebook.
On the notebook's last page, Milo wrote that he had changed one ingredient in every recipe, so anybody who copied it would fail.

- **Episodes 1-5:** Milo is blamed and thrown out. He meets Ray and fixes the food truck.
- **Episodes 6-10:** The truck gets famous. Jace tries to steal it, then to destroy it.
- **Episodes 11-15:** The Golden Pan is failing because the stolen recipes don't work. Milo finds proof of who started the fire.
- **Episodes 16-20:** A live cooking final, Milo against Jace. Jace is exposed. Dad begs for forgiveness, and Milo decides what happens next.

## 12. Your first reply

Do not start animating. Reply with:

1. What you found on my computer
2. The assets you still need from me, as a simple list
3. An honest answer: how close to the reference video can we get with what I have?
