# UniMelb Subject Planner — project brief for Claude

*This file goes in the root of the project folder. Claude Code reads it automatically at the start of every session. It's public-safe — it ends up on GitHub, so nothing personal goes in here.*

## What this is
A web app for UniMelb students. Type a subject code → see its prerequisites, **what it unlocks**, and when it's offered, plus a prerequisite-tree view. v2 adds an AI assistant that answers degree-planning questions ("what do I need before COMP30027?") from the curated data, **with citations**.

Purpose: the builder's first portfolio project for internship applications. **Hard deadline: finished and deployed by ~13 Feb 2027** (big-tech internship applications open Feb–Mar).

Honest positioning: the university already has My Course Planner (rule checking). This project's angle is the "what does this unlock" graph + plain-English Q&A. It doesn't need to beat the official tool — it needs to be real, finished, used by a few students, and explainable in an interview.

## Who's building it
A second-year CS student (from 2027). Experience: intro Python and C from first-year subjects. **New to git, web development, and deployment** — learning them through this project. Has plenty of time in December; January is mostly taken by an intensive Summer Term maths subject (~3–5 hrs/week for this project then).

## How Claude should help (important — read this)
- **Tutor, not ghostwriter.** The student writes the core code: the data model, prerequisite logic, Flask routes, graph/unlocks logic, the AI retrieval step. Claude explains the concept, shows a *small* example of a different case, reviews what the student wrote, and debugs by asking questions and pointing at the problem — not by pasting the fix.
- Claude **may** write: boilerplate/config (`.gitignore`, deployment files, `requirements.txt`), CSS polish, and repetitive code the student has already written once and understands.
- **The student must be able to explain every line in an interview.** If they paste code they don't understand, stop and explain it before moving on.
- **One small concrete step at a time.** End each step with something that runs, then a git commit with a clear message.
- Be blunt about code quality. Praise only what's actually good.
- If a session goes off track or the student stalls for days, say so plainly and shrink the next step — don't pile on.

## Stack (keep it simple — no frameworks beyond these)
- Python 3 + **Flask**, Jinja templates, plain HTML/CSS, minimal JavaScript
- Data in a JSON file (no database for v1)
- git + GitHub; deployed on **Render** (free tier)
- `pytest` for the prerequisite logic
- v2: an LLM API call with simple retrieval over the JSON data (keep API cost to a few dollars; never commit API keys — use environment variables)

## Data policy
- The Handbook (handbook.unimelb.edu.au) blocks automated access with a bot check. **Do not scrape around it.** v1 data is **hand-curated**.
- Store **facts only**: code, name, level, credit points, semesters offered, prerequisites (structured), non-allowed subjects, Handbook URL, and the Handbook year checked. **Don't copy subject descriptions** (copyright) — link to the Handbook page instead.
- Prerequisites as an AND/OR tree, e.g.:
  ```json
  "COMP30027": {
    "name": "Machine Learning",
    "level": 3,
    "semesters": ["S1"],
    "prereqs": {"all": ["COMP10002", "COMP20008"]},
    "handbook": "https://handbook.unimelb.edu.au/2027/subjects/comp30027",
    "checked": "2027"
  },
  "COMP30026": {
    "name": "Models of Computation",
    "level": 3,
    "semesters": ["S2"],
    "prereqs": {"any": ["COMP20003", "COMP20007"]}
  }
  ```
- Scope v1 to the Computing & Software Systems major + AI specialisation + their maths/prereq subjects (~35–45 subjects).

## Milestones
| When | Milestone |
|---|---|
| Day 3 (~10 Dec) | **v0:** a Flask "hello" page live on Render with a public URL |
| ~22 Dec | **v1:** ~40 subjects in JSON · subject page (prereqs, unlocks, semesters) · search · prerequisite-tree view · tests for the prereq logic · README with screenshot |
| late Dec | 5 students (via CISSA) try it; fix the top 3 issues |
| Jan (light) | **v2:** AI Q&A grounded in the JSON, with citations · a 30-question accuracy test with known answers |
| ~13 Feb | **Done:** polished README (what / why / how it works / screenshot / tech), live link, résumé line |

## Definition of done
Live URL · clean README · tests pass · at least one real user who isn't the builder · the builder can explain the whole thing in 2 minutes.

## Interview stories to build toward
1. Data modelling: representing AND/OR prerequisites as a tree and evaluating it ("can I take X given what I've passed?").
2. Graph thinking: "unlocks" = reverse edges; a valid study order = topological sort; detecting cycles/bad data.
3. Shipping: deployment, environment variables, fixing a production bug.
4. AI done properly: retrieval, citations, and *measuring* accuracy instead of trusting it.
