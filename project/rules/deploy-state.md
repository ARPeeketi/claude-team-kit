---
paths:
  - "records/planning/DEPLOY_STATE.md"
---
# DEPLOY_STATE — what is deployed where (one home: the project's deploy-checklist skill, if it has one)
- The pin is written by WHOEVER LEARNS it — an actual deploy, or the client's post-deploy report — never only by a deploy act.
- A deployment claim is DERIVED by ancestry against the deployed pin (`git merge-base --is-ancestor <sha> <deployed>`), never typed in prose; "rides the next deploy" is a claim to derive, not to write.
- The file keeps the list of CLIENT-TUNED KEYS: the source of truth for the stop-and-ask diff at every deploy; a divergence is presented per key (adopt / keep) — never a silent copy either way.
- A client-executed deploy ⇒ the manager writes the COMPLETE checklist here (window · shas · cache hygiene · key diff · ruled config notes · sibling-fix coordination by ancestry) and updates the pins on the report.
