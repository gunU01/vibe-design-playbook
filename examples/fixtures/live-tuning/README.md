# Live tuning fixture

Open [index.html](index.html) locally in a browser. No package installation, API key, server or external request is required.

1. Change card padding, content gap, body line height, radius, accent hue or transition duration. The preview updates while the exported tokens remain unchanged.
2. Use **Compare with baseline** to view the original with the same card content. Switch back to keep adjusting the draft.
3. **Save draft preset** and later **Load into draft**. Saving a preset does not apply it. The named preset persists in browser storage when available.
4. **Apply draft** updates the shown token export. **Reset draft** resets the draft only, leaving the last applied export unchanged.

This is an isolated fixture; it does not write files or modify a production app. The example tests preview and state separation in a 2D card; the 3D suggestions in [the guide](../../../guides/live-tuning.md) are not a tested 3D scene or a WebGPU performance claim.
