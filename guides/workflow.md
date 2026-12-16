# Workflow

## 1. Capture a baseline

Look at the current git state and preserve the user's changes. Fix the target route, the real content, and the desktop and mobile viewports, and capture the screen before you change anything. Record what works now and what is broken. You do not need to deploy anything.

In the [brief template](../examples/brief-template.md), write down the target users and the single most important action. If the goal is an inquiry, judge by the inquiry button and what happens after it. Do not give every button the same emphasis.

## 2. Diagnose and choose references

Use [01](../prompts/01-project-brief.md) → [02](../prompts/02-design-audit.md) → [03](../prompts/03-reference-analysis.md) in that order. If the environment cannot show the real screen, supply a screenshot or the relevant code. Do not assume the AI saw the screen just because you passed a URL.

Start with one reference that sets the overall direction and one or two more that fill in what is missing. Rather than naming a site, point to the specific example link, capture, and the part to apply. Motion cannot be judged from a still image, so prepare a clip or a storyboard too.

## 3. Fix one representative screen

Check existing tokens and components first. Tidy type, spacing, and color, then fix the important areas such as the first screen, the CTA, and forms. Once the structure holds up, extend to the repeated screens. Do not mix a full redesign and new features into the same request.

When pasting into a tool, use the whole code block of the Markdown file. Replace each `{{placeholder}}` with real information. The common rules are inside each prompt, so copying a single file is enough. You do not need to have the AI read the whole folder.

## 4. Check states and responsiveness

Besides normal data, check loading, empty, error, success, and long content. Check small screens and enlarged text. 360, 390, 768, and 1440px are starting points, not a list that guarantees compatibility with every device.

## 5. Add motion

Pick the state changes that a static layout does not convey and run [19](../prompts/19-micro-interactions.md). For 3D or scroll effects, first review whether they are needed with [20](../prompts/20-cinematic-motion.md). Build reduced motion and the asset-failure state together with the effect.

## 6. Decide whether you are done

Use [23](../prompts/23-before-after-review.md) and the [checklist](checklist.md). Keep before/after screens under the same conditions, the real check results, and the remaining problems. If only automated checks passed, or the AI merely read the code, do not say visual review is complete.

## MCP and external services

MotionSites offers an MCP for paid design access. 60fps also offers an MCP for search and motion analysis, with a separate paid plan. See the [site comparison](../resources/sites.md) for details.

Connecting an MCP is not required to use this prompt collection. Set up installs and account connections through the official procedure of the tool you use. Do not write keys or tokens into chat or the repository. You can also work by directly supplying material you obtained legitimately.
