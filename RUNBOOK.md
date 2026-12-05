# Daily Instagram story – runbook (@amin.empire.city)

Owner: Amin (Persian speaker; reply to him in Persian). Brokerage: Empire City Real Estate L.L.C.
Audience: Persian speakers worldwide, luxury buyers (properties 2M–40M AED). All prices in AED.

## Every day
1. `pip`-free: Chromium + Playwright, ffmpeg, numpy, scipy are preinstalled in Claude cloud sessions.
2. Pick today's file: `pipeline/stories/<YYYY-MM-DD>.json` (Asia/Dubai date). If it does not exist, write one
   from the backlog below using the same scene types (`hook`, `number`, `point` [icon: check|crane|key|none],
   `list`, `visa`, `cta`), 15–22 s total, last scene a `cta`. Persian, short lines, no emoji. Fonts: Lalezar (titles) + Vazirmatn (body), bundled in pipeline/fonts (OFL).
   Engine3 (default) = kinetic typography, word by word. Markup in any text: `*word*` big gold shimmering emphasis (Lalezar),
   `==word==` gold highlighter pill, `_word_` small soft text. Optional per-scene `fx`: zoom|rise|fly|pop|drop|wipe|blur
   (default rotates per scene), `y`, `size`. Extra scene type `words` (`text`, big multi-line kinetic statement, no list).
   Use 1–2 emphasised words per line and a different fx each scene. Write «رأس‌الخیمه» (with hamza), never «راس‌الخیمه».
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
- Max 1 claim about Amin's record, and only: ranked 1st in sales at Empire City 2024–2026; deals 2.5M–40M AED.

## Backlog of topics
Mortgage for non-residents (general) · Ready vs off-plan · What is a payment plan · Short-term vs long-term rent ·
How to verify a licensed broker · Abu Dhabi Saadiyat overview · Why Ras Al Khaimah · Handover checklist ·
Snagging before handover · Q&A from DMs · Amin introduction · Weekly recap.
