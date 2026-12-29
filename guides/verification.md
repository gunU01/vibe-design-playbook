# One task, one finish line

Adapted from Lydia Hallie's [Rethinking Claude Code best practices](https://claude.dev/blog/rethinking-claude-code-best-practices/#give-claude-a-bigger-task). The transferable part is to give an agent a complete outcome and an independent way to check it. More latitude inside the task is not permission to publish, install integrations, change runtime settings, or relax checks.

## A task worth handing over

For example: “Make the selected day and its appointments unmistakable on the calendar. Keep the date controls, event data, and existing keyboard behavior. Finish by checking the empty day and adding an event at a narrow and a wide viewport.” This gives the agent room to inspect, edit, test and correct a real screen without asking permission for each visual adjustment. It does not grant permission to edit unrelated routes or sync real calendars.

1. Establish what must work before editing. If a check already fails, report the baseline result separately.
2. Use the same local command and CI run for mechanically checkable failures. Do not skip, weaken, or rewrite a failing check to declare a feature complete. If a check itself is wrong, explain the evidence and handle the change explicitly.
3. Render and exercise the user path for visual changes. Compare the same content and viewport. If the environment cannot run a browser, report the missing evidence rather than treating a passing offline check as a visual pass.
4. Finish with what changed, what passed, and what could not be checked. Deployment, protected branch settings, and installation of runtime hooks are separate operations.

## Checks in this repository

| Check | What it proves | What it does not prove |
| --- | --- | --- |
| `sh scripts/check.sh` | Local links and catalog; routing; offline X embed parsing; local source boundaries and optional exact-file digest checks; bounded explorer and collision-safe skill installation; tuning state and demo script syntax | Live link availability, visual quality, or real third-party integration |
| `sh scripts/check.sh --webkit` | Also exercises approval and purpose-first flows in isolated macOS WebKit | Human preference, full browser coverage, or assistive-technology conformance |
| [Pull-request and main workflow](../.github/workflows/check.yml) | Executes the same portable check in GitHub Actions without an application secret | Whether branch protection is configured to require the check |
| [One-command evaluation](one-command-evaluation.md) | A method to compare revisions against unseen tasks with reviewers | A result until that evaluation has actually been run |

No global hooks, Claude permission mode, or cloud settings are installed by this playbook. For a host that already supports trusted hooks, a maintainer can point a hook at the shared command after reviewing its environment and failure policy. For a larger change requiring independent review, share only the necessary diff and ask for reproducible findings; avoid repeated cosmetic review loops.

## Local source reader regression checks

`python3 scripts/test_find_local_source.py` uses temporary fixtures to check demo-directory symlinks, file and parent replacement after validation, FIFO rejection without waiting, malformed or link-based manifests, unverified-source notices, and exact-file digest success and mismatch. It also retains search, text and size-limit coverage. These tests run in the default offline command and CI; they perform no external downloads and do not execute third-party source.

These checks establish reader behavior for the exercised cases. They do not authenticate every record in a local archive or turn untrusted source code into safe executable code. No UI fixture changed in this hardening, so the macOS WebKit suite is not required for this change.

## Explorer skill checks

`python3 scripts/test_explore.py` checks Korean discovery, guide and code-example selection, unknown topics, bounded listing and reads, section boundaries including fenced examples, path rejection, and operation from an unrelated cwd. `python3 scripts/test_install_explorer.py` installs both host skills into temporary profiles, runs their real helpers from another directory, repeats installation, and verifies existing skills are preserved before any install occurs. Both suites run in the default offline check and CI.

The host-specific SKILL.md files can also be checked using the host's skill validator. Metadata validation and helper tests do not prove live LLM selection or response quality. Discovery in a running Claude Code or Codex session can depend on host refresh and trust settings; start a new session if the skill is missing. No product UI changed, so WebKit fixture tests are not required for this addition.
