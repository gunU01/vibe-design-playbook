# Advanced originals: screen first

Start with the local implementation. The links below are for a person to try the interactive screen, not for an agent to verify sources on routine tasks.

| Try the screen | Local code path | What to study |
| --- | --- | --- |
| [Kobra Command Menu](https://kobra.systems/components/command-menu) | `curated/kobra-free/command-menu/source/components/ui/command-menu.tsx` and the nearby filter | Search, empty results, level changes, and Escape. Tested nested commands and 390px layout. |
| [Konva Select and Transform](https://konvajs.org/docs/select_and_transform/Basic_demo.html) | `curated/konva-transformer/` (Vanilla, React, Vue) | Select one or many shapes, drag, resize, rotate. All three versions were tested. |
| [BoardUI Calendar](https://www.boardui.com/components/calendar) | Full calendar component is Pro; free date components are in the BoardUI folder | Month change, dense dates, and event detail. Official preview only for the Pro component. |
| [affectUI Approval Card](https://www.affectui.com/components/approval-card) | Approval Card is Pro; free components are in the affectUI folder | Action context and decision states. Its public preview did not enable the decision buttons. |

## Read one local implementation

`python3 scripts/find_local_source.py --query "command menu search"` returns up to four paths. Use `--read <relative path> --needle <literal>` to read only the relevant lines. An agent with a suitable local match should not open any web pages. Check the selected item's local license before reusing code, not as a separate browsing pass.

## Get the exact public source for a local review

The maintainer or its agent can request the public Kobra registry and pinned Konva documentation in one operation:

```sh
python3 scripts/fetch_original_examples.py
```

This read-only fetch creates a fresh private temporary directory **outside the checkout**. It saves the original registry JSON, component and filter files, and the original Konva MDX plus its Vanilla/React/Vue code blocks. It writes origin URLs and SHA-256 fingerprints alongside them. It does not install dependencies, invoke setup commands, publish files, or write source to Git. A changed or incomplete upstream response is reported, not treated as the previously tested code.

The Kobra license does not allow re-publishing source as a component collection. Konva's package is MIT, but an explicit redistribution license was not found for the source in the separate docs repository. Do not mistake the package license for a grant over the documentation examples. Leave those files out of the public playbook. The two Pro examples are not fetched by this script. Fetching a public copy does not change its license.

For small techniques or regressions, see [the existing snippets](../code/README.md), [approval fixture](../fixtures/agent-approval/README.md), and [purpose-first fixture](../fixtures/purpose-first/README.md). They are testing and teaching aids, not examples of finished design craft.
