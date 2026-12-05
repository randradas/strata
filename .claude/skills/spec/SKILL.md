---
name: spec
description: Draft a new feature spec (what and why, no how). Use when the user wants to start a feature, write a spec, or says /spec.
---

# Write a spec

1. Read `specs/README.md` and `docs/product.md`. Read other docs only if needed.
2. Run the start step (`specs/README.md`, Git) before writing any file.
3. Create the spec first: copy `specs/_template/` to `specs/NNN-slug/` (NNN = highest existing number + 1, slug from the title). In all three files replace `NNN-slug`, `Feature title` and `YYYY-MM-DD` with the spec id, the title and today's date.
4. Run the `grill` skill on the feature. Decisions land in the spec's `## Decisions` as they are settled.
5. When the grill ends, write Problem, User stories and Acceptance criteria (`AC1`, `AC2`...; each names the decisions it comes from).
6. Keep it tech free. No file names, no libraries.
7. Leave `status: draft`. Ask the user to approve. On approval set `status: approved` and commit (rules: `specs/README.md`, Commits).
