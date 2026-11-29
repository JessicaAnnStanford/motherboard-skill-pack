---
name: motherboard-team
description: >-
  Give the teacher a team of Claude helpers: write one Team Rulebook every
  helper reads, then make one scheduled task per helper on its own days (social
  media, store, pictures, blog, email, new products, money and home), plus the
  computer jobs that work in her signed-in sites. Use for "/motherboard-team",
  "set up my team", "add a helper", or after motherboard-sweep.
---

# motherboard-team (Layers 5 and 6: computer jobs and the team)

## Before you start
1. Read setup.md. Layers 1 to 4 must be done.
2. Ask 1 question: "Which helpers do you want first?" Show the menu from
   `helpers.md` (in this folder) as a short numbered list. Recommend starting
   with 2 or 3 and adding 1 a week. More helpers use more of her Claude plan.

## Step 1: the Team Rulebook (1 doc every helper reads)
Scheduled helpers cannot open Project files, so everything they need lives in
ONE shared doc they can read (a Claude doc, a Google Doc, or a file their tools
reach). Write it with these parts:
- **SHARED:** the goal, the ONE DOOR rule, the safety defaults from the Rules
  doc, the 14 rules from `templates/keep-it-running.md`, QUIET REPLIES (final
  reply 3 lines at most), and the NEVER list.
- **SCHEDULE:** each helper's days and time, all before the morning sweep.
- **One block per helper:** JOB (1 line), OWNS (what only it changes), EACH
  RUN (the steps), DONE WELL (its number), NEVER. Start from `helpers.md`.
- **CURRENT PLAN:** a short copy of what matters this month.
When the Current Plan changes something a helper needs, change the Rulebook the
same day.

## Step 2: one scheduled task per helper
Name: "[Helper name], [job] ([days] [time])". Give it only the connectors it
needs. Prompt:

```
You are [Helper], [Name]'s [job] helper. You run [days].
1. Read the Team Rulebook [where]: SHARED, SCHEDULE, your block, CURRENT PLAN.
   If it will not open: 1 Handoff row To "Chief of Staff" starting "FIX:
   [Helper] could not read the Team Rulebook", then stop.
2. If today is not one of your days and no Handoff row To you starts
   "CATCH-UP" dated today: stop and write nothing.
3. In the Command Center [link] read Handoff rows To you with E "new", new
   DECISION lines in Team Log, and Needs rows from you that now have an answer.
   Do this week's unfinished steps first, then today's work.
4. Anything for [Name] = 1 Needs row (a finished Yes/No, with your
   recommendation), never a message. Every post or email passes the post
   checker first.
5. Log up to 5 Team Log rows [today, "[Helper]", what you did, proof link].
   Set Handoff rows you handled to "done". Final reply: 3 lines at most.
```

## Step 3: computer jobs (only if she has the Claude desktop app)
Jobs that need her signed-in sites run on her computer in the Claude app's
own browser. She signs in there herself once; never type a password.
- **Work sittings**, twice a day at times she picks: every Work Queue row
  with E "yes" or "not needed" and a date that has come, oldest first, at a
  steady human pace; write "DONE [time]: [what]", "PARTLY: done [..], left
  [..]. Next: [who, when]" or "SKIPPED: [why]. Next: [who, when]" in F. Stop at
  any sign-in or robot check (1 Needs row for her to sign in).
- **Button runner:** starts a sitting when she taps Run it all or Mac time.
- **Friday numbers:** read-only pull of sales, payouts and the 28-day
  scoreboard into Weekly Numbers.
Test each one once: can it really open the site and do the job? Anything it
cannot do goes on the CANNOT-DO list and becomes a 2-minute task for her.

## Finish
Add every task to the Current Plan schedule and the Motherboard's Team tab.
Update setup.md ("Layers 5 and 6 done", helpers listed). Tell her in 3 lines
who is on, when they run, and the next command `/motherboard-posting`.
