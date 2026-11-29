---
name: motherboard-page
description: >-
  Build the teacher's Motherboard: one private page where everything reaches
  them (Yes/No cards, a 2-minute list, a note box, command buttons, goal pace,
  a Content week grid and a Library of every plan). Use for "/motherboard-page",
  "build my Motherboard page", or after motherboard-sheet is done.
---

# motherboard-page (Layer 3: the one door)

The Motherboard is the only thing the teacher opens. Every job reaches her
through it. Build it well: she will look at it every day.

## Before you start
1. Read setup.md. Layers 1 and 2 must be done; if not, say which command comes
   first and stop.
2. Read the Rules doc for her brand colors and fonts. If none, ask for 2 to 3
   colors and offer a clean default (white page, 1 accent).
3. In the Claude app: build it as an artifact (a published page). Before
   writing it, check what the artifact tools offer for (a) a database that
   keeps data between visits and (b) a Google Sheets connector the page can
   read and write; use their own instructions (guide, describe_capabilities).
   In Claude Code with no artifact tool: build one self-contained HTML file in
   ~/.claude/motherboard/ and tell her it shows data as of its last build.

## Start from the starter page
`templates/motherboard-starter.html` in this pack is a working Motherboard with
sample data for a pretend teacher (Home, Content week, Library, Team). Copy it,
put in her name, colors and goal, then replace the DATA block with her real
Command Center data and wire each spot marked `wire:` (Yes/No answers, the
note box, the buttons) to write to her Motherboard Inbox tab. Add anything
below that the starter does not have yet.

## What it shows (build every part)
**Home tab** (in this order, phone first):
1. Greeting + today's note (written each morning by the sweep), starting with
   the YESTERDAY line.
2. **Needs your yes:** each Motherboard Inbox row with Type "ask" and no answer,
   as 1 card: the question, a Yes button, a No button, and a small "change"
   box. A tap writes her answer into column E of that row, sets F "new", and
   hides the card at once.
3. **Needs you:** up to 5 short tasks (2 to 10 minutes), the top 3 marked,
   each with a tick box. Kept in the page's database (doc board/today, field
   items: text, detail, who, mins, urgent, due, done).
4. **Tell your Chief of Staff:** 1 text box; Send appends a Motherboard Inbox
   row (Type "note"). Keep a half-typed draft through refreshes.
5. **Buttons:** Run it all, Mac time, Pull numbers, Check for anything new.
   Each appends a Motherboard Inbox row (Type "command", the button's words)
   and locks for a minute so it is not sent twice.
6. **Goal pace:** her goal vs where she should be today (goal x days passed /
   days in the goal year), from the newest Weekly Numbers rows.
7. **Scoreboard:** the last 28 days vs the 28 before, per account (Weekly
   Numbers rows whose metric ends in "28d"; Period "last 28 days" or "28 days
   before"), with the % change in green or red. Empty state: "Numbers come
   with the Friday pull."
8. **Due soon:** the next 4 dated things.

**Content week tab:** a grid, Monday to Sunday across, one row per kind (Reel,
Carousel, Post, Story, Email, Pin, Blog), each card with the time, account,
where, a short title, its status dot (posted, scheduled, needs you, missed,
planned) and its picture when one is saved with the page. Filter by account.
"X of Y placed" count. Today's column marked. On a phone, one day per swipe.

**Library tab:** a link to every plan, sheet and doc she keeps, in groups, so
the Motherboard is the only thing she opens (doc board/library: groups of
title, url, what).

**Team tab:** 1 line per helper: last run, what it did, what it waits on.

## Must haves
- Reads the Command Center live where the tools allow; shows "From your
  Command Center, [time]" under live numbers.
- A Refresh button; pull down to refresh on a phone.
- Everything readable at 390 px wide; buttons at least 44 px tall.
- Never show an error code to her: show a plain sentence and what happens next.
- Text from the sheet is shown as text, never as markup.

## Finish
1. Look at it (screenshot or open it) at desktop and phone width; fix what is
   cramped or cut off.
2. Add 1 test ask row to Motherboard Inbox ("Test: tap Yes to check your
   Motherboard works.") and ask her to tap it.
3. Update the Current Plan: "THE ONE DOOR: [link]". Update setup.md
   ("Layer 3 done", link).
4. Tell her in 3 lines: the link, what to tap, next command `/motherboard-sweep`.
