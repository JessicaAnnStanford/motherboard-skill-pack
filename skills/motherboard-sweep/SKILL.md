---
name: motherboard-sweep
description: >-
  Set up the Motherboard's heartbeat: a scheduled morning sweep that carries
  out the teacher's answers, turns new questions into cards, writes the
  Yesterday line, reruns failed jobs and refreshes the Content week. Use for
  "/motherboard-sweep", "set up my morning sweep", or after motherboard-page.
---

# motherboard-sweep (Layer 4: the heartbeat)

## Before you start
1. Read setup.md. Layers 1 to 3 must be done.
2. You need a way to make scheduled tasks (in the Claude app: the scheduling
   tools; in Claude Code: whatever scheduler the session offers). If there is
   none, say so in 1 line and give her the prompt below to paste into a
   scheduled task herself.
3. Ask 1 question: "What time should your morning report be ready?" Default:
   45 minutes before she usually looks at her phone. Avoid the top of the hour
   (busy times run late): pick a minute like :47.

## The scheduled task
Name: "Motherboard sweep ([time] daily)". If it needs her signed-in sites, it
runs on her computer; otherwise in the cloud. Prompt (fill the brackets):

```
You are [Name]'s Chief of Staff running the MORNING SWEEP. Read the Current
Plan and Rules first. Places: Command Center [sheet link] (tabs: Motherboard
Inbox, Needs [Name], Work Queue, Handoff Inbox, Team Log, Social Log, Weekly
Numbers), Motherboard [page link and database].
1. INBOX: every Motherboard Inbox row F "new": notes = do them; asks with E
   filled = carry out her answer, write it in the Needs row (G, F "done"), and
   make the Work Queue or Handoff row that does the work (an answer with no job
   is a failure); commands = start the matching task. Write G (1 to 3 plain
   sentences), H (time), F "done".
2. YESTERDAY LINE: from Team Log, Work Queue results and Handoff "FIX:" and
   "CHECK:" rows since yesterday morning: "Yesterday: everything ran." or
   "Yesterday: [N] done. Missed: [item, why, what happens next]."
3. FAILED RUNS: list every scheduled task; any whose last run did not succeed
   since yesterday morning is named in the Yesterday line and run once more if
   its work is still due.
4. NEW ASKS: every Needs row F "open" becomes a Motherboard Inbox "ask" row
   (1 to 2 plain sentences ending with what Yes and No mean); set F "asked".
   2-minute tasks go on the Needs you list instead. Never twice.
5. FIX ROWS: Handoff rows To "Chief of Staff" starting FIX: or CHECK: = fix what
   you can, write F, set E "done". Only fixes that need her hands go on her list,
   with exact 2-minute steps.
6. BOARD: write today's note (Yesterday line + 1 warm sentence), the Needs you
   list (fits her [hour], top 3 marked), due soon, the Team lines, the Library,
   and the Content week (from Social Log and Work Queue; facts only).
7. Send her 1 short phone message only if something needs her.
Never buy, move money, enter passwords, or delete her files. Final reply: 2
lines at most. Numerals, plain words.
```

## Finish
- Run it once now (fire it) and check the Motherboard shows today's note.
- Add the sweep to the Current Plan's schedule. Update setup.md ("Layer 4 done").
- Tell her in 3 lines: when it runs, what she will see, next command
  `/motherboard-team`.
