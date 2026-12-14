# Editing the redesigned pages in the 123-reg editor

## Changing text styles now sticks
Before, the design CSS overruled your changes, so a new font, size or colour snapped back. Now:

- **Text toolbar:** select words and change the font, size, colour or alignment. It stays.
- **Design panel:** select a text block and change its font, size or colour in the panel on the left. That stays too.
- **Untouched text** keeps the site design (Inter, the green and gold colours, the sizes).

To put a block back to the design: select its text and use **Clear formatting**. For design-panel changes, reset that block's style in the panel.

**Kept locked on purpose:** the site-wide **header, footer and shop bar**. Stray formatting there (for example, a half-orange "Sunderland" in the footer brand) won't show, so they always look right. Edit their words as normal; to restyle them, ask for a CSS change.

**Already showing as a result:**
- Home page hero: the lead lines were set to **bold** in the editor, so they now show bold.
- About us: "From bare ground to growing" was set to normal weight, so it now shows lighter than the other headings.

Use **Clear formatting** on either if that wasn't intended.

## Changing spacing (padding and margins) now sticks
Select a row, column or block and change its spacing in the Design panel. It stays, on each device you set it for.

- **Blocks and columns:** all four sides follow what you set.
- **Rows (whole sections):** the **top and bottom** follow what you set. The **left and right** stay with the design, because they adapt to the screen width. When you change one value, the editor saves all four sides measured at its own width (e.g. 998.5px), which would squash a row on real screens.
- To go back to the design spacing, reset that item's spacing in the Design panel.

**Already showing as a result (Home page):**
- the gallery heading row: 16px above, 3px below;
- the gallery cards row: 26px below;
- "Groups anyone can join": 50px above, with 112px padding top and bottom;
- the hero: 104px below on tablet.

Change or reset these if they weren't intended.

## Adding items
- **List sections** (icon tiles, ticks, labels, "What you'll learn" cards): copy a text block or a card inside the section and it joins the grid.
- **Rows of cards** (group cards, photo pairs, quotes, "Why families choose us"…): add or duplicate a column. On desktop the row shares the width between all the columns, so a 4th card sits beside the other three rather than dropping to a new line. Tablet and phone layouts wrap as before.

## The site's scripts don't run inside the editor
The menu bar, the shop's Account link, the map panel, the growing plant and so on are added by `site.js` when someone views the page. They used to run inside the editor too, and the editor could save them into the page. That's what broke the shop bar. They now switch off in the editor (preview and the live site are unaffected), so the editor shows your plain content and saves only that.
