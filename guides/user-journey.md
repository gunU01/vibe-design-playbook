# Map the user journey before drawing a screen

Use this for a flow with several steps, such as sign-up, checkout or booking. It finds what to remove or move before anyone chooses colors or layout. For a single screen, [step 1 of the workflow](from-link-to-design.md) is enough.

## 1. Fix one person and one situation

Write who is trying, their age or familiarity if it matters, and what made them start now. "A 55-year-old head of household read a news story about an analysis of their home and tries to sign up" says more than "user signs up". Use an invented persona, and say which parts are assumed. Do not put real personal data in it.

## 2. Lay the whole flow side by side

| Goal | Step 1 | Step 2 | ... |
| --- | --- | --- | --- |
| Screen | screenshot or wireframe | | |
| User action | what they read, choose, type and tap | | |

Include permission prompts, terms, keyboards and optional fields. They are steps too.

## 3. Argue each change from the step it belongs to

A list of tips is not the output. For every suggestion, keep the whole chain:

1. **Step:** where on the map the problem is.
2. **What it asks now:** counted and named, not "too many".
3. **Why that hurts here:** at this moment, for this person.
4. **Change:** what moves, goes or gets added.
5. **If the old way has to stay for now:** what still improves it.
6. **What is not known yet:** the data to check, or the case where the change fails and what happens then.

Match the wording to the evidence: recommend, or only "consider" until checked. Discuss the suggestions with others before sharing them as findings.

## Worked example: sign-up in an apartment app

Persona: a 55-year-old head of household read a news story and tries to sign up. Steps: permissions, terms, identity check, sign-up method, ID and password entry, registering the home.

**Permissions**
- Now: six at once, according to the slide, which names location, camera, files and media, phone and nearby devices, before the person has used anything.
- Change: ask only for what basic use needs. Ask for each of the others when its feature is first used, so the burden does not pile up at the start of sign-up.

**Sign-up method and entry**
- Now: the ID method asks for many fields: ID, password, password again, invite code, then a review.
- Direction: phase that method down and recommend one that takes only essential information, such as phone sign-in.
- While ID sign-up remains: let people enter the ID and password without pressing "Next" each time.
- Invite code: analyze how often it is used, then consider showing the input only to people who need it.

**Registering the home**
- Now: the address is chosen region by region, then the apartment.
- Change to consider: search by complex name first.
- Where it fails: the name people know can differ from the one in the database. Then fall back to the existing step-by-step selection.

Summarized from a user journey slide; the slide itself is not included. These are proposals to test, not proven rules, and usage data or a different product can change them.
