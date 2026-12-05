# Pom — growth playbook (content + publishing algorithm)

Read this before writing any episode. The weekly analytics review updates the **"What works for Pom"** and **"Experiments"** sections; the rest changes only when platforms change.
_Last updated: 2026-12-05 (fifth weekly review: 30 episodes scoreable ≥ 72 h + 3 early; **E8 concluded — half supported** (≤ 18 s lifted IG % watched to a 37% median, IG views still 154–193) → ≤ 18 s is the story_why default; **E9 started** (calendar-date opener vs clock-time opener, alternate days); the §8 "leave Instagram" rule was triggered but not applied — decision handed to Paul (E_loop); slots unchanged; YouTube data in Metricool stops on Dec 2)_

## 1. What the platforms reward (sources at the bottom)
| | Strongest signals | What it means for Pom |
|---|---|---|
| **YouTube Shorts** | Whether viewers *choose to view* vs swipe away, average view duration and **average % viewed**, likes, satisfaction. Only "engaged views" (watched past the first seconds) count for monetization. | First 1–2 s decide everything. Short and complete > long. End on the payoff. |
| **Instagram Reels** | **Watch time**, **likes per reach**, **sends per reach** (DM shares). Sends weigh most for reaching non-followers; likes weigh more for followers. Original content only (reposts get no recommendations). | Make it *sendable*: relatable situation + "send this to…" CTA. Trial Reels show a reel to non-followers first — use them for A/B tests (needs a minimum follower count — Pom is not there yet). |
| **TikTok** | Predicted likes, shares, comments, follows, profile visits, **finishing vs skipping**, watch time, sound taps, "not interested". Also post time, region, language, sound, length, hashtags. | Completion + comments. Ask a question people want to answer. English captions, US-friendly posting time. |
| **All (recommender design)** | Systems like ByteDance's Monolith (open-sourced on GitHub) train **online/in real time** from fresh interactions. | The first hours after posting shape distribution → post when the audience is awake; reply to early comments. |

## 2. Episode recipe (default rules)
1. **Hook in frame 1** (no fade-in, no logo). Text readable in < 1.5 s: a number, a date, a "POV", or a relatable pain. Pom must be visible in the first frame. **Pom data (§6): the opener must describe the viewer's own moment right now ("It's 11 PM. Finally me time.", "Day 1 → Day 60", "It's dark at 5 PM") — not an offer/deal, a pop-culture reference or an off-niche fact. Don't add a second instruction line ("Pick A or B") in the first 2 s.**
2. **One idea, one turn.** Structure: hook → problem / A vs B → consequence / time skip → *the line that lands* (stop) → answer + CTA.
3. **Length: 15–20 s for montage/split; story_why 15–18 s** (E8 concluded 2026-12-05: ≤ 18 s held a median 37% on IG vs 27% at 20–25 s) (2026-11-14: every post ≤ 17.7 s held ~50% watched; 18.8–22 s ~32%; every post > 40 s got ≤ 131 IG views and ≤ 206 YT views). Every scene must earn its seconds; cut anything that repeats.
4. **Loop the ending.** Last frame should connect to the first (same pose / same question) so replays feel natural. No lingering after the payoff; CTA ≤ 2 s on screen.
5. **Make it sendable.** The situation must be about *someone you know* ("the friend who always says from Monday"). Instagram caption ends with "📩 Send this to…".
6. **Comment bait that's easy to answer:** one word or A/B ("Comment DAY 1", "A or B?"). Put it at the END only (on-screen + caption). In 20 posts Pom has 1 Instagram comment and 2 YouTube comments in total (2026-11-21) → Paul replying/pinning a first comment matters more than the wording.
7. **On-screen text ≤ ~30 chars per line, max 2 lines at once**, key line in orange.
8. **Consistent character = brand.** Always Pom (orange beanie + scarf). Grey = problem, warm = change.
9. **Captions per platform** (see README): YouTube searchable title (keyword first, ≤ 70 chars ideally), TikTok short question + 3–5 hashtags, Instagram longer + send/save CTA.
10. **Audio quality gate:** every render must be click-free (the 2026-11-03 fix in `pom_audio.py` fades every note's tail; never remove it). A bad-sounding video is worse than no video.

## 3. Publishing algorithm
- **Cadence:** one main video per day (episodes Sun/Mon/Wed/Fri, stories Tue/Thu/Sat), max 1 main video/day, same slots every time — consistency beats perfect timing. Plus TikTok-only "Pom quick" (see README budget).
- **Format (from the 2026-12-05 review):** the daily episode task makes **story_why 15–18 s** (E8 concluded, now default): 4–5 short spoken lines (6 at most), **38–45 spoken words** (Kokoro am_michael 1.05 ≈ 170–180 wpm → ~14–15 s of voice), structure hook → Pom's moment → WHY + name → fix (+ result in the same line) → one-word CTA. Frame 1 = the viewer's own moment in second person, Pom enters in line 2, one-word comment CTA on screen and in the caption ("Comment SNOOZE if this is you"; comment_word 1.12 vs ab_choice 0.91 over 30 episodes). Never a third-person "Pom told / Pom knows" first frame. Duration check for the task: 15–18.5 s.
  - **E9 (from Mon Dec 7, §7) — the opener's first line depends on the publish date (Europe/Bucharest):** **even day of the month → the first line is today's date: "It's December 8."** (then the pain in line 2: "Day 8 of 'I'll start Monday'."); **odd day → the first line is a clock time: "It's 9 PM."** (as in E7/E8). Everything else stays identical in both arms (length, voice, Pom in line 2, CTA, slots). Pick a topic that works with the date (December/holiday/year-end moments are easy) on even days; any 🕐 idea works on odd days. Put `"experiment": "E9"` and `"hook": "date"` (even) or `"hook": "pain"` (odd) in `meta`.
  - The Sun + Wed "Pom's Loop" montage never ran (the task prompt forces story_why); it comes back only if Paul approves changing the task (E_loop, §7).
- **Slots (Europe/Bucharest) — from Metricool `getBestTimeToPostByNetwork`, re-checked 2026-11-21 for Nov 22–28 (same peaks every day, no change; E_slots closed):** the same video goes out per network at
  - **YouTube: 16:00** (peak every day of the week, 15–17 strong)
  - **TikTok: 18:00** (evening peak every day; 10:00 is the other peak)
  - **Instagram: 18:00** (second peak after 10:00; 18:00 also reaches the UK evening / US midday for an English audience)
  - **TikTok-only "Pom quick": 10:00** the day after a main episode (TikTok's morning peak).
  A day is "taken" when it already has a main post (YouTube 16:00 / TikTok 18:00 / Instagram 18:00). Re-check best times at every weekly review; a slot moves only when the data clearly favours another hour between 17:00 and 23:00 for IG/TikTok (2026-11-28, data for Nov 29–Dec 5: 18:00 is still the evening peak on TikTok every day and on Instagram 6 of 7 days — Friday is flat 16–18 h; YouTube still peaks at 16:00 every day → no change. **2026-12-05, data for Dec 6–12: same picture** — TikTok 18:00 is the evening peak every day; Instagram 18:00 every day except Friday (17:00 4,570 vs 18:00 4,418, flat) and Sunday (18:00 2,253 vs 19:00 2,232, flat); YouTube 16:00 every day → no change.)
- **Order of priority when choosing a topic** (the episode task follows this):
  1. Dated/seasonal idea whose date is within 10 days.
  2. A topic/format from "What works for Pom" with the highest score.
  3. A competitor topic that over-performed in the last 30 days (Metricool competitors), done Pom's way.
  4. Fresh idea from this week's trends.
  Keep a 70/20/10 mix: 70% proven formats, 20% variations, 10% wild experiments.
- **Never repeat** a topic already in `episodes/`. A *format* can repeat; a topic cannot (sequels are fine if labelled "Part 2" and the first part scored top-25%).
- **First hour:** the delivery message reminds Paul to reply to the first comments (Metricool Inbox shows comments from all three networks in one place).

## 4. Episode tags (put in every spec as `"meta"`)
```json
"meta": {"topic": "money|habits|time|career|relationships|mindset|business",
         "format": "split|montage|counter|story|list|quick|story_why",
         "hook": "number|date|pov|question|pain|contrarian|story",
         "cta": "comment_word|ab_choice|send_to|save",
         "season": "none|<event name>",
         "series": "none|loop",
         "experiment": "<id from Experiments, or none>"}
```
The weekly review scores episodes and compares tags to learn what works.

## 5. Scoring (per episode, computed by `pom_score.py`)
Each metric is divided by Pom's **median** for that metric (so 1.0 = typical, 2.0 = twice as good), capped at 3, then weighted:
- **Instagram:** retention (avg % viewed) 0.30 · shares/reach 0.25 · saves/reach 0.10 · likes/reach 0.15 · comments/reach 0.10 · reel view rate (3 s) 0.10
- **TikTok:** full-video-watched rate 0.30 · avg watch time / duration 0.20 · shares/views 0.20 · comments/views 0.15 · likes/views 0.15
- **YouTube:** avg view duration / duration 0.40 · likes/views 0.20 · comments/views 0.15 · shares/views 0.15 · views 0.10
**Episode score** = average of the platform scores available. Only score episodes ≥ 72 h old. With < 5 scored episodes, treat results as hints, not rules. Entries with `"removed"` are skipped.
Notes: Metricool returns `null` for Instagram retention (IGRE27), so `performance.json` stores `retention` = avg watch time (IGRE24) / duration, marked `retention_source`. TikTok watch-time fields are `null` too, and **TikTok views (TKPO07) are 0 on every post except ep001 (1)** — the "17–24 TikTok views" in reviews up to 2026-11-21 were TKPO06 *duration* misread as views (corrected in `performance.json` 2026-11-28) → TikTok gets no score. **The score is a per-viewer quality ratio and ignores reach**: small posts can score well on YouTube from 1–2 extra likes (story001/002). Always read the score together with IG/YT views.

## 6. What works for Pom (updated by the weekly review)
_Review 2026-12-05. **30 episodes scored ≥ 72 h** (ep001–ep031; ep006 TikTok-only, no score; ep002/ep009b removed, ep012 never published). ep032–ep034 used as directional evidence (< 72 h; ep032 at 65 h); ep035 goes out today, ep036 tomorrow. Metricool pull 2026-12-05: Instagram + TikTok up to Dec 4, **YouTube only up to Dec 2** (videos published in range + channel evolution stop on Dec 2 → ep032 YouTube is not final, ep033–ep035 have no YouTube data yet)._

| Episode (length, format) | IG views | IG 3-s hold | IG % watched | IG likes/reach | YT views · AVD | Score |
|---|---|---|---|---|---|---|
| ep009 11 PM me time (19.5 s, montage, pain) | 1,521 | 55% | 41% | 3.1% | 1,288 · 7 s | **1.70** |
| ep008 glow-up boring middle (17.7 s, montage) | 1,621 | 67% | 51% | 1.9% | 1,325 · 7 s | **1.66** |
| ep001 the loop (17 s, montage, pain) | 2,067 | 61% | 57% | 4.5% | 1,172 · 8 s | **1.63** |
| ep003 dark at 5 PM (21.9 s, split, pain) | 893 | 58% | 38% | 4.1% | 1,289 · 8 s | **1.59** |
| **ep031 December 1 (17.8 s, story_why, E8, date opener)** | 154 | 57% | 33% | 1.6% | **1,148 · 7 s** | **1.33** |
| ep020 missed day (23.1 s, story_why) | 212 | 57% | 35% | 1.7% | 1,167 · 8 s | 1.33 |
| ep024 2 AM replay (22.0 s, story_why, E7) | 118 | 49% | 25% | 1.8% | 867 · 9 s | 1.27 |
| ep017 told everyone (24.9 s, story_why) | 129 | 63% | 39% | 0% | 1,242 · 10 s | 1.23 |
| ep029 Sunday 4 PM (24.9 s, story_why, E7, day opener) | 160 | 56% | 27% | 2.1% · 1 share | 300 · 7 s · 1 comment | 1.12 |
| **ep030 forget the book (16.8 s, story_why, E8)** | 157 | 55% | **39%** | 1.5% | 167 · 5 s | 1.10 |
| ep023 snooze (24.1 s, story_why, E7) | 150 | 51% | 33% | 0.8% | 895 · 7 s | 0.97 |
| ep027 timer (20.9 s, story_why, E7, money) | 153 | 52% | 33% | 0% | 255 · 5 s | 0.88 |
| ep028 6 PM not lazy (22.6 s, story_why, E7) | 139 | 46% | 33% | 0% · 1 share | 98 · 3 s | 0.66 |
| ep026 leave late (20.4 s, story_why, E7) | 161 | 59% | 39% | 0% | **3** · 3 s | 0.59 |
| ep025 27 tabs (22.8 s, story_why, E7) | 124 | 42% | 19% | 0.9% | **66** · 4 s | 0.58 |
| ep021 unfinished task (22.5 s, story_why) | 116 | 49% | 23% | 1.0% | **3** · 1 s | 0.50 |
| _early:_ ep032 December 2 (17.7 s, E8, date opener, 65 h) | **193** | **60%** | 37% | 0.6% | 2 (YT data ends Dec 2) | – |
| _early:_ ep033 wait for text (16.7 s, E8, 2 days) | 65 | 40% | 26% | 1.8% | – | – |
| _early:_ ep034 forget a name (17.9 s, E8, 1 day) | 9 | 50% | 40% | 0% | – | – |
| (older rows, unchanged order: ep005 1.15 · ep010 1.10 · ep007 1.07 · ep019 0.98 · ep015 0.96 · ep022 0.90 · ep004 0.90 · ep014 0.85 · ep013 0.84 · ep018 0.73 · ep011 0.71 · ep016 0.68; stories off Pom: story001 1.02 · story002 1.00) | | | | | | |

Tag averages (≥ 72 h, n 30): format **montage 1.35** (n 5) · split 1.18 (n 4) · story_why 0.92 (n 19) · **E8 1.22 (n 2: ep030, ep031) vs E7 0.87 (n 7) vs E6 0.90 (n 7)** · hook pain 1.09 (n 15) vs story 0.90 (n 10) · CTA comment_word 1.12 (n 18) vs ab_choice 0.91 (n 12) · topic mindset 1.08 (n 5) · habits 1.06 (n 18) · money 0.95 (n 3) · relationships 0.84 (n 1).
Week totals (posts Nov 28–Dec 4, all story_why): **IG 877 views** (Nov 21–27: 937; Nov 14–20: 1,479) · **YouTube channel 1,742 views Nov 28–Dec 2** (Nov 21–25: 2,390) · **TikTok 0 views** (TKPO07 0 on all 35 posts; account views TKEV02 0, profile views 0). Followers 2026-12-04: YouTube **12 (+1, Nov 29)**, Instagram 4 (+0), TikTok 0 (+0).

1. **E8 (≤ 18 s) fixed retention, not reach.** IG % watched for the three main E8 posts: ep030 39%, ep031 33%, ep032 37% → median **37% vs 27% for the 20–25 s E7 arm** (9 posts), 3-s hold 55–60%. The two ≥ 72 h E8 posts score 1.22 on average — the best story_why pair so far. But IG views stayed at **154–193** (target 250), likes/reach 0.6–1.6%, 0 comments. → ≤ 18 s is the new story_why default; the length lever is used up.
2. **The calendar-date opener is the only story_why signal for reach.** ep031 "It's December 1." got **1,148 YouTube views** (the best story_why upload since ep020, top-25% score 1.33) and ep032 "It's December 2." is the best IG post of E7+E8 (193 views, 60% hold) even at 65 h. Clock-time E8 openers: ep030 167 YT views, ep033 65 IG / 40% hold. n = 2 vs 3 — a hint, so it becomes E9 (one variable: date vs clock-time opener).
3. **Instagram reach is capped for every narrated post — whatever we change.** 22 narrated story_why posts since Nov 13: 116–219 IG views (except ep015 515), while every silent montage/split with a working opener got 893–2,067 (n 6). E6 (length 20–25 s), E7 (viewer-moment opener) and E8 (≤ 18 s) each improved a quality metric and none moved IG reach. The only untested variable left on IG is the format itself (silent text + music, E_loop) — that needs Paul's OK.
4. **YouTube delivery keeps failing on ~1 upload in 4.** < 100 views after ≥ 3 days: ep014 24, ep015 12, ep021 3, ep025 66, **ep026 3, ep028 98** (6 of 19 story_why uploads up to Dec 1). Neighbours of the same format get 477–1,167. Not content → Paul to check those uploads in YouTube Studio.
5. **First signs of engagement on story_why:** ep028 and ep029 got the first IG shares of the format (1 each), ep029 the first YouTube comment since Nov 6; ep031 10 YT likes. Still 0 IG comments on all one-word CTAs.
6. **TikTok: 0 views on all 35 posts** (ep001: 1). Account/connection problem, not content — unchanged since Nov 28.
7. **Money and true stories stay down** (money 0.95, n 3; stories off Pom) — unchanged.
- ep002 "60 days left" deleted by Paul — not data. ep009b never published — not data. ep012 exists in `episodes/` but was never scheduled — not data.

## 7. Experiments (one variable at a time)
| id | Hypothesis | How | Status |
|---|---|---|---|
| E1 | Explicit "Pick A or B" in the first 2 s raises comments & completion | ep004 + ep005 opened with "Pick A or B." | **concluded 2026-11-07 — not supported.** Keep "A or B?" only at the end. |
| E2 | Under-20 s episodes get higher % viewed than 20–25 s | ep010 (17.7 s) vs ep011 (21.0 s) + all montage/split posts | **concluded 2026-11-14 — supported.** Default 15–20 s for montage/split (§2.3). |
| E3 | Money topics outperform habit topics | money ep004, ep007 vs habits | **concluded 2026-11-14 — not supported.** Money = 20% variation only, pain-first opener. |
| E4 | Instagram Trial Reel with an alternative hook finds a better opener | ep009b as `TRIAL_REEL` | **blocked 2026-11-11** — follower requirement (IG 4 followers on 2026-11-21). Re-check monthly; don't schedule Trial Reels. |
| E_story | Narrated story_why (30–40 s) beats the silent montage/split format | ep013, ep014, ep015 vs ep001–ep011 | **concluded 2026-11-21 — not supported.** Avg score 0.86 (0.69 / 0.79 / 1.11) vs montage 1.33; IG 128 / 149 / 508 views vs 893–2,067 for the montage winners. |
| E6 | story_why compressed to 20–25 s keeps the hook and gets ≥ 30% watched / ≥ 800 IG views | ep016–ep022 (20–25 s) vs ep013–ep015 | **concluded early 2026-11-21 — half supported.** % watched up (median 35% vs 24%; ep017 39%, ep019 41%), hold ≥ 50% on 3 of 5; but IG views 126–219, none near 800 (n 2 ≥ 72 h + 3 directional, all five in the same 126–219 band). Keep story_why ≤ 25 s; the bottleneck is likes, not length. |
| E_slots | Per-network slots (YT 16:00, TT/IG 18:00) beat a single 19:00 slot | from 2026-11-03 | **closed 2026-11-21 — keep slots.** Best-time data for Nov 22–28 still peaks at YT 16:00, IG/TT 18:00 every day; the reach drop after Nov 11 happened with identical slots, so it is not a timing effect. |
| E7 | A story_why that opens on **the viewer's own moment** ("It's 7:00 AM. Snooze #4.") gets ≥ 2% IG likes/reach and ≥ 400 IG views | Every story_why from ep021 on (ep021–ep029) | **concluded 2026-11-28 — not supported.** 4 posts ≥ 72 h (ep021–ep024) + 3 directional (ep025–ep027): IG views 116–160 (none near 400), likes/reach 0–1.8% (median 0.9%), 0 comments. Hold stayed fine (median 51%); % watched median 27%. Keep the viewer-moment opener (it costs nothing and holds), but it is not the lever. YouTube 477–888 views when delivered. |
| E_loop (proposed) | Relaunching "Pom's Loop" montages (≤ 20 s, silent text + music, viewer-moment hook) restores 800+ IG views — and tells us whether the IG cap since Nov 11 is the format or the account | 2 per week (Sun + Wed) next to story_why | **needs Paul's OK (asked 2026-11-21, 2026-11-28 and again 2026-12-05)** — the daily episode task can only make narrated story_why (its prompt hard-codes `format: story_why`). After E6, E7 and E8 all failed to move IG reach, this is the only IG variable left. |
| E_quick | 8–14 s TikTok-only "Pom quick" clips add views/follows | 2/week at 10:00 | **paused** — TikTok shows 0 views on every post (Metricool TKPO07). Resume only after Paul confirms TikTok posts are public and get views. |
| E8 | story_why cut to **≤ 18 s** (38–42 spoken words, 4–5 lines) gets **≥ 35% IG watched** and **≥ 250 IG views**, vs the 20–25 s E7 arm (median 27% watched, 116–160 views) | ep030–ep036 | **concluded 2026-12-05 — half supported.** 2 posts ≥ 72 h (ep030, ep031) + ep032 at 65 h: IG % watched 39 / 33 / 37% (median 37% ✓, +10 points), 3-s hold 55–60%, score 1.22 avg vs E7 0.87; but IG views 157 / 154 / 193 (✗, none near 250), likes/reach 1.5 / 1.6 / 0.6%, 0 comments. YouTube: ep031 1,148 views (AVD 39%), ep030 167. → ≤ 18 s becomes the default (§2.3, §3). The §8 failure clause (≤ 200 IG views on 3 posts) was met — see §8 for why story_why stays on Instagram for now. |
| **E9** | A **calendar-date first line** ("It's December 8.") gets more reach than a clock-time first line ("It's 9 PM."): median ≥ 800 YouTube views and ≥ 180 IG views for the date arm vs the clock arm | From Mon Dec 7: **even day of the month = date opener, odd day = clock-time opener** (§3). Everything else identical (15–18 s, Kokoro, Pom in line 2, one-word CTA, same slots). Evidence that started it: ep031 (Dec 1) 1,148 YT views + score 1.33, ep032 (Dec 2) best IG of E7/E8 (193); clock-time E8 posts ep030 167 YT, ep033 65 IG. | **started 2026-12-05.** Conclude 2026-12-19 when each arm has ≥ 4 posts ≥ 72 h (Dec 7–15). Metrics: YT views (exclude uploads < 100 views as delivery failures, §8), IG views, IG 3-s hold, IG likes/reach. If the date arm wins on YT and IG → date opener becomes the default until Dec 31 (and "It's Monday."-type day openers get tested in January). |

## 8. When content should change (decision rules for the review)
- A format scores < 0.7 three times in a row → pause it.
- A topic/format scores > 1.5 twice → make it a series (done 2026-11-14: **"Pom's Loop"** = habit-loop montage, pain hook, ≤ 20 s; ep001 1.53 + ep009 1.60). Title pattern: "<the moment> — Pom's Loop #N" only in the IG/TikTok caption, not the first frame.
- Retention low but shares high → the idea is good, the pacing is slow → cut the middle.
- Retention high but shares/comments low → stronger CTA / more relatable framing.
- YouTube views low but IG/TikTok fine → the first frame/title is the problem (YouTube is the most search/title sensitive).
- **IG 3-s hold < 45% → the opener failed** (2026-11-14: all 4 such posts got ≤ 163 views). Rewrite the first scene for that topic before reusing it.
- **IG % watched < 25% with hold ≥ 50% → the video is too long for its idea** (ep013): cut to ≤ 25 s.
- A format family that stays ≤ 200 IG views on 3 posts → stop it on Pom (applied 2026-11-14 to true/unsolved stories: story001, story002 → Mystery Frames only). **2026-11-21: story_why triggered this on Instagram (6 posts ≤ 200); 2026-11-28: E7 also stayed ≤ 160 on 7 posts.** Decision 2026-11-28: story_why stays on Instagram for one more test (E8, ≤ 18 s) because Instagram is the platform E8 measures and posting a low-reach reel has no known penalty; if E8 also stays ≤ 200 IG views on 3 posts, story_why leaves the Instagram main slot (YouTube + TikTok only) until Paul switches the task to Pom's Loop montages. **2026-12-05: the clause was met (ep030 157, ep031 154, ep032 193) but NOT applied:** E8 raised IG % watched to 37%, no penalty for low-reach reels has shown up, taking Pom off Instagram would leave no format there at all (TikTok gives 0 views, so IG + YouTube are the only live platforms), and E9 needs IG to measure the opener. Paul decides: approve E_loop (montages Sun + Wed) or say "pause Instagram" — until then story_why keeps posting to Instagram.
- **A platform shows 0 views on every post → check the account before judging content** (2026-11-28: TikTok 0 views on 27 posts).
- **YouTube views < 100 after 3 days while neighbours get 500+ → delivery problem, not content** (ep014, ep015, ep021, ep025): exclude from YouTube conclusions and ask Paul to check YouTube Studio.
- **IG hold ≥ 50% and % watched ≥ 35% but likes/reach < 1% → the video is watched but not felt** (ep017, ep019): make the first frame about the viewer, make the payoff a recognisable "that's me" moment, end with a one-word comment CTA.

## Sources
- TikTok official: [Introduction to the TikTok recommendation system](https://www.tiktok.com/transparency/en/recommendation-system)
- Instagram (Mosseri's guidance, summarized): [Kompozy](https://kompozy.io/news/instagram-mosseri-ranking-signals-guidance), [Buffer](https://buffer.com/resources/instagram-algorithms/)
- YouTube Shorts metrics (citing YouTube Help): [Shortimize – Shorts retention](https://www.shortimize.com/blog/youtube-shorts-retention-rate)
- Recommender design (Monolith, ByteDance, open-source): [MLOps newsletter](https://mlops.substack.com/p/tiktoks-recommendation-engine-explained)
- Hook types by content type: [Bytecap research](https://www.bytecap.io/research/best-hooks-for-youtube-shorts)
- Posting frequency: [Buffer – how often to post](https://buffer.com/library/how-often-post-social-media)
- Best times: Metricool `getBestTimeToPostByNetwork` (brand pomschoices, weeks of 2026-11-03, 2026-11-08, 2026-11-15, 2026-11-22, 2026-11-29 and 2026-12-06)
- Pom performance: Metricool analytics (brand pomschoices), pulled 2026-11-07, 2026-11-14, 2026-11-21, 2026-11-28 and 2026-12-05 → `analytics/performance.json`
- Competitors: Metricool YouTube competitor videos (Oct 15–Nov 14, Oct 22–Nov 21, Oct 29–Nov 28, Nov 5–Dec 5) → `ideas/COMPETITORS.md`, `ideas/IDEAS.md`
