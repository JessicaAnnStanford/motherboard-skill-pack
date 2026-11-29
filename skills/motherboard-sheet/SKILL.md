---
name: motherboard-sheet
description: >-
  Build a teacher seller's Command Center Google Sheet (Catalog, Needs [Name],
  Work Queue, Handoff Inbox, Team Log, Weekly Numbers, Motherboard Inbox) and
  fill the Catalog with one master name per product. Use for "/motherboard-sheet",
  "build my Command Center", or after motherboard-start is done.
---

# motherboard-sheet (Layer 2: the Command Center)

One Google Sheet holds every list, so nothing lives only in a chat. Every job
reads and writes it.

## Before you start
1. Read setup.md (see motherboard-start). If Layer 1 is not done, say so in 1
   line and offer `/motherboard-start`. Stop.
2. You need Google Sheets (and Drive) connected. If no Sheets tool is
   available, tell the teacher in 1 line to connect Google Drive in Claude's
   Connectors, and stop. Do not ask them to build the sheet by hand.

## Step 1: make the sheet
Name: "[Name]'s Command Center". Make these tabs with these header rows,
exactly (column letters matter: other commands read them):

| Tab | Columns |
|---|---|
| Catalog | A ID, B Master name, C Current listing title, D Shop(s) live on, E Price, F Grades, G Product type, H Folder link, I Cover link, J Status (live, draft, off, fixing), K Notes |
| Needs [Name] | A #, B Added, C From, D Question, E Inbox ID, F Status (open, asked, answered, done, later), G Her answer |
| Work Queue | A Do on or after, B From, C Site, D Job, E Approved (yes, no, pending, not needed), F Done, G Notes |
| Handoff Inbox | A Date, B From, C To, D Message, E Status (new, read, done), F Reply |
| Team Log | A Date, B Who, C What, D Link |
| Weekly Numbers | A Pulled, B Source, C Metric, D Period, E Value, F Unit, G Note |
| Motherboard Inbox | A ID, B Sent, C Type (note, ask, command), D Item, E She says, F Status (new, working, done, question), G Answer, H Answered |
| Social Log | A Date, B Account, C Where, D Kind, E Time, F Title, G Picture link, H Status, I Checked |
| Meme Log | A Date, B Time, C Folder, D File, E Post link, F Facebook post, G Facebook story, H Notes |

Freeze row 1 on every tab. Make the Status columns dropdowns with the values
listed.

## Step 2: fill the Catalog
Get the product list the easiest way available, in this order:
1. A listings export file the teacher gives you (TPT and most shops have one).
2. Their public store page, read in a browser or with web fetch (read only).
3. Ask for a list (last resort).
For each product: 1 row. Pick ONE master name (the clearest current title,
under 80 characters, no keyword stuffing); write it in B and the current
listing title in C. Never invent a price, grade or product. Unknown = blank.

## Step 3: first entries
- Team Log: [today, "Chief of Staff", "Command Center built: [N] products in the Catalog.", sheet link]
- Team Log: "DECISION: ONE NAME. Catalog column B is the master name everywhere."
- Needs [Name] row 1: "2-minute check: open the Catalog and look at 10 master names. Yes = keep this style. No = tell me what to change."

## Step 4: finish
Update setup.md ("Layer 2 done", sheet link). Tell the teacher in 3 lines:
the sheet link, how many products, and the next command: `/motherboard-page`.
