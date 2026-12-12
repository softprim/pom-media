# Pom — growth playbook (content + publishing algorithm)

Read this before writing any episode. The weekly analytics review updates the **"What works for Pom"** and **"Experiments"** sections; the rest changes only when platforms change.
_Last updated: 2026-12-12 (sixth weekly review: 37 episodes scoreable ≥ 72 h + 3 early; **E9 running** (date vs clock opener — slight lean to the date, too early, conclude Dec 19); **ep036 "liking gap" broke the IG cap (879 views, 3 shares)** → E10 queued (reassurance payoff, starts Dec 20); TikTok marked paused in §3 (Paul stopped it Dec 6); slots unchanged; YouTube data in Metricool stops on Dec 9; ep035 YouTube upload missing + ep036 YouTube 1 view → Paul to check Studio)_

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
  - **TikTok: 18:00 — PAUSED since 2026-12-06** (Paul: the Pom TikTok account is blocked; every post up to Dec 5 got 0 views). Episodes go out on **YouTube 16:00 + Instagram 18:00 only** until Paul turns TikTok back on; the TikTok slot stays here for that day (evening peak every day, 10:00 the other peak).
  - **Instagram: 18:00** (second peak after 10:00; 18:00 also reaches the UK evening / US midday for an English audience)
  - **TikTok-only "Pom quick": 10:00** the day after a main episode (TikTok's morning peak).
  **2026-12-12, data for Dec 13–19: same picture** — Instagram 18:00 is the evening peak every day except Friday (17:00 4,570 vs 18:00 4,418) and Sunday (18:00 2,253 vs 19:00 2,232), both flat; YouTube 16:00 every day; TikTok 18:00 every day → no change.
  A day is "taken" when it already has a main post (YouTube 16:00 / Instagram 18:00; TikTok paused). Re-check best times at every weekly review; a slot moves only when the data clearly favours another hour between 17:00 and 23:00 for IG/TikTok (2026-11-28, data for Nov 29–Dec 5: 18:00 is still the evening peak on TikTok every day and on Instagram 6 of 7 days — Friday is flat 16–18 h; YouTube still peaks at 16:00 every day → no change. **2026-12-05, data for Dec 6–12: same picture** — TikTok 18:00 is the evening peak every day; Instagram 18:00 every day except Friday (17:00 4,570 vs 18:00 4,418, flat) and Sunday (18:00 2,253 vs 19:00 2,232, flat); YouTube 16:00 every day → no change.)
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
_Review 2026-12-12. **37 episodes scored ≥ 72 h** (ep001–ep038; ep006 TikTok-only, no score; ep002/ep009b removed, ep012 never published). ep039–ep041 used as directional evidence (< 72 h); ep042 goes out today, ep043 tomorrow. Metricool pull 2026-12-12: Instagram up to Dec 11, **YouTube only up to Dec 9** (ep040–ep043 have no YouTube data yet), TikTok has no posts after Dec 5 (Paul stopped TikTok on Dec 6). `pom_score.py` has no age filter — the review scores a copy of `performance.json` limited to episodes published ≤ 72 h before the pull._

| Episode (length, opener) | IG views | IG 3-s hold | IG % watched | IG likes/reach | YT views · AVD | Score |
|---|---|---|---|---|---|---|
| ep009 11 PM me time (19.5 s, montage) | 1,521 | 55% | 41% | 3.1% | 1,292 · 7 s | **1.68** |
| ep008 glow-up boring middle (17.7 s, montage) | 1,621 | 67% | 51% | 1.9% | 1,325 · 7 s | **1.62** |
| ep001 the loop (17 s, montage) | 2,067 | 61% | 57% | 4.5% | 1,172 · 8 s | **1.61** |
| ep003 dark at 5 PM (21.9 s, split) | 893 | 58% | 38% | 4.1% | 1,289 · 8 s | **1.56** |
| **ep035 December yes list (17.6 s, date "It's December 5.")** | 155 | **63%** | **58%** (best story_why ever) | 1.7% · 1 save | **missing** (no Dec 5 upload in Metricool) | **1.75** (IG only) |
| ep032 December 2 (17.7 s, date) | 193 | 60% | 37% | 0.6% | 219 · 16 s | 1.53 |
| **ep038 year went fast (18.0 s, E9 date "It's December 8.")** | 59 | **65%** | 35% | **4.3%** | **936 · 6 s** · 15 likes · 1 comment | 1.49 |
| **ep037 explain it (17.6 s, E9 clock "It's 9 PM.")** | 115 | 55% | 30% | 0% | 734 · 14 s | 1.46 |
| ep031 December 1 (17.8 s, date) | 154 | 57% | 33% | 1.6% | 1,175 · 7 s | 1.30 |
| ep020 missed day (23.1 s) | 212 | 57% | 35% | 1.7% | 1,167 · 8 s | 1.29 |
| ep024 2 AM replay (22.0 s, E7) | 118 | 49% | 25% | 1.8% | 867 · 9 s | 1.25 |
| ep033 wait for text (16.7 s, clock) | 65 | 40% | 26% | 1.8% | 794 · 5 s | 1.04 |
| ep034 forget a name (17.9 s, clock) | 15 | 46% | 36% | 0% | 813 · 5 s | 0.85 |
| **ep036 liking gap (17.2 s, clock "It's 11 PM.")** | **879** | 51% | 35% | 1.5% · **3 shares · 2 saves** | **1** (delivery failure) | 0.64 (IG 1.28) |
| _early:_ ep039 compliment (17.1 s, E9 clock, 3 days) | 153 | 49% | 33% | 1.5% | 811 · 5 s | – |
| _early:_ ep040 teach it (17.6 s, E9 date, 2 days) | 128 | 51% | 31% | 4.7% | – | – |
| _early:_ ep041 group chat (17.9 s, E9 clock, 1 day) | 126 | 51% | 38% | 0% | – | – |
| (older rows: ep017 1.20 · ep005 1.14 · ep029 1.14 · ep030 1.09 · ep010 1.08 · ep007 1.04 · ep019 0.96 · ep015 0.94 · ep023 0.94 · ep004 0.88 · ep022 0.88 · ep027 0.87 · ep014 0.84 · ep013 0.82 · ep018 0.72 · ep011 0.71 · ep016 0.66 · ep028 0.66 · ep026 0.58 · ep025 0.57 · ep021 0.49; stories off Pom: story001 1.01 · story002 0.99) | | | | | | |

Tag averages (≥ 72 h, n 37): format montage 1.33 (n 5) · split 1.17 (n 4) · story_why 1.00 (n 26) · **E9 1.47 (n 2) · E8 1.17 (n 7)** vs E7 0.86 · E6 0.89 · hook date 1.25 (n 2 tagged; 5 with a date first line incl. ep031/ep032/ep035, avg 1.52) · CTA comment_word 1.14 (n 25) vs ab_choice 0.89 (n 12) · topic time 1.36 (n 3) · habits 1.09 (n 20) · mindset 1.06 · money 0.93 · relationships 0.84 (n 4 — dragged down by ep036's YouTube failure).
Week totals: **IG reels views of posts Dec 5–11: 1,615** (Nov 28–Dec 4: 883; Nov 21–27: 937) — +83%, but 879 of it is ep036; median post 128. **YouTube channel views Dec 5–9: 2,545** (same 5 days a week earlier, Nov 28–Dec 2: 1,742; +46%). Followers 2026-12-11: **YouTube 14 (+2 since Dec 4)**, Instagram 4 (+0), TikTok 0 (no posts since Dec 5).

1. **The ≤ 18 s format now scores like the montages on YouTube when it is delivered.** E8+E9 uploads (Nov 30–Dec 9): 168–1,175 YT views, median **811** (ep031 1,175 · ep038 936 · ep034 813 · ep039 811 · ep033 794 · ep037 734), and the two E9 posts ≥ 72 h score 1.46–1.49 (story_why best ever). Keep 15–18 s, Kokoro, one-word CTA. YouTube is Pom's main platform now (+2 subscribers this week, the first week with more than one).
2. **One narrated post broke the Instagram cap: ep036 "liking gap" — 879 IG views, 3 shares, 2 saves**, the best story_why ever on IG (ep015 515 was the previous best; every other narrated post 15–219). Same length, voice and opener type as its neighbours; what differs is the **payoff: reassurance about the viewer** ("people like you more than you think") on a social-anxiety moment, which is shareable ("send this to the friend who overthinks every conversation"). n = 1 → not a rule yet; it becomes the next experiment (E10) after E9. It also shows the IG cap is not the narrated format by itself — so E_loop is no longer "the only IG lever".
3. **Date vs clock opener (E9) — too early, slight lean to the date.** All ≤ 18 s posts with a date first line (ep031, ep032, ep035, ep038, ep040): YT median 936 (n 3), IG median 154 (n 5), IG hold 51–65%; clock first line (ep033, ep034, ep036, ep037, ep039, ep041): YT median 803 (n 4, ep036 excluded), IG median 121 (n 6, 879 with ep036 is the outlier). ep035 (date) holds the best story_why retention ever (63% hold / 58% watched). E9 keeps running to Dec 19 as planned.
4. **YouTube delivery keeps failing on ~1 upload in 4.** This week: **ep036 = 1 view after 6 days**, and **ep035 (Dec 5) is missing** from Metricool's "videos published in range" (Dec 4 and Dec 6 uploads are there). Earlier: ep014 24, ep015 12, ep021 3, ep025 66, ep026 3, ep028 98. Neighbours get 700–1,200 → not content. Paul to check both in YouTube Studio.
5. **Engagement is still tiny but rising on IG:** likes/reach 4.3% (ep038) and 4.7% (ep040, early) — the first story_why posts above 2%; ep036 3 shares. 0 IG comments on every one-word CTA; YouTube: 1 comment (ep038).
6. **TikTok: 0 views on all posts up to Dec 5**, posting stopped by Paul on Dec 6 — not data.
7. **Money and true stories stay down** (money 0.93, n 3; stories off Pom) — unchanged.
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
| E_loop (proposed) | Relaunching "Pom's Loop" montages (≤ 20 s, silent text + music, viewer-moment hook) restores 800+ IG views — and tells us whether the IG cap since Nov 11 is the format or the account | 2 per week (Sun + Wed) next to story_why | **needs Paul's OK (asked 2026-11-21, 2026-11-28 and again 2026-12-05)** — the daily episode task can only make narrated story_why (its prompt hard-codes `format: story_why`). After E6, E7 and E8 all failed to move IG reach, this was the only IG variable left — **2026-12-12: ep036 (narrated, 879 IG views) shows the narrated format can reach; E_loop stays a proposal for Paul, no longer urgent.** |
| E_quick | 8–14 s TikTok-only "Pom quick" clips add views/follows | 2/week at 10:00 | **paused** — TikTok shows 0 views on every post (Metricool TKPO07). Resume only after Paul confirms TikTok posts are public and get views. |
| E8 | story_why cut to **≤ 18 s** (38–42 spoken words, 4–5 lines) gets **≥ 35% IG watched** and **≥ 250 IG views**, vs the 20–25 s E7 arm (median 27% watched, 116–160 views) | ep030–ep036 | **concluded 2026-12-05 — half supported.** 2 posts ≥ 72 h (ep030, ep031) + ep032 at 65 h: IG % watched 39 / 33 / 37% (median 37% ✓, +10 points), 3-s hold 55–60%, score 1.22 avg vs E7 0.87; but IG views 157 / 154 / 193 (✗, none near 250), likes/reach 1.5 / 1.6 / 0.6%, 0 comments. YouTube: ep031 1,148 views (AVD 39%), ep030 167. → ≤ 18 s becomes the default (§2.3, §3). The §8 failure clause (≤ 200 IG views on 3 posts) was met — see §8 for why story_why stays on Instagram for now. |
| **E9** | A **calendar-date first line** ("It's December 8.") gets more reach than a clock-time first line ("It's 9 PM."): median ≥ 800 YouTube views and ≥ 180 IG views for the date arm vs the clock arm | From Mon Dec 7: **even day of the month = date opener, odd day = clock-time opener** (§3). Everything else identical (15–18 s, Kokoro, Pom in line 2, one-word CTA, same slots). Evidence that started it: ep031 (Dec 1) 1,148 YT views + score 1.33, ep032 (Dec 2) best IG of E7/E8 (193); clock-time E8 posts ep030 167 YT, ep033 65 IG. | **running (check 2026-12-12): date arm slightly ahead, too early.** ≥ 72 h: ep038 date 936 YT / 59 IG / 65% hold vs ep037 clock 734 YT / 115 IG / 55% hold; early: ep039 clock 811 YT / 153 IG, ep040 date 128 IG, ep041 clock 126 IG. Pre-E9 ≤ 18 s posts, same split: date YT median 936 / IG 154 vs clock 803 / 121 (ep036 879 IG excluded as outlier). Started 2026-12-05. Conclude 2026-12-19 when each arm has ≥ 4 posts ≥ 72 h (Dec 7–15). Metrics: YT views (exclude uploads < 100 views as delivery failures, §8), IG views, IG 3-s hold, IG likes/reach. If the date arm wins on YT and IG → date opener becomes the default until Dec 31 (and "It's Monday."-type day openers get tested in January). |
| **E10 (queued — starts Sun Dec 20, after E9)** | A **reassurance payoff** ("they liked you more than you think" — the viewer is judged less harshly than they fear) gets more IG sends and reach than a plain fix payoff: **≥ 300 IG views and ≥ 2 shares** median, vs the E8/E9 median (~150 views, 0 shares) | Every story_why from Dec 20 to Jan 2 picks a reassurance finding (liking gap family: conversations end later than both want, strangers enjoy the chat more than expected, people want to be told about the spinach, compliments land better — see IDEAS.md 🫶). Opener = the E9 winner; everything else identical. | **queued 2026-12-12.** Evidence: ep036 liking gap 879 IG views / 3 shares / 2 saves vs 15–219 for every other narrated post; Psych2Go "You're NOT As BAD as You THINK You Are" 181.7K. Counter-evidence to watch: ep024 spotlight (reassurance) 118 IG, ep039 compliment 153 IG. Conclude Jan 2 with ≥ 6 posts ≥ 72 h. Until Dec 19, at most 2 reassurance topics inside E9 (one per arm) so E9 stays clean. |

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
- **YouTube views < 100 after 3 days while neighbours get 500+ → delivery problem, not content** (ep014, ep015, ep021, ep025, ep026, ep028, **ep036 = 1 view**; ep035 missing from Metricool): exclude from YouTube conclusions and from the episode score, and ask Paul to check YouTube Studio.
- **One post ≥ 4× the format's IG median (ep036: 879 vs ~150) → it's a topic/payoff signal, not a format signal:** queue 1–2 sequels in the same family (inside the running experiment's arms) and turn it into the next experiment; never change two variables at once.
- **IG hold ≥ 50% and % watched ≥ 35% but likes/reach < 1% → the video is watched but not felt** (ep017, ep019): make the first frame about the viewer, make the payoff a recognisable "that's me" moment, end with a one-word comment CTA.

## Sources
- TikTok official: [Introduction to the TikTok recommendation system](https://www.tiktok.com/transparency/en/recommendation-system)
- Instagram (Mosseri's guidance, summarized): [Kompozy](https://kompozy.io/news/instagram-mosseri-ranking-signals-guidance), [Buffer](https://buffer.com/resources/instagram-algorithms/)
- YouTube Shorts metrics (citing YouTube Help): [Shortimize – Shorts retention](https://www.shortimize.com/blog/youtube-shorts-retention-rate)
- Recommender design (Monolith, ByteDance, open-source): [MLOps newsletter](https://mlops.substack.com/p/tiktoks-recommendation-engine-explained)
- Hook types by content type: [Bytecap research](https://www.bytecap.io/research/best-hooks-for-youtube-shorts)
- Posting frequency: [Buffer – how often to post](https://buffer.com/library/how-often-post-social-media)
- Best times: Metricool `getBestTimeToPostByNetwork` (brand pomschoices, weeks of 2026-11-03, 2026-11-08, 2026-11-15, 2026-11-22, 2026-11-29, 2026-12-06 and 2026-12-13)
- Pom performance: Metricool analytics (brand pomschoices), pulled 2026-11-07, 2026-11-14, 2026-11-21, 2026-11-28, 2026-12-05 and 2026-12-12 → `analytics/performance.json`
- Competitors: Metricool YouTube competitor videos (Oct 15–Nov 14, Oct 22–Nov 21, Oct 29–Nov 28, Nov 5–Dec 5, Nov 12–Dec 12) → `ideas/COMPETITORS.md`, `ideas/IDEAS.md`
