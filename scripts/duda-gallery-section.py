"""Generates duda/gallery-section/after/gallery-section.html: a reusable, editable picture gallery section.

Two rows: an optional heading row and the gallery row. Paste them into any page (Developer Mode), then
save them as a custom section to drag into other pages. Styles: duda/gallery-section/after/gallery-section.css
(built into every stylesheet the pages load). Run: python3 scripts/duda-gallery-section.py
"""
import glob, pathlib, random, re

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / 'duda/gallery-section/after/gallery-section.html'
taken = set()
for f in glob.glob(str(ROOT / 'duda/**/*.html'), recursive=True):
    if pathlib.Path(f) != OUT:
        taken |= set(re.findall(r'\b1\d{9}\b', open(f).read()))
random.seed(42_2026)

def nid():
    while True:
        n = str(random.randint(1000000000, 1999999999))
        if n not in taken:
            taken.add(n); return n

def text(cls, inner, tag='div'):
    return (f'<{tag} class="dmNewParagraph {cls}" data-element-type="paragraph" dmle_widget="paragraph" '
            f'data-uialign="left" data-version="5" id="{nid()}" style="transition:opacity 1s ease-in-out;">\n{inner}\n</{tag}>')

def image(cls, src, alt):
    return (f'<div class="imageWidget align-center {cls}" editablewidget="true" data-element-type="image" '
            f'dmle_widget="image" data-widget-type="image" id="{nid()}">\n <a id="{nid()}">\n'
            f'  <img src="{src}" alt="{alt}" id="{nid()}" class="" data-dm-image-path="{src}"/>\n </a>\n</div>')

def col(classes, extra, *w):
    return (f' <div class="dmRespCol {classes} {extra}" id="{nid()}">\n  <!-- *** INSERT YOUR HTML BELOW *** -->\n' + '\n'.join(w) + '\n </div>')

def row(extra, *cols):
    return (f'<div class="dmRespRow {extra}" id="{nid()}">\n <div class="dmRespColsWrapper" id="{nid()}">\n' + '\n'.join(cols) + '\n </div>\n</div>')

C = 'https://irp.cdn-website.com/0432dc74/dms3rep/multi/'
ITEMS = [
    ('IMG_5888-36cbe15a.jpeg', 'A young man watering rows of young plants with a hose in the polytunnel.', 'In the nursery', 'Potting, watering and caring for bedding and perennials in the polytunnels.', '/day-opportunities', 'Day opportunities'),
    ('20220831_095855.jpg', 'Crates of freshly picked squash, peppers, chard and a pumpkin laid out along a path, with two growers behind.', 'Growing food', 'Fruit and vegetables from our raised beds and polytunnels.', '/fruit-vegetables-group', 'Fruit and vegetables group'),
    ('293257885_1131507570902878_3452411455125337265_n.jpg', 'Two people in beekeeping suits inspecting a frame of honeycomb.', 'With the bees', 'Learning to care for honeybees, every Monday.', '/beekeeping-group', 'Beekeeping group'),
    ('IMG_3377.png', 'Two men in the workshop with a wooden bird table they have built, one holding a drill.', 'In the workshop', 'Woodworking and construction.', '/day-opportunities', 'Find out more'),
    ('IMG_20211125_143711_2CS.jpg', 'Five members of the garden group smiling in the greenhouse, each holding a Christmas wreath they have made.', 'Christmas wreaths', 'Wreath-making in the greenhouse.', '/whats-on', 'What’s on'),
    ('IMG_20210523_091218.jpg', 'The open doorway of the Home Grown shop, with pots, gifts and a small dog sitting inside.', 'The garden centre', 'Plants, pots and gifts, grown and chosen here.', '/store', 'Visit the shop'),
]
head = row('shg-gal-head',
    col('large-7 medium-12 small-12', 'shg-gal-head__title',
        text('shg-gal__eyebrow', 'Gallery'),
        text('shg-gal__h2', 'Life at Home Grown', 'h2')),
    col('large-5 medium-12 small-12', 'shg-gal-head__lead',
        text('shg-gal__lead', 'Select a photo to see it full size.')))
items = [col('large-4 medium-4 small-12', 'shg-gal__item',
             image('shg-gal__img', C + f, alt),
             text('shg-gal__title', t, 'h3'),
             text('shg-gal__caption', cap),
             text('shg-gal__link', f'<a href="{href}">{label}</a>')) for f, alt, t, cap, href, label in ITEMS]
gallery = row('shg-gal shg-lightbox', *items)

html = f'''<!--
  SUNDERLAND HOME GROWN REDESIGN: PICTURE GALLERY SECTION (reusable, any page)
  Two rows: a heading row (optional) and the gallery row. Paste them into any page in Developer Mode,
  inside the page's outer <div class="... dmRespRowsWrapper ..."> where you want them.
  Then save them as a custom section in the editor to drag into other pages. Styles are in the
  site's stylesheets, already linked, so there's nothing else to add.

  Each card is one column: a photo, a title, a caption and an optional link.
  - More pictures: duplicate a card's column (or copy one into the row), then change its photo and words.
  - Remove the link: delete that card's link text. Change it: edit the link in the editor.
  - Desktop: the cards share the width. Phones: they slide sideways.
  - Selecting a photo opens it full size with its title and caption (close with X, Esc or a tap outside).
  - Link a photo to a page in the editor and it goes there instead of opening full size.
-->
{head}
{gallery}
'''
OUT.write_text(html)
ids = re.findall(r'\bid="(\d+)"', html)
print(f'{OUT.name}: {len(ids)} ids, unique={len(ids) == len(set(ids))}')
