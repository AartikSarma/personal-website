# Style: aartiksarma.com and the Substack

One look for the personal site and the blog. It is kept apart from the lab site and from UCSF's brand: no UCSF blues, teal or fonts.

## Type
- Headings and titles: **Lora**, semibold (600).
- Body text: **Spectral**, regular (400) and italic.
- Both are free Google Fonts that Substack offers in its theme editor.

## Colour
| Use | Light | Dark (site only) |
| --- | --- | --- |
| Background (warm off-white, kept from the Substack) | `#F4F0E7` | `#17141A` |
| Text | `#1E1B1F` | `#ECE7EE` |
| Secondary text | `#68626C` | `#A79FAB` |
| Accent: links, buttons | `#7A2F68` (plum) | `#B990B0` (dusty mauve) |

Use the accent sparingly, for links and the subscribe button. Plum on the background is 7.6:1, and white text on plum buttons is 8.6:1. Both pass WCAG AA.

## Mark
- A white serif "A" on a plum square. Files: `favicon.svg`, `apple-touch-icon.png` and `brand/substack-logo-512.png`.
- No wordmark. Write the name in Lora instead.
- `brand/make-icons.py` rebuilds the icons.

## Substack settings
In Substack, open Settings, then Website, then the theme editor.
- **Colours:** keep the background at `#F4F0E7`. Change the accent from blue (`#2B65A0`) to `#7A2F68`. Set Header, Footer and Welcome to `#F4F0E7` where the theme shows them.
- **Fonts:** replace the slab serif. Headings and post titles: Lora. Body (Editorial): Spectral. Navigation: Spectral. If Spectral isn't offered for body text in your theme, use Lora.
- **Logo:** upload `brand/substack-logo-512.png` in place of the Golden Gate photo, so both sites share one mark. Leave the wordmark empty.
- **Buttons:** solid, with little rounding.
