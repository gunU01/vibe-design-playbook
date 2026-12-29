# Repository review and priorities

Reviewed 2026-12-21. This is a review of documentation, local checks, and the agent workflow, not a security test of the referenced vendors or any deployed app.

| Priority | Finding | Improvement |
| --- | --- | --- |
| High | The documentation linked to external galleries, registries and agent tools, but the shared prompt rules did not clearly separate research from executable instructions. A convincing reference can lead to unauthorized installs or data sharing even though this repo itself is static. | Added a source boundary in the agent entrypoint, reference workflow, and reusable prompts. Installation and disclosure still require authorization. |
| High | A topic such as accessibility has a change-oriented prompt, so routing alone did not distinguish “review” from “fix.” Agents also had to open the full table before using the catalog. | Added an offline router with analyze by default, a repository skill, and a small plain-text index. A prompt is not permission to edit. |
| Medium | Existing checks covered in-repo Markdown and catalog consistency, not external URLs, proof of vendor claims, or live UI. | Keep the fast offline check. Next add a scheduled link-health report; use a separate result for blocked, login-required, and moved URLs. Do not turn a transient vendor outage into a required PR failure. |
| Medium | The examples teach visual checks, but AI-specific pending, streaming, retry and approval flows could pass a static audit while still being hard to use. | Added a short AI interaction check. Next create fixtures for a streaming answer, an approval dialog and a cancel/retry state; run axe plus a manual keyboard and screen-reader pass. Automation alone cannot establish WCAG conformance. |
| Medium | The repository had a local documentation checker but no checked-in workflow visible at review time. | Next run the offline checker and router tests on PRs with read-only permissions; add checks for the nine library records when the catalog grows. |
| Low | Documentation mixes React component libraries with stack-neutral guidance. Some tier counts and setup steps can change quickly. | Label the artifact and stack, keep check dates, avoid exact counts as buying advice, and prefer primitives already used by the target app. |

## Local source reader hardening

A follow-up review reproduced two boundary failures: demo search could follow a symlinked `demos/` directory outside the archive, and a source-shaped FIFO could block a read. The reader now opens files relative to a root directory descriptor, refuses symlinks in every relative component, checks the opened descriptor is a bounded regular file, and applies the same checks to cards and manifest reads. Regression tests also cover file and parent-directory replacement after initial path validation.

The previous local-first instruction could discourage an independent check even though a manifest’s mere existence established no provenance. Empty or malformed metadata is now rejected; unpinned reads and searches are explicitly unverified. An optional `--sha256` checks displayed bytes against an independently supplied exact-file digest and refuses mismatches. Guidance permits targeted original-source checks whenever provenance is missing, conflicting or changed, and never limits security reviews. Metadata shape and digest equality do not authenticate an author or prove source safety.
