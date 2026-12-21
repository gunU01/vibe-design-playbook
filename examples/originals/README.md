# Advanced originals: screen first

These are upstream examples selected for specific behavior. Open the screen first, then read the exact upstream code, then decide what is worth using. This directory is separate from the playbook's synthetic interaction tests.

| Try the live screen | Exact upstream code | Look for | What was tested |
| --- | --- | --- | --- |
| [Kobra Command Menu](https://kobra.systems/components/command-menu). Click **Open command menu**; type a query and open a nested command. | [Official registry JSON](https://kobra.systems/r/command-menu.json) supplies the component, filter and CSS rules. The interactive page also has TSX and CSS tabs. | The result panel changes height as the result set changes; a nested level doesn't feel like opening a new screen. Study search, empty state and dismissal together. | Built the public registry code without editing it, with a small local host for theme and icon wiring. Tested Ctrl+K, empty results, nested navigation, Escape and 390px layout. |
| [Konva Select and Transform](https://konvajs.org/docs/select_and_transform/Basic_demo.html). Pick **Vanilla**, **React** or **Vue**, then select two shapes, drag, resize or rotate. | [Canonical docs source at a pinned commit](https://github.com/konvajs/site/blob/0f363d58aec583ef13f6b0339d5660f75b7e32d4/content/docs/select_and_transform/01_Basic_demo.mdx) contains the three versions. | Separate the selection rectangle from the transform handles. Test single selection, modifier selection and drag-to-select rather than copying the demo's colors. | Built and ran all three variants. Verified modifier and marquee selection, clear, drag, resize and rotate in Chromium. |
| [BoardUI Calendar](https://www.boardui.com/components/calendar). In **Preview**, switch months and open a sample event. | The provider's **Pro** license unlocks the component's full source. [License](https://www.boardui.com/license). | The grid keeps short event rows; a selected event opens details without turning the entire grid into an event editor. | Official preview only: month switch and event details. The source was not obtained or built locally. |
| [affectUI Approval Card](https://www.affectui.com/components/approval-card). Inspect the requested action and decision controls. | Public usage snippet and props are on the provider's page; full source is **Pro**. | Review useful action context and the pending, approved and denied states separately. Visual approval is not permission enforcement on the server. | Official preview only. Decision controls were disabled in the public view. No local source or interaction pass. |

## Find an existing local copy before opening links

`python3 scripts/find_local_source.py --query "command menu search"` returns up to four candidate paths in the local archive if present. Then use `--read <relative path> --needle <literal>` to read at most 40 lines by default. This is for agents to run on the machine holding the archive. It does not call the web, install a package, or read an entire checkout into the conversation. No cache on another machine is not a reason to pretend the file exists there.

## Get the exact public source for a local review

The maintainer or its agent can request the public Kobra registry and pinned Konva documentation in one operation:

```sh
python3 scripts/fetch_original_examples.py
```

This read-only fetch creates a fresh private temporary directory **outside the checkout**. It saves the original registry JSON, component and filter files, and the original Konva MDX plus its Vanilla/React/Vue code blocks. It writes origin URLs and SHA-256 fingerprints alongside them. It does not install dependencies, invoke setup commands, publish files, or write source to Git. A changed or incomplete upstream response is reported, not treated as the previously tested code.

The Kobra license does not allow re-publishing source as a component collection. Konva's package is MIT, but an explicit redistribution license was not found for the source in the separate docs repository. Do not mistake the package license for a grant over the documentation examples. Leave those files out of the public playbook. The two Pro examples are not fetched by this script. Fetching a public copy does not change its license.

For small techniques or regressions, see [the existing snippets](../code/README.md), [approval fixture](../fixtures/agent-approval/README.md), and [purpose-first fixture](../fixtures/purpose-first/README.md). They are testing and teaching aids, not examples of finished design craft.
