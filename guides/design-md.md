# A short DESIGN.md before building

Write this when the target project has no design system to read. If it has one, use that instead. Exact values and short rules leave less room for generic defaults. The front matter follows the idea of Google Labs' [design.md](https://github.com/google-labs-code/design.md) format (alpha); replace every value below with one that fits the project.

```md
---
name: <project>
colors: { ink: "#231f1c", muted: "#5f5750", paper: "#f6f2ec", line: "#ddd5ca", accent: "#9a3f22" }
typography: { body: "16px/1.6 system-ui", h1: "28px/1.3 700" }
spacing: [4, 8, 16, 24, 40]
rounded: { control: 6px }
---
## Intent
Who is here and what they came to do, in two sentences.
## Rules
- Accent is used only for actions.
- No badge, recommendation, slogan or number without a real source.
- No gradient, emoji, shadow or hover lift unless it has a job.
- Buttons name what they do. Touch targets are at least 44px.
- The main comparison or action works at 375px without horizontal scrolling.
```

Keep it under a page. Add a rule only after a real screen showed the problem. Then follow the screenshot check in [step 3 of the workflow](from-link-to-design.md#3-implement-the-job-then-look-at-it).

Evidence so far: one pricing screen, one author, not blind. The version with these rules and a screenshot pass had no invented claims and no broken labels. That is a single trial, not a measured effect.
