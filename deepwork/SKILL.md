---
name: deepwork
description: Use automatically for any non-trivial build task - a new feature, a change touching several files, a refactor, or an architectural change. Runs plan, grilling, approval gate, TDD, code review, verify, log. Do NOT use for questions, explanations, discussion, config tweaks, typo or one-line fixes, or any turn that changes no source code. Also invocable manually as /deepwork <task>.
---

# Deep Work

For a non-trivial task, run these steps in order. No implementation code before Step 3 ends in explicit approval. If the task turns out to be small or obvious, say so in one line and skip the ceremony.

## 1. Plan
Enter Plan Mode (`EnterPlanMode`) if not active, so no edits happen until `ExitPlanMode` is approved. Restate the requirements, list dependencies and risks, and draft a phased plan. For large features, use `mattpocock-skills:write-a-prd` / `prd-to-issues`. Use `codebase-design` / `domain-modeling` if the structure is in question.

## 2. Grill
Run `mattpocock-skills:grilling` against the draft plan. Read the codebase for facts instead of asking. Update the plan after each round. Stop when no branch is left open.

## 3. Approval gate
Present the resolved plan and wait for an explicit "yes / proceed / build it". On "modify: ...", revise and re-present.

## 4. Implement
Record the starting point first: `git rev-parse HEAD` (this is the fixed point for review). If the folder is not a git repo, skip this and note the list of files you will touch instead. Then follow `mattpocock-skills:tdd`: confirm the seams, then one failing test, then minimal code, repeated. Bugs: `diagnosing-bugs` first. Target 80%+ coverage.

## 5. Review
Only if the diff against the Step 4 starting point contains source changes. Run `mattpocock-skills:code-review` with that fixed point. Fix critical and high findings; fix medium where reasonable. Run it once per finished change, not per message. In a non-git folder, `code-review` has no fixed point: instead read each file you changed and review it by hand against the repo's standards and the agreed plan, reporting findings the same way.

## 6. Verify
Run the project's build, type check, lint and tests (`/verify`). Fix and re-run on failure. Never report done on red.

## 7. Log
If the project keeps a CHANGELOG or decision log (ADRs), append an entry. Record any non-obvious architectural, library or pattern choice.

## Summary
End with: what was built, what changed, what is still open, and confirmation that build, tests and lint are green.
