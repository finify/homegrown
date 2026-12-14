# Picture gallery section (drop into any page)

## Easiest: the editor's own Photo Gallery widget
Drag a **Photo Gallery** widget into any page (except the Gallery page) and it automatically takes this design:
- cards with the photo, title, description and a "→" link;
- sliding sideways with arrows (3 in view on desktop, 2 on tablet, swipe on phones);
- the full-size viewer with a close button.

To add photos, click the gallery and choose **Add images**; you can pick several at once. In each image's settings:
- **Title** and **Description** become the card's text;
- the **Button** with a link becomes the card's "→" link (a button with no link isn't shown).

Text always shows (not only on hover). Photos without any text (or with it hidden) show as picture-only cards, with no empty space below; a button with no link or words is left out.

The **Gallery page** keeps its own photo grid, and the What's On workshop list keeps its own cards: the design is chosen by the page. Styles: `after/photo-gallery-cards.css`; the slider and arrows are in `site.js`.

## The column version (below)

An editable gallery of picture cards: photo, title, caption and an optional link. It matches the site design, slides sideways on phones, and opens each photo full size with a close button.

## Add it to a page
1. Open the page in **Developer Mode** (page HTML).
2. Paste `after/gallery-section.html` where you want it: between two rows, inside the page's outer `<div class="… dmRespRowsWrapper …">`. It's two rows: an optional heading ("Gallery / Life at Home Grown"), then the cards.
3. Save. Nothing to link: the styles are in the site's stylesheets, and the full-size viewer is in `site.js`.

**To drag it into other pages:** in the editor, select the section and **save it as a custom section** (do the same for the heading row if you want it). Then drag it in from your saved sections on any page. It works on redesigned pages and on ones that haven't been redesigned.

## Edit it in the editor
- **Photo:** click it, then Replace. Add a short description of the photo (alt text) for screen readers.
- **Title, caption and link:** click and type. Change the link's address in the editor's link settings.
  - To remove a link, delete that text. The card then ends after the caption.
- **More pictures:** duplicate a card's column, or copy one into the row, then change it. Remove one by deleting its column.
- **Heading:** edit or delete the heading row. If you delete it, the cards keep their own space above.

## How it behaves
- **It slides sideways at every size**, however many cards you add:
  - **Desktop:** 3 in view. Round green arrow buttons move one card at a time; you can also use a trackpad or Shift + mouse wheel. An arrow hides at either end, and both hide if all the cards fit.
  - **Tablet:** 2 in view, with the same arrows; you can also swipe.
  - **Phones:** one card with the next peeking in; swipe (no arrows).
- **Selecting a photo:** it opens full size with its title and caption, "2 of 7", arrows and swipe between photos. Close it with **X**, **Esc** or a tap outside.
- **In the editor** the cards show in a grid (3 across), with no arrows, so every card can be reached and edited. The site's scripts don't run in the editor, so it doesn't save anything they add to the page. Use **Preview** to see the slider and arrows.
- **A photo linked to a page** in the editor goes to that page instead (and its "expand" mark is hidden).
- **Several galleries on one page** each open their own set of photos.

## The sample cards
Six cards using the site's own photos, each linking to a real page:
- Day opportunities
- Fruit and vegetables group
- Beekeeping group
- Day opportunities (the workshop)
- What's on (wreaths)
- Shop

Change or delete them as you like.

## Tested
On the live preview, placed on the Day opportunities page and on the Privacy policy page (not redesigned), at desktop and phone sizes:
- the layout and no sideways scrolling;
- the slider and its arrows (desktop and tablet);
- the full-size viewer: title and caption, "2 of 7", and Esc closing it;
- a real swipe on the phone moving the cards.
