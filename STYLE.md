# Style: aartiksarma.com and the Substack

One look for the personal site and the blog. It is kept apart from the lab site and from UCSF's brand: no UCSF blues, teal or fonts.

## Type
- Headings and titles: **Lora**, semibold (600).
- Body text: **Spectral**, regular (400) and italic.
- Both are free Google Fonts that Substack offers in its theme editor.

## Colour
| Use | Light | Dark (site only) |
| --- | --- | --- |
| Background | `#FFFFFF` | `#17141A` |
| Text | `#1E1B1F` | `#ECE7EE` |
| Secondary text | `#68626C` | `#A79FAB` |
| Accent: links, buttons | `#7A2F68` (plum) | `#D7A1C8` |

Use the accent sparingly, for links and the subscribe button. White text on the plum passes WCAG AA (8.6:1).

## Mark
- A white serif "A" on a plum square. Files: `favicon.svg`, `apple-touch-icon.png` and `brand/substack-logo-512.png`.
- No wordmark. Write the name in Lora instead.
- `brand/make-icons.py` rebuilds the icons.

## Substack settings
In Substack, open Settings, then Website, then the theme editor.
- **Colours:** Background `#FFFFFF`. Accent `#7A2F68`. Set Header, Footer and Welcome to `#FFFFFF` where the theme shows them.
- **Fonts:** Headings and post titles: Lora. Body (Editorial): Spectral. Navigation: Spectral. If Spectral isn't offered for body text in your theme, use Lora.
- **Logo:** upload `brand/substack-logo-512.png`. Leave the wordmark empty.
- **Buttons:** solid, with little rounding.
