# Vibe Coding Lab: Task Manager

> **Discussion Section** — hands-on AI-assisted coding activity  
> Estimated time: **30 minutes**

---

## Overview

You're a junior developer who just joined a team. The codebase is already running. Your job: ship three small features — using AI as your coding assistant.

---

## Setup

1. Clone or download this repo
2. Make sure you have Python 3 installed
3. No external libraries needed

```bash
python task_manager.py add "Buy groceries"
python task_manager.py list
python task_manager.py done 1
```

Use any AI assistant you like: Claude, ChatGPT, GitHub Copilot, etc.

---

## The Tasks

### Part 1 — Delete a Task (~7 min)

**Feature:** Add a `delete` command that removes a task by ID.

```bash
python task_manager.py delete 2
```

**Your job:**
1. Paste the current `task_manager.py` into your AI assistant
2. Ask it to add the `delete` command
3. Run it and verify it works

**Reflection:** How much did you have to think? Did you read and understand what it generated, or did you just run it?

---

### Part 2 — Add Priority (~10 min)

**Feature:** Add a `priority` field (`low` / `medium` / `high`) to tasks. The `list` command should sort tasks by priority (high → medium → low).

```bash
python task_manager.py add "Fix login bug" high
python task_manager.py list
```

**Your job:**
1. Ask AI to implement this feature
2. Run it: what happened to the tasks that were added **before** this change (i.e., tasks already in `tasks.json` without a `priority` field)?

**Things to probe:**
- What happens with invalid priority values like `"urgent"` or `"2"`?
- Does the sort order match what you'd expect?
- Did the AI warn you about tasks that already exist in `tasks.json`?

**Reflection:** Did the AI produce *working* code or *correct* code? What's the difference?

---

### Part 3 — Due Date (~10 min)

**Feature:** Add an optional `due_date` field when creating a task. When running `list`, flag any task whose due date has passed.

```bash
python task_manager.py add "Submit report" 2025-06-01
python task_manager.py list
# → [ ] 1. Submit report (due: 2025-06-01) ⚠️ OVERDUE
```

**Your job:**
1. Ask AI to implement this
2. Then ask it these follow-up questions (literally paste them in):
   - *"What happens if someone types the date as `June 1` or `01/06/2025` instead?"*
   - *"What if `tasks.json` already exists and none of the tasks have a `due_date` field?"*
3. Note how it responds — does it go back and fix things, or explain why it's fine as-is?

**Reflection:** Did the AI sound confident but produce something fragile, or did it ask *you* to make a decision for some corner case?

---

## Debrief Questions

Come ready to discuss:

1. **Where did AI save you the most time?**  *(boilerplate, syntax, figuring out structure)*

2. **Where did you have to be the engineer?**  *(edge cases, data migration, correctness)*

3. **Did AI ever produce code that ran but was wrong?**  What does that mean for how you'd use it on a real team?

Briefly summarize your thoughts in the worksheet
