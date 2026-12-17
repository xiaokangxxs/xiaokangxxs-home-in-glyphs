<p align="right"><a href="README.md">简体中文</a> · <strong>English</strong></p>

# Home in Glyphs · 家在字里

<p align="center"><a href="examples/README.en.md"><img src="assets/atlas/cover.jpg" width="100%" alt="Home in Glyphs: ten Chinese surnames, built from the roofs, stone paths and courtyards of ten hometowns."></a></p>

**Give it a Chinese surname and a hometown. Read the name from afar; look closer for one small moment.**

Roofs, stone paths and walls form the strokes. Courtyards and waterways fill the spaces between them. In the Tang County miniature, a few jujubes have rolled onto the steps outside a blue door. The close-up on the right is cut from the picture on the left, not generated separately.

[Open the ten-piece collection](examples/README.en.md) · [Quick start (Chinese)](docs/quick-start.md) · [Get the skill](SKILL.en.md) · [Prompt playbook (Chinese)](references/prompt-playbook.md) · [Download the repository ZIP](https://github.com/xiaokangxxs/xiaokangxxs-home-in-glyphs/archive/refs/heads/main.zip)

<p align="center"><a href="assets/atlas/01-pair.jpg"><img src="assets/atlas/01-pair.jpg" width="760" alt="Kang, Tang County: the complete character 康 in stone beside a crop of its blue door and fallen jujubes."></a></p>

<p align="center"><a href="assets/atlas/01-source.jpg">Text-free original</a> · <a href="assets/atlas/01-detail.jpg">Blue door and steps</a> · <a href="examples/README.en.md#specimen-01">Notes and regional reference</a></p>

## Ten hometowns

| What to look for | In the collection |
| :--- | :--- |
| **Negative space.** Two red-brick courts form 吕 in Quanzhou; four enclosed courts keep 田 legible in Huizhou. | [Lü · Quanzhou](examples/README.en.md#specimen-03) · [Tian · Huizhou](examples/README.en.md#specimen-04) |
| **The gap between characters.** Ji’an’s 欧阳 stays two distinct structures rather than merging into one new shape. | [Ouyang · Ji’an](examples/README.en.md#specimen-05) |
| **Strokes you could step into.** A landing in Suzhou, a place to sit with tea in Chengdu, and a colored-glass window set into the arcade in Guangzhou. | [Jiang · Suzhou](examples/README.en.md#specimen-06) · [Li · Chengdu](examples/README.en.md#specimen-09) · [He · Guangzhou](examples/README.en.md#specimen-10) |

[All ten: originals, overview cards, exact crops, comparison plates, and regional references](examples/README.en.md)

## Make your own

Load the [Agent Skill](SKILL.md) in an assistant that can generate and inspect images. If the host has no skill importer, paste the [skill instructions](SKILL.en.md) and give it a single brief:

```text
My surname is 康; my hometown is Tang County, Hebei.
Build a miniature I can read as 康, and crop one small scene from the same image.
Please keep the text-free original.
```

1. **Read the character first.** Start from an accurate outline, including the smallest hook and the space between characters. If the character fails at 240 px wide without a label, fix the structure first.
2. **Make the place visible.** Pick a regionally grounded material or object with a public reference. Different hometowns should not look like the same tray with different scenery.
3. **Find one detail.** Freeze the original, crop it and typeset afterward. Every case gives you the crop coordinates.

No face, full name, house number, or private address is required. These are fictional AI-generated miniatures, not photographs of physical models, records of real homes, or explanations of surname origins. [V4 design notes (Chinese)](docs/making-v4.md) · [Production playbook (Chinese)](references/prompt-playbook.md) · [Crop manifest](examples/atlas.json)

## Verification and maintenance

The collection contains 10 text-free originals (1086 × 1448 px), 20 individual cards (1200 × 1600 px) and 10 comparison plates (1344 × 912 px). Browsing needs no installation. Re-typeset published art offline with Python, Pillow and licensed Chinese fonts, without a generation API:

```bash
python3 scripts/compose_collection.py --help
python3 scripts/verify_atlas.py
```

The verifier checks JPEG decoding, dimensions, crop bounds and SHA-256. Character legibility, believable contacts and source claims still need a visual/editorial review. [Earlier editions](examples/README.en.md#archive) · [Contributing (Chinese)](CONTRIBUTING.md) · [Changelog (Chinese)](CHANGELOG.md)

## Star History

<a href="https://www.star-history.com/?repos=xiaokangxxs%2Fxiaokangxxs-home-in-glyphs&amp;type=date&amp;legend=top-left">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=xiaokangxxs/xiaokangxxs-home-in-glyphs&amp;type=date&amp;legend=top-left&amp;theme=dark">
    <img src="https://api.star-history.com/chart?repos=xiaokangxxs/xiaokangxxs-home-in-glyphs&amp;type=date&amp;legend=top-left" alt="Star History chart for Home in Glyphs">
  </picture>
</a>

This chart uses GitHub star data and may be cached by Star History. [View stargazers on GitHub](https://github.com/xiaokangxxs/xiaokangxxs-home-in-glyphs/stargazers).
