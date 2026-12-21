# Three purpose-first design comparisons

Open [index.html](index.html) locally in a browser. Use the three example links and the Before/After links to compare the same service at the same window size. These are deliberately synthetic, dependency-free, offline examples. No messages are sent, events stored, or bookings made outside the page. Both variants keep the same task, data and handlers. No real product or design system is being graded.

| Example | Main task | Keep / remove / rewrite | Try in both variants |
| --- | --- | --- | --- |
| 1:1 chat | Find a partner and send a first message | Keep the current state and available action; remove a repeated pitch and decorative signal panel; rewrite “Initialize session” as “Find someone.” | Find someone → cancel; find again → type a message → leave. |
| Personal calendar | Read the selected day and add an event | Keep date, event data and selection; remove a motivational banner and repeated labels; make the date the heading and place navigation next to it. | Next day → empty state → add an event → return to previous day. |
| Bike repair booking | Pick an available time and know the outcome | Keep service, date and both times; remove the promotional claim; rewrite “Continue” as “Confirm booking” because it commits the mock reservation. | Confirm without a time → choose a time → confirm → choose a different time. |

The “before” views exaggerate specific reviewable issues. The “after” views are worked examples, not a universal visual template. Chat has one prominent action; the calendar is a dated working list; booking uses a labelled form with explicit validation. They need not share a card grid.

Use `sh scripts/check_purpose_fixtures.sh` on macOS to exercise both variants of all three flows at 390px and 1100px. An optional directory argument saves after screenshots. Test results confirm the implemented behaviors and layout bounds, not better conversion or universal taste.

For an unseen one-command comparison rather than a worked example, use the [evaluation protocol](../../../guides/one-command-evaluation.md).
