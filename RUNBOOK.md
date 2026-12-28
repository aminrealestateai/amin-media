# !! PAUSED (Amin, Dec 28 2026): make and publish NO new Instagram videos until he explicitly says to continue
The daily scheduled task (trig_0137Wa4Ai2qkngLnQVvfdzZG) is switched off. When he says to resume: switch it on, delete this block, and continue
exactly with the agreed plan (Mon/Tue/Wed, 19:30, trial first, 3 with his image : 1 animated; Dec 28 Sobha reel = 1 of 3, so 2 reels come next).

# Daily Instagram story – runbook (@amin.empire.city)

Owner: Amin (Persian speaker). ALWAYS reply to him ONLY in Persian — every message, including final summaries (his permanent rule, Dec 8 2026). Brokerage: Empire City Real Estate L.L.C.
Audience: Persian speakers worldwide, luxury buyers (properties 2M–40M AED). All prices in AED.

## Every day
1. `pip`-free: Chromium + Playwright, ffmpeg, numpy, scipy are preinstalled in Claude cloud sessions.
2. Pick today's file: `pipeline/stories/<YYYY-MM-DD>.json` (Asia/Dubai date). If it does not exist, write one
   from the backlog below using the same scene types (`hook`, `number`, `point` [icon: check|crane|key|none],
   `list`, `visa`, `cta`), 15–22 s total, last scene a `cta`. Persian, short lines, no emoji. Fonts: Lalezar (titles) + Vazirmatn (body), bundled in pipeline/fonts (OFL).
   ENGINE4 (default; see 'Story production v4' below). Engine3 = kinetic typography, word by word. Markup in any text: `*word*` big gold shimmering emphasis (Lalezar),
   `==word==` gold highlighter pill, `_word_` small soft text. Optional per-scene `fx`: zoom|rise|fly|pop|drop|wipe|blur
   (default rotates per scene), `y`, `size`. Extra scene type `words` (`text`, big multi-line kinetic statement, no list).
   Use 1–2 emphasised words per line and a different fx each scene.
   ON-SCREEN SPELLING (Amin): never write the ezafe «ی» after a final «ه» (write «فروشنده برتر», «برنده جوایز», not «فروشنده‌ی/برنده‌ی»); the TTS text may keep «ه‌ی» for correct pronunciation. Write «رأس‌الخیمه» (with hamza), never «راس‌الخیمه».
   Also set `theme` (sky|emerald|sunset|gold|night), `scene` (downtown=Burj Khalifa, beach=Burj Al Arab,
   palm=Atlantis The Palm + The Royal, island=beach/sea for Ras Al Khaimah topics) and `music`
   (Amin prefers epic cinematic and violin/strings: use epic, violin, violin_pop or arabic most days (all original compositions – never copy existing film scores); house|tropical|cinematic|pop occasionally). Never repeat yesterday's theme, scene or music. Prefer bright colourful themes.
3. Render: `python3 pipeline/make_story.py pipeline/stories/<date>.json stories/<date>.mp4`
   (use `--stills` first and look at the frames; fix overflow before the full render).
4. Send the mp4 to Amin and ask in Persian: «استوری امروز را تأیید می‌کنید تا منتشر کنم؟»
5. ONLY after Amin replies with a clear yes in chat for THIS video:
   - `git add stories/<date>.mp4 && git commit && git push` (GitHub Pages serves it at
     `https://aminrealestateai.github.io/amin-media/stories/<date>.mp4`; wait ~1–2 min for Pages to deploy).
   - Windsor.ai `execute_action` connector `instagram`, account `17841468923134141`, action `create_story`,
     params `{"video_url": "<pages url>"}`.
   - Tell Amin it is live. If no approval, do not publish.

## Content rules (legal + no cost)
- Education / personal brand only. Never advertise a specific unit with price (needs a permit).
- Only state facts you can source; add «قوانین/مبالغ ممکن است تغییر کند» where relevant.
- Claims about Amin's record (Amin's own wording, Dec 6 2026): «فروشنده‌ی برتر امپایر سیتی و امارات، طی سال‌های متوالی»;
  «برنده‌ی جوایز متعدد: فروشنده‌ی برتر سال و Top Broker Awards از سازنده‌های مطرح امارات»; deals 2.5M–40M AED.
  Do NOT write «رتبه اول» or specific years (2024–2026).
- VOICE RULE (Amin, Dec 6 2026): any story about Amin himself / Empire City never uses Amin's voice. Use the female
  Persian narrator «Aida – Elegant Persian» voice_id qGncbnqZ2F51o1JHj2RD (cinematic dubbing style), eleven_v4, and speak
  about Amin in the third person («امین، مشاور شما…», «چطور کمک می‌کنه؟»). Other topics keep Amin's voice p205slPeGuTu0SVn06W5.

## Backlog of topics
Mortgage for non-residents (general) · Ready vs off-plan · What is a payment plan · Short-term vs long-term rent ·
How to verify a licensed broker · Abu Dhabi Saadiyat overview · Why Ras Al Khaimah · Handover checklist ·
Snagging before handover · Q&A from DMs · Amin introduction · Weekly recap.

## Story production v4 (from Dec 6 2026) — voice-first, synced words, SFX, real music
1. Write the spec. First scene MUST be a `punch` hook (≤ 2 s, from pipeline/hooks.md, giant gold slam).
   Scene types: punch, hook, words (`visual: "islands"` draws the 4-island map), list, number, point, cta.
   Optional per scene: `fx` (zoom|rise|fly|pop|drop|wipe|blur|slam), `cam` (pushin|pullout|panL|panR|tiltUp|orbit),
   `min` (minimum seconds). Markup: *gold*, ==gold pill==, !!red pill!!, _small_.
2. Voice: creative_generate_speech once per scene (eleven_v4, voice p205slPeGuTu0SVn06W5, generations_count 1),
   text = exactly the on-screen words (markup removed), list items preceded by یک/دو/سه.
3. Save VOICES.json (gen id, duration_secs, words[] from creative_get_flow_run_status media) and run
   `python3 pipeline/voice_sync.py SPEC.json VOICES.json SPEC.json` → durations, word reveal times, voice delays.
4. `python3 pipeline/make_story.py SPEC.json stories/<date>-base.mp4 --silent` (also writes `<out>.sfx.json`).
   Check frames (incl. mid-animation). Move the .sfx.json next to the spec, commit, push, attach base mp4 to the flow.
5. Music: a fresh eleven_music_v2_5 node per video (instrumental, duration = video + 2 s, 1–3 sentence prompt about
   sound only; rotate styles: luxury strings + piano, oud/santur cinematic, warm Persian-pop instrumental, epic orchestral,
   chill deep house). Never the synth music.py for final videos.
6. `python3 pipeline/mixcmd.py SPEC.json SFX.json <music_generation_id>` → paste inputs (replace BASE_NODE_ID with the
   attached base node) and command into creative_execute_sandbox. Voice ≈17 dB over ducked music; SFX from
   pipeline/sfx_library.json. Then composition node (eleven_composition) → content_url.

## Fonts (pipeline/fonts, all OFL)
Lalezar, Vazirmatn (body), Jomhuria (huge display), Changa (bold modern — avoid digits, they render Arabic-style),
El Messiri (elegant), Markazi Text (serif body), Noto Nastaliq Urdu (Persian Nastaliq calligraphy accents).
Per scene: `tfont` = lalezar|jomhuria|changa|messiri (titles), `bfont` = markazi (body). Markup `~~word~~` = gold Nastaliq word.
Mix 2–3 fonts per video (e.g. jomhuria punch, messiri/changa titles, ~~nastaliq~~ accent on one emotional word).
Rejected after testing (broken پ/چ/ژ/گ, ه or ؤ, or digits): Rakkas, Aref Ruqaa, Reem Kufi, Lemonada, Mirza.

## Reel rules from Amin (Dec 6 2026)
- HOOKS: the first 1–3 s must be a shocking, jaw-dropping cinematic moment that stops the scroll (reference he loved:
  realtor hanging out of a helicopter that crash-lands in front of the house, he walks out of the dust and keeps talking).
  Think stunt / action-movie / surprise visuals with Amin himself, plus a shouted spoken line and big SFX (rotor, boom).
  Plain text hooks alone are not enough for reels. Example: pipeline/stories/2026-12-06-reel.json (helicopter crash on Marjan).
- OUTFITS: change Amin's outfit in every video with him, always very elegant and luxurious with refined colour harmony
  (e.g. cream/ivory suit + cream shoes + white shirt + cream tie; white-cream suit + light-blue open-collar shirt, no tie;
  navy, champagne, black-gold...). Never repeat yesterday's outfit; log it in topic_log.json.
- REAL IMAGES: when Amin supplies or names real project images, use them (assets/marjan-real/ for Al Marjan) instead of
  AI b-roll. Al Marjan's 4 islands (Amin's naming, numbered bottom→top): 1 Breeze Island «جزیره نسیم», 2 Treasure Island
  «جزیره گنج», 3 View Island (round, top) «جزیره چشم‌انداز», 4 Dream Island (right, Wynn) «جزیره رویا»; engine4 words scene
  `visual: "marjan"` + `names` draws the numbered map. A real full aerial of all 4 islands is still wanted (ask Amin).
- Verified Wynn Al Marjan facts (Dec 2026): UAE's/MENA's first casino resort; main gaming ~224–225k sq ft (≈21,000 m²);
  sky casino on the 22nd floor (Wynn VP sales); tower topped out, opening September 2027; RAK targets 3.5M visitors/yr by 2030.
  NOT verified (don't state): "largest casino hotel in the world", "world record", "90% progress".

## Pronunciation + CTA rules (Amin, Dec 8 2026, standing)
- TTS TEXT: put full Persian diacritics (زیر/زبر/پیش) on EVERY word of every speech line, so the voice can't misread
  (e.g. «مِلک» melk not مَلِک/مُلک; «می‌پُرسَن» mi-por-san). Never let an ezafe sound slip in where none belongs: write
  «هَمه، اینو…» (comma) so it is not read «همه‌یِ اینو». On-screen text stays without diacritics.
- EVERY story and reel ends with (Amin's final wording, Dec 8 2026): «برای مشاوره به دایرکت یا شماره واتساپ زیر پیام بدید.» — TTS (Amin, Dec 9 2026, standing for EVERY story and reel): «بَرای مُشاوِره، بِ دایرِکت یا شُمارِهٔ واتساپِ زیرْ پَیام بِدید.» — keep the COMMA after «مُشاوِره،» (as in the Dec 8 story Amin liked; without it the voice says «مشاوره‌یِ»; «مُشاوِرِ» did not fix it), «بِ» (not «بِه»), «زیرْ» with sukun (not «زیرِ») (NOT «از طریق لینک زیر») — always «پیام بدید»,
  NEVER «تماس بگیرید» (the number is WhatsApp-only). On screen: cta scene with `title` = «برای *مشاوره*\nبه ==دایرکت==», `sub` = «_یا شماره واتساپ زیر_ *پیام بدید*»,
  `wa` = "+971 48 98 14 98", `waNum` = "" (engine4 draws a green WhatsApp pill). The link is the one in the
  Instagram bio. Text in a video is not clickable; a clickable story link sticker must be added by Amin in the app.
- DUBAI in TTS (Amin, Dec 21 2026, standing): always write «دُبِی» (kasra on ب), never «دُبَی» or «دُبی».
- RAK in TTS: write «رَأسُ‌الخَیمه» (NOT «رَأس‌الخِیمه» — the kasra made it «خی‌مه», wrong). Never say/write «خلیج فارس»; always «دریا».
- Amin on screen: never stunts that cost dignity (no flips/somersaults/jumping in the air); expression serious and dignified with a
  gentle closed-mouth smile (no open-mouth laughing, no teeth). Put these in the Kling prompt + negative prompt every time.
- The WhatsApp card must appear with >= 2 s left and stay to the end (voice_sync.py WA_HOLD enforces it for cta scenes with `wa`).
- WhatsApp number appears ONCE per video, inside the green card, formatted «+971 48 98 14 98» (cta: `wa` = that text, `waNum` = "").
- Reel captions (Amin, Dec 14 2026, standing): the WhatsApp number in the CAPTION is written WITHOUT spaces and with the plus on the LEFT:
  «واتساپ: ‎+97148981498‎» (wrap with U+200E LRM marks so «+» shows on the left in RTL text), then on the next line
  «(wa.me/97148981498، لینک در بیوی پیج)». The on-screen green WhatsApp card is unchanged («+971 48 98 14 98»).

## LOCKED ending line (Amin, Dec 9 2026 — approved "exactly like this" for EVERY story and reel; do not change a character)
- TTS text (Amin's voice or Aida, eleven_v4), exactly: «بَرای مُشاوِره، بِ دایرِکت یا شُمارِهٔ واتساپِ زیرْ پَیام بِدید.»
  (comma after «مُشاوِره،» = no «مشاوره‌یِ»; «بِ» not «بِه»; «زیرْ» with sukun, no ezafe). Reference take: gen fRgyD3ptbtBu64Ja8EQL.
- On screen, exactly: cta scene `title` = «برای *مشاوره*\nبه ==دایرکت==», `sub` = «_یا شماره واتساپ زیر_ *پیام بدید*»,
  `wa` = "+971 48 98 14 98", `waNum` = "" (green WhatsApp card, >= 2 s to the end).
- After generating, check the word list: «مُشاوِره،» «بِ» «دایرِکت» … «زیرْ» «پَیام» «بِدید.»; if any differs, regenerate once.

## Weekly plan (Amin, Dec 8 2026 — from Dec 9 2026 until he changes it)
ONE video per day, alternating: STORY on Dec 9, REEL on Dec 10, story Dec 11, reel Dec 12, …
(rule: (date - 2026-12-09).days even → story only; odd → reel only).
- Story topics (5, rotate so each comes up before any repeats; never the same as the previous story):
  Sobha City «شُبا سیتی» · The Arts District by Binghatti · Empire City Real Estate (the company) · Amin himself · Al Marjan Island.
  Stories about Amin / Empire City use the Aida narrator (third person); project stories use Amin's voice.
- Reel topics (4, same rotation rule): Sobha City · The Arts District by Binghatti · Al Marjan Island · Empire City Real Estate.
- Log each day in pipeline/topic_log.json with "kind": "story" or "reel".

## Facebook auto-publish (Amin, Dec 14 2026, standing)
Amin's Instagram approval also covers Facebook — never ask again. Immediately after every Instagram publish, publish the same
video + same caption (create_reel) to EVERY Facebook Page: «Amin Bagheri Dubai Real Estate» (facebook_organic 1506263319228086)
and «سرمایه گذاری املاک امارات» (not connected to Windsor yet on Dec 14 — check get_connectors; if missing, tell Amin + connect link).
Caption number check before EVERY publish: must contain "+97148981498" (LRM-wrapped), never "+971 48".

## Publish times (Amin, Dec 7 2026, standing from that night)
Reel ~19:30 Asia/Dubai, story ~21:00 Asia/Dubai (after his approval).

## Reel cover (Amin, Dec 7 2026)
Always pick a strong cover frame; when Amin is in the reel the cover MUST show him clearly (face + upper body, looking at camera),
never a frame of only legs/feet or b-roll. Check the exact frame (incl. caption overlay state) before choosing thumb_offset;
the Kling start frame (t=0, before the punch text lands) is usually the best choice.

## Amin's quality checklist — run before EVERY preview (goal: zero corrections)
1. Hook: shocking cinematic first 1–3 s (stunt with Amin for reels; giant slam for stories), shouted/spoken line + big SFX.
2. Voice: stories about Amin/Empire City → female narrator Aida (third person); other content → Amin's voice. Check names in the
   word list: «شُبا», «رَأسُ‌الخَیمه» (fatha on خ: ra-sol-KHEY-me; «الخِیمه» with kasra was mispronounced on Dec 8), «بن‌قاطی».
3. On-screen Persian: no ezafe «ی» after final «ه»; «رأس‌الخیمه» with hamza; no typos; numbers in Persian digits.
4. Claims: Amin's wording only («فروشنده برتر امپایر و امارات، طی سال‌های متوالی»; awards line); no «رتبه اول», no years;
   every project fact web-verified; drop anything unverifiable and tell Amin which and why.
5. Visuals: real project images when available; Amin's outfit new and luxurious each time; lots of motion; varied fonts/fx.
6. Audio: SFX on every text appearance; music fresh, quiet, ducked; voice clear (mean ≈ -18 dB).
7. Corrections: when Amin asks for a fix, change ONLY that thing; keep voice, text, timing, music, effects identical.

## Google Drive backup (Amin, Dec 12 2026, standing)
Right after each video is published, upload every final file of that session to Google Drive with Zapier
`google_drive_upload_file` (file = refreshed signed content_url, folder 1Y3I_Ib0FzXOPO1YtDxGcgn20ukbC5Ocr
«Empire City – Reels & Stories»): final video, Kling clips, each voice line, music, start frames + b-roll images.
Name: «<YYYY-MM-DD> <story|reel> <topic> - <what it is>». Report count + final-video link to Amin in Persian.

## Facebook group, not a second Page (Amin, Dec 23 2026)
- «سرمایه‌گذاری املاک امارات» is a Facebook GROUP managed by the Page «Amin Bagheri Dubai Real Estate». It is NOT a Page: do not look for it in Windsor, and do not tell Amin it is "not connected".
- Only one Facebook Page exists for publishing: «Amin Bagheri Dubai Real Estate» (1506263319228086). The group gets the Page post through Share → Group in Chrome.
- Dec 23: Page posts since Dec 16 are still unchecked against the group (no Chrome tools in the cloud run).

## Tips (Dec 24 2026)
- Generated images CAN be viewed with creative_get_generations. For video frames: write a contact sheet jpg in the sandbox, run it through an image-transform node (model_parameters {"base_hidden": false}, free) and view that generation. Check faces (closed mouth) and that the CTA text does not cover the chin.
- CTA with Amin: use a separate 7 s Kling shot whose start frame has his head in the upper third, no gesture (gestures make him grin).
- Abu Dhabi b-roll prompts: always say flat horizon, no mountains.
- Sandbox: caption overlay needs size large and its own run (180 s limit).


## Pronunciation lock (Amin, Dec 25 2026, standing)
Amin rejected the Dec 25 story because «وین» was read with an «a» sound, although the text was spelled as in earlier videos
(Dec 13, Dec 18). The same spelling can be read differently on each generation, and the word list returned by the TTS only repeats
the input, so it cannot catch this. Rules:
1. Full diacritics on EVERY word; no bare words. Locked spellings: «شُبا» · «رَأسُ‌الخَیمه» · «دُبِی» · «مِلک» · «می‌پُرسَن».
2. Reuse approved recordings instead of generating the word again (no speech cost, no risk):
   - CTA, Amin: gen fRgyD3ptbtBu64Ja8EQL · CTA, Aida: gen hAtRhz0TAR3jPtoVRaEk
   - Wynn, Amin's voice, «اِفتِتاحِ ریزورتِ وین، بَرنامه‌ریزی‌شُده بَرایِ ۲۰۲۷»: gen w2uAldHTcWnUom8LLw5S (published Dec 13).
     Only the word «وین،» = 1.05–1.89 s of that file (starts in the silence of the «ت» in «ریزورتِ», ends in silence).
3. To swap one word: cut both files at silent points, 10 ms crossfade, keep the line's length, remix. Example: Dec 25 story v2.
4. A fix changes only the wrong word; never regenerate the whole video.

## Mix of videos (Amin, Dec 25 2026, standing — replaces the story/reel alternation)
After every 3 videos WITH Amin's image (kind "reel"), 1 animated video WITHOUT his image (kind "story", style of the Dec 25 story).
Count the "reel" entries after the last "story" entry in topic_log.json: fewer than 3 → reel; 3 → story.
Starting point: Dec 25 story → the next three new clips are reels with Amin, then one animated.

## Wynn wording (checked Dec 25 2026, agreed with Amin)
- OK: «اولین و تنها کازینوی امارات» (only land-based licence; re-check before reuse) and «اولین ریزورت یکپارچه کازینویی در خاورمیانه».
- NOT true, never use: «تنها کازینوی خاورمیانه» (Casino du Liban, since 1959) and «بزرگ‌ترین هتل کازینوی دنیا» (Wynn ~225k sq ft gaming; WinStar 600k, Venetian Macao 546k).
- engine4 image scene: add `img` (repo path), `imgZoom`, `imgFocus` to a `words` scene; best Wynn picture: assets/marjan-real/r3.jpg (official render).

## TRIAL FIRST (Amin, Dec 25 2026, standing — newer than the scheduled prompt and overrides its publishing steps)
1. EVERY new video (reel with Amin AND animated story-as-reel) is first published ONLY on Instagram as a trial reel:
   create_video_post with trial_params {"graduation_strategy": "MANUAL"} (not SS_PERFORMANCE). No create_story, no Facebook, no YouTube, no group yet.
2. Amin himself presses «Share to everyone» after some time and moves the reel to his story by hand.
3. Only after he says that is done («شیر شد»): publish to Facebook (story + reel), YouTube Short, and the group (Chrome). Never ask to do it earlier.
4. Log the trial views (media_views) at about 24 h and 72 h, BEFORE he shares or boosts, as `trial_views` in topic_log.json. Later totals mix in shared and boosted views and Windsor cannot split them.

## Trial reel statistics, Dec 25 2026 (Dubai time; lifetime views, boosts cannot be separated)
Dec 4 00:22 471 | Dec 6 20:31 502 | Dec 7 23:14 859 | Dec 8 22:34 1312 | Dec 10 19:31 1305 | Dec 12 19:31 379 | Dec 14 21:54 147 (second upload, 13 min after the first) | Dec 18 19:31 1211
Same hour (19:31) ranges 379–1305: 8 reels do not prove a best hour.

## Publish time (Amin, Dec 25 2026, standing from Monday Dec 28; replaces reel 19:30 / story 21:00)
Every new video, both kinds, goes out at 19:30 Asia/Dubai as a MANUAL trial reel.

## After Amin shares a trial reel (Amin, Dec 25 2026, standing)
He does NOT have to write «شیر شد». The first time Chrome is open after he has pressed «Share to everyone» and put the reel on his story, check it
in Chrome and publish to Facebook, YouTube and the group automatically. This is done by the hourly Chrome task (once Amin has saved its new text on his
laptop); entries wait in topic_log.json with "after_share": "pending" → "done". Set "after_share": "pending" on every new entry.
If he does write «شیر شد», publish at once to Facebook and YouTube without Chrome. Never press «Share to everyone» for him.
