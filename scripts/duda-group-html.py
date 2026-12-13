"""Generates the group pages (Beekeeping, Garden) from one template, and their shared CSS.

  duda/beekeeping/after/beekeeping-group.html
  duda/garden-group/after/garden-group.html
  duda/fruit-veg-group/after/fruit-vegetables-group.html
  duda/groups/group.css (built into base.css)

Words come from each old page; nothing new is promised. Run: python3 scripts/duda-group-html.py
"""
import glob, pathlib, random, re, urllib.parse

ROOT = pathlib.Path(__file__).resolve().parent.parent
C = 'https://irp.cdn-website.com/0432dc74/dms3rep/multi/'
FULL = 'large-12 medium-12 small-12'
OUTS = [ROOT / 'duda/beekeeping/after/beekeeping-group.html', ROOT / 'duda/garden-group/after/garden-group.html', ROOT / 'duda/fruit-veg-group/after/fruit-vegetables-group.html']
taken = set()
for f in glob.glob(str(ROOT / 'duda/**/*.html'), recursive=True):
    if pathlib.Path(f) not in OUTS:
        taken |= set(re.findall(r'\b1\d{9}\b', open(f).read()))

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

def ul(items):
    return '<ul>' + ''.join(f'<li>{i}</li>' for i in items) + '</ul>'

ALL_GROUPS = {
    'bee': ('20220711_134446.jpg', 'Beekeepers in protective suits lifting a frame covered in bees from a hive.', 'Beekeeping group', '/beekeeping-group'),
    'garden': ('IMG_20210623_141906.jpg', 'The garden centre full of flowering plants beside the shop building.', 'Garden group', '/garden-group'),
    'veg': ('20220617_112022.jpg', 'Rows of onions growing in a raised bed.', 'Fruit and vegetables group', '/fruit-vegetables-group'),
    # /history-group doesn't exist yet, so this goes to What's On, where the group is listed
    'history': ('Thompson-Park-pic-6a2d07eb.jpg', 'An old black and white photograph of Thompson Park’s gardens and paths.', 'Local history group', '/whats-on'),
}

PAGES = [
  dict(gid='bee', out=OUTS[0], seed=1300, slug='/beekeeping-group', name='BEEKEEPING GROUP',
       title='Beekeeping group', lead='Join our beekeeping group every Monday at 1pm.',
       chips=['Every Monday, 1pm', 'Protective equipment provided', 'Recommended for ages 16 and over'],
       hero=('293257885_1131507570902878_3452411455125337265_n.jpg', 'Two people in beekeeping suits inspecting a frame of honeycomb.'),
       about_h='Learn to care for honeybees',
       about=['Our informal beekeeping group aims to give anyone interested in taking up beekeeping the fundamental knowledge and practical skills needed for honeybee care.',
              'The group is ideal if you’d like to establish a hive of your own, or simply want to learn more about keeping bees.'],
       learn=[('hive', 'The fundamental knowledge and practical skills for honeybee care'), ('colony', 'How honeybee colonies work'),
              ('cycle', 'The life cycle of a colony'), ('behaviour', 'How to interpret honeybee behaviour')],
       photos=[('20220711_134446.jpg', 'Beekeepers in protective suits lifting a frame covered in bees from a hive.'),
               ('20220711_134724_002.jpg', 'A beekeeper holding up a honeycomb frame beside an open hive, with a smoker in hand.')],
       feature=None,
       info=['We meet every Monday at 1pm.', 'Beekeeping protective equipment is provided to all participants.', 'Recommended for those aged 16 and older.'],
       more=['history', 'veg', 'garden']),
  dict(gid='garden', out=OUTS[1], seed=1301, slug='/garden-group', name='GARDEN GROUP',
       title='Weekly garden group', lead='Join our weekly garden group every Wednesday at 1pm.',
       chips=['Every Wednesday, 1pm', 'Led by RHS Gold Medal winning gardener Gary Hillery'],
       hero=('IMG_20211125_143711_2CS.jpg', 'Five members of the garden group smiling in the greenhouse, each holding a Christmas wreath they have made.'),
       about_h='Do you know your herbaceous from your shrubs?',
       about=['The garden group demonstrates how to make the perfect border. The group is run by our RHS Gold Medal winning gardener, Gary Hillery.',
              'We work on our own extensive border as well as borders in Thompson Park.'],
       learn=[('border', 'What goes where in a border'), ('maintain', 'How to maintain the plants'),
              ('propagate', 'How to propagate them'), ('pests', 'How to identify pests, diseases and disorders')],
       photos=[('IMG-20220606-WA0001.jpg', 'A planted border of foliage and flowering perennials along a brick wall.'),
               ('20220614_080957-7f8a8c26.jpg', 'A hand holding a young plant out of its pot, showing a healthy mass of roots.')],
       feature=('The changing seasons', ['Each season has a palette of different colours to offer, with winter offering an abundance of colour and choice in the garden.',
                'A colour for every month is one of the main aims of the group, as well as adding not just sights to the garden, but smells and sounds too, for a complete sensory experience.']),
       info=['We meet every Wednesday at 1pm.', 'Run by our RHS Gold Medal winning gardener, Gary Hillery.', 'We work on our own border and on borders in Thompson Park.'],
       more=['history', 'bee', 'veg']),
  dict(gid='veg', out=OUTS[2], seed=1302, slug='/fruit-vegetables-group', name='FRUIT AND VEGETABLES GROUP',
       title='Fruit and vegetables group', lead='Learn to grow your own fruit and vegetables, every Monday from 10am to 12 noon.',
       chips=['Mondays, 10am to 12 noon', 'Beginners and seasoned gardeners welcome', 'Wear stout footwear and gloves'],
       hero=('20230522_115601--281-29-11c20b21-297c9d0e-5a74a4e1.jpg', 'Someone working among young tomato plants tied to tall canes in a polytunnel, with hanging baskets overhead.'),
       about_h='“I can do that.”',
       about=['Our thriving gardening group meets every Monday at 10am with one mission: to provide fresh, healthy, natural produce. It’s a wonderful opportunity to gain the knowledge and skills to grow your own fruit and vegetables.',
              'Our purpose is simple yet powerful: we want everyone to leave the group with the confidence and belief that “I can do that.” Whether you’re a seasoned gardener or just starting, our sessions are designed to give you the expertise to nurture your own garden.'],
       learn=[('maintain', 'Propagating fruit and vegetables'), ('succession', 'Succession planting for continuous harvests'),
              ('pests', 'Effective pest and disease control'), ('water', 'Proper feeding and watering'), ('propagate', 'Pruning, to keep plants healthy and productive')],
       photos=[('20230522_113141-8d0bb07d-e5602a81-f6f71114.jpg', 'Five members of the group standing by a raised bed, one watering the young plants with a hose.'),
               ('20220831_095855.jpg', 'Crates of freshly picked squash, peppers, chard and a pumpkin laid out along a path, with two growers behind.')],
       feature=('Giving back', ['Our gardening group believes in giving back to the community. Some of the produce we grow is shared with the people who volunteer at Sunderland Home Grown CIC.',
                'The rest is donated to support Sunderland Soup Kitchen, spreading the goodness of home-grown food to those in need.']),
       info=['We meet every Monday, 10am to 12 noon.', 'Wear stout footwear and gloves: we’re not afraid to get our hands mucky, and gardening is hands-on!', 'Whether you’re a seasoned gardener or just starting, you’re welcome.'],
       more=['history', 'bee', 'garden']),
]

for pg in PAGES:
    random.seed(pg['seed'])
    hero = row('shg-grp__hero',
        col('large-7 medium-12 small-12', 'shg-grp__hero-text',
            text('shg-grp__eyebrow', 'Groups at Home Grown'),
            text('shg-grp__title', pg['title'], 'h1'),
            text('shg-grp__lead', pg['lead']),
            text('shg-grp__chips', ul(pg['chips'])),
            text('shg-grp__button', '<a href="/contact">Ask about joining</a>'),
            text('shg-grp__button shg-grp__button--quiet', '<a href="tel:+441915499444">Call 0191 549 9444</a>')),
        col('large-5 medium-12 small-12', 'shg-grp__hero-media',
            image('shg-grp__hero-img', C + pg['hero'][0], pg['hero'][1])))
    about = row('shg-grp__about',
        col('large-5 medium-12 small-12', 'shg-grp__about-title', text('shg-grp__h2', pg['about_h'], 'h2')),
        col('large-7 medium-12 small-12', 'shg-grp__about-text', *[text('shg-grp__body', t) for t in pg['about']]))
    learn_head = row('shg-grp__head', col(FULL, 'shg-grp__head-col', text('shg-grp__h2', 'What you’ll learn', 'h2')))
    learn_row = row('shg-grp__learn', col(FULL, 'shg-grp__learn-list', *[text(f'shg-grp__point shg-grp__point--{k}', t) for k, t in pg['learn']]))
    photos = row('shg-grp__photos shg-lightbox',
        *[col('large-6 medium-6 small-12', 'shg-grp__photo', image('shg-grp__img', C + f, a)) for f, a in pg['photos']])
    feature = ''
    if pg['feature']:
        h, paras = pg['feature']
        feature = row('shg-grp__feature',
            col('large-5 medium-12 small-12', 'shg-grp__feature-title', text('shg-grp__h2', h, 'h2')),
            col('large-7 medium-12 small-12', 'shg-grp__feature-text', *[text('shg-grp__body', t) for t in paras]))
    key = row('shg-grp__key',
        col('large-5 medium-12 small-12', 'shg-grp__key-title',
            text('shg-grp__eyebrow shg-grp__eyebrow--light', 'Key information'),
            text('shg-grp__h2', 'Before you come', 'h2')),
        col('large-7 medium-12 small-12', 'shg-grp__key-list', text('shg-grp__ticks', ul(pg['info']))))
    def group(k):
        img, alt, t, link = ALL_GROUPS[k]
        return col('large-4 medium-4 small-12', 'shg-grp__group',
            image('shg-grp__group-img', C + img, alt),
            text('shg-grp__group-title', t, 'h3'),
            text('shg-grp__group-link', f'<a href="{link}">Find out more</a>'))
    more_head = row('shg-grp__head', col(FULL, 'shg-grp__head-col', text('shg-grp__h2', 'Explore more groups', 'h2')))
    more = row('shg-grp__groups', *[group(k) for k in pg['more']])
    cta = row('shg-grp__cta',
        col('large-7 medium-12 small-12', 'shg-grp__cta-text',
            text('shg-grp__h2', 'Interested in joining?', 'h2'),
            text('shg-grp__lead-light', 'Get in touch and we’ll tell you how to come along.')),
        col('large-5 medium-12 small-12', 'shg-grp__cta-actions',
            text('shg-grp__button', '<a href="/contact">Get in touch</a>'),
            text('shg-grp__button shg-grp__button--light', '<a href="tel:+441915499444">Call 0191 549 9444</a>')))
    html = f'''<!-- *** ADD OR EDIT HTML INSIDE OF THE dmRespCol DIVS, SEE DOCUMENTATION FOR GUIDELINES *** -->
<!--
  Sunderland Home Grown redesign: {pg['name']} page ({pg['slug']})
  Replaces the whole page HTML. Styled by base.css (already linked site-wide).
  Every block is a normal Duda text or image widget. The photos open in the site's photo viewer.
-->
<div dm:templateorder="170" class="dmHomeRespTmpl mainBorder dmRespRowsWrapper dmFullRowRespTmpl shg-grp shg-grp--{pg['gid']}" id="1716942098">
{hero}
{about}
{learn_head}
{learn_row}
{photos}
{feature}
{key}
{more_head}
{more}
{cta}
</div>
'''
    html = html.replace('\n\n', '\n')
    pg['out'].parent.mkdir(parents=True, exist_ok=True)
    pg['out'].write_text(html)
    ids = re.findall(r'\bid="(\d+)"', html)
    print(f"{pg['out'].name}: {len(ids)} ids, unique={len(ids) == len(set(ids))}")

# ---------------- CSS ----------------
def svg(body):
    s = f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='black' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'>{body}</svg>"
    return 'url("data:image/svg+xml,' + urllib.parse.quote(s, safe="=/:' ") + '")'
ICONS = {
    'hive': '<path d="M6 4h12l2 4H4z"/><rect x="5" y="8" width="14" height="5" rx="1"/><rect x="5" y="13" width="14" height="7" rx="1"/><path d="M10 17h4"/>',
    'colony': '<path d="M12 2l4 2.3v4.6L12 11 8 8.9V4.3z"/><path d="M8 13l4 2.3v4.6L8 22l-4-2.1v-4.6z"/><path d="M16 13l4 2.3v4.6L16 22l-4-2.1v-4.6z"/>',
    'cycle': '<path d="M21 12a9 9 0 1 1-3-6.7"/><path d="M21 4v5h-5"/>',
    'behaviour': '<ellipse cx="12" cy="14" rx="5" ry="7"/><path d="M7.3 11.5h9.4M7.3 15.5h9.4M10 7.5 8 3M14 7.5 16 3"/>',
    'border': '<path d="M3 20h18"/><path d="M6 20v-6M12 20V9M18 20v-8"/><circle cx="6" cy="12" r="2"/><circle cx="12" cy="7" r="2"/><circle cx="18" cy="10" r="2"/>',
    'maintain': '<path d="M7 21h10M12 21v-9"/><path d="M12 12C12 8 9.5 6 5 6c0 4 2.5 6 7 6zM12 10c0-3.5 2-6 7-6 0 4-2.5 6-7 6z"/>',
    'propagate': '<circle cx="6" cy="6" r="3"/><circle cx="6" cy="18" r="3"/><path d="M20 4 8.12 15.88M14.47 14.48 20 20M8.12 8.12 12 12"/>',
    'pests': '<circle cx="11" cy="11" r="7"/><path d="m21 21-4.3-4.3"/><path d="M11 8v3l2 2"/>',
    'succession': '<rect x="3" y="4" width="18" height="18" rx="2"/><path d="M16 2v4M8 2v4M3 10h18"/><path d="M8 15h3l-1-1.5M16 15h-3l1 1.5"/>',
    'water': '<path d="M12 22a7 7 0 0 0 7-7c0-2-1-3.9-3-5.5s-3.5-4-4-6.5c-.5 2.5-2 4.9-4 6.5C6 11.1 5 13 5 15a7 7 0 0 0 7 7z"/>',
}
CHECK = svg('<path d="M20 6 9 17l-5-5"/>')
P = 'html #dm .shg-grp.shg-grp'
icons = '\n'.join(f'{P} .shg-grp__point--{k}::before {{ -webkit-mask-image: {svg(v)}; mask-image: {svg(v)}; }}' for k, v in ICONS.items())
css = f'''/* =====================================================================
   SUNDERLAND HOME GROWN REDESIGN: BEEKEEPING GROUP page (/beekeeping-group)
   Built into base.css. Page root: class shg-grp. Generated by scripts/duda-bee-html.py.
   ===================================================================== */
{P} {{ --shg-grp-pad: 40px; --shg-accent: #3DB82A; --shg-accent-pale: #E3F2DC; --shg-accent-ink: #2F7D32; background-color: var(--shg-ground) !important; border: 0 !important; box-shadow: none !important; color: var(--shg-ink); font-family: var(--shg-font) !important; text-align: left !important; padding-bottom: 112px !important; }}
{P} > .dmRespRow {{ width: auto !important; max-width: none !important; margin: 0 !important; padding: 0 max(var(--shg-grp-pad), calc((100% - 88rem) / 2 + var(--shg-grp-pad))) !important; text-align: left !important; background: transparent !important; background-image: none !important; }}
{P} > .dmRespRow::before {{ display: none !important; }}
{P} .dmRespColsWrapper {{ display: grid !important; width: 100% !important; max-width: none !important; margin: 0 !important; }}
{P} .dmRespCol {{ float: none !important; width: auto !important; max-width: none !important; min-height: 0 !important; padding: 0 !important; margin: 0 !important; }}
{P} .dmNewParagraph {{ margin: 0 !important; padding: 0 !important; width: auto !important; max-width: none !important; text-align: left !important; color: var(--shg-ink) !important; font-family: var(--shg-font) !important; font-size: 18px !important; font-weight: 400 !important; line-height: 1.6 !important; letter-spacing: 0 !important; text-transform: none !important; background: transparent !important; }}
{P} .dmNewParagraph * {{ color: inherit !important; font-family: inherit !important; font-size: inherit !important; font-weight: inherit !important; line-height: inherit !important; letter-spacing: inherit !important; text-transform: none !important; text-align: inherit !important; background: transparent !important; margin: 0 !important; padding: 0 !important; }}
{P} .dmNewParagraph :is(b, strong) {{ font-weight: 700 !important; }}
{P} .dmNewParagraph a {{ color: var(--shg-forest) !important; font-weight: 700 !important; text-decoration: underline !important; text-decoration-color: var(--shg-leaf) !important; text-decoration-thickness: 2px !important; text-underline-offset: 4px !important; }}
{P} a:focus-visible {{ outline: 3px solid var(--shg-forest) !important; outline-offset: 3px !important; border-radius: 4px; }}
{P} .dmRespCol > .dmNewParagraph + .dmNewParagraph {{ margin-top: 20px !important; }}
{P} .dmNewParagraph ul {{ list-style: none !important; }}
{P} .dmNewParagraph li {{ text-indent: 0 !important; }}
{P} .dmNewParagraph li::before {{ margin: 0 !important; }}

{P} .dmNewParagraph.shg-grp__eyebrow {{ display: inline-flex !important; align-items: center; gap: 10px; color: var(--shg-forest) !important; font-size: 16px !important; font-weight: 700 !important; }}
{P} .dmNewParagraph.shg-grp__eyebrow::before {{ content: ""; width: 12px; height: 12px; flex: none; background: var(--shg-accent); border-radius: 0 100% 0 100%; }}
{P} .dmNewParagraph.shg-grp__eyebrow--light {{ color: var(--shg-accent-pale) !important; }}
{P} .dmRespCol > .dmNewParagraph.shg-grp__eyebrow + .dmNewParagraph {{ margin-top: 14px !important; }}
{P} .dmNewParagraph.shg-grp__title {{ display: block !important; color: var(--shg-forest) !important; font-size: clamp(2.8rem, 6vw, 5.5rem) !important; font-weight: 800 !important; line-height: 1 !important; letter-spacing: -0.035em !important; }}
{P} .dmNewParagraph.shg-grp__h2 {{ display: block !important; color: var(--shg-forest) !important; font-size: clamp(2rem, 3.6vw, 3.25rem) !important; font-weight: 800 !important; line-height: 1.05 !important; letter-spacing: -0.025em !important; }}
{P} .dmNewParagraph.shg-grp__lead {{ max-width: 34ch !important; color: var(--shg-soft) !important; font-size: clamp(1.2rem, 1.8vw, 1.5rem) !important; line-height: 1.45 !important; }}
{P} .dmNewParagraph.shg-grp__lead-light {{ max-width: 40ch !important; color: rgba(255, 255, 255, 0.88) !important; font-size: clamp(1.05rem, 1.4vw, 1.25rem) !important; line-height: 1.5 !important; }}
{P} .dmNewParagraph.shg-grp__body {{ max-width: 60ch !important; color: var(--shg-soft) !important; font-size: 19px !important; }}

{P} .dmNewParagraph.shg-grp__button a {{ display: inline-flex !important; align-items: center; justify-content: center; min-height: 56px; padding: 0 28px !important; border-radius: var(--shg-leaf-corner) !important; background-color: var(--shg-gold) !important; color: var(--shg-forest) !important; font-size: 17px !important; text-decoration: none !important; transition: transform .18s ease, background-color .18s ease; }}
{P} .dmNewParagraph.shg-grp__button a:hover {{ background-color: var(--shg-gold-hover) !important; transform: translateY(-2px); }}
{P} .dmNewParagraph.shg-grp__button--quiet a {{ background-color: #fff !important; box-shadow: inset 0 0 0 2px var(--shg-forest); }}
{P} .dmNewParagraph.shg-grp__button--quiet a:hover {{ background-color: var(--shg-leaf-pale) !important; }}
{P} .dmNewParagraph.shg-grp__button--light a {{ background-color: transparent !important; color: #fff !important; box-shadow: inset 0 0 0 2px rgba(255, 255, 255, 0.75); }}

{P} .imageWidget {{ width: 100% !important; max-width: none !important; height: auto !important; margin: 0 !important; padding: 0 !important; }}
{P} .imageWidget :is(a, img) {{ display: block !important; width: 100% !important; }}
{P} .imageWidget img {{ height: auto !important; object-fit: cover; }}

/* Hero */
{P} > .shg-grp__hero {{ padding-top: 72px !important; }}
{P} .shg-grp__hero .dmRespColsWrapper {{ grid-template-columns: minmax(0, 7fr) minmax(0, 5fr); gap: 48px 64px; align-items: center; }}
{P} .dmRespCol.shg-grp__hero-text {{ display: flex !important; flex-wrap: wrap; align-items: center; gap: 0 12px; }}
{P} .shg-grp__hero-text > * {{ flex: 1 0 100%; }}
{P} .shg-grp__hero-text > .dmNewParagraph + .dmNewParagraph {{ margin-top: 24px !important; }}
{P} .shg-grp__hero-text > .dmNewParagraph.shg-grp__title {{ margin-top: 16px !important; }}
{P} .shg-grp__hero-text > .dmNewParagraph.shg-grp__button {{ flex: 0 0 auto; margin-top: 32px !important; }}
{P} .dmNewParagraph.shg-grp__chips ul {{ display: flex !important; flex-wrap: wrap; gap: 8px; }}
{P} .dmNewParagraph.shg-grp__chips li {{ display: inline-flex !important; align-items: center; gap: 8px; min-height: 40px; padding: 0 16px 0 12px !important; border-radius: 999px; background: var(--shg-accent-pale) !important; color: var(--shg-forest) !important; font-size: 15px !important; font-weight: 700 !important; }}
{P} .dmNewParagraph.shg-grp__chips li::before {{ content: ""; width: 18px; height: 18px; flex: none; background: var(--shg-accent-ink); -webkit-mask: {CHECK} center / contain no-repeat; mask: {CHECK} center / contain no-repeat; }}
{P} .shg-grp__hero-img img {{ aspect-ratio: 4 / 5; object-position: center 35%; border-radius: 3rem 0.5rem !important; }}

/* About */
{P} > .shg-grp__about {{ margin-top: 112px !important; }}
{P} .shg-grp__about .dmRespColsWrapper {{ grid-template-columns: minmax(0, 5fr) minmax(0, 7fr); gap: 24px 72px; align-items: start; }}

/* What you'll learn */
{P} > .shg-grp__head {{ margin-top: 112px !important; margin-bottom: 32px !important; }}
{P} .dmRespCol.shg-grp__learn-list {{ display: grid !important; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 16px; }}
{P} .shg-grp__learn-list > .dmNewParagraph + .dmNewParagraph {{ margin-top: 0 !important; }}
{P} .dmNewParagraph.shg-grp__point {{ position: relative; min-height: 180px; padding: 92px 24px 24px !important; border-radius: 1.75rem 0.375rem !important; background: #fff !important; box-shadow: 0 1px 2px rgba(23, 58, 34, 0.06), 0 14px 36px -26px rgba(23, 58, 34, 0.5); color: var(--shg-forest) !important; font-size: 18px !important; font-weight: 700 !important; line-height: 1.35 !important; }}
{P} .dmNewParagraph.shg-grp__point::after {{ content: ""; position: absolute; left: 24px; top: 24px; width: 52px; height: 52px; border-radius: 16px 4px; background: var(--shg-accent-pale); }}
{P} .dmNewParagraph.shg-grp__point::before {{ content: ""; position: absolute; z-index: 1; left: 24px; top: 24px; width: 52px; height: 52px; background: var(--shg-accent-ink); -webkit-mask-size: 28px; mask-size: 28px; -webkit-mask-repeat: no-repeat; mask-repeat: no-repeat; -webkit-mask-position: center; mask-position: center; }}
{icons}

/* Photos */
{P} > .shg-grp__photos {{ margin-top: 48px !important; }}
{P} .shg-grp__photos .dmRespColsWrapper {{ grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 16px; }}
{P} .shg-grp__img img {{ aspect-ratio: 4 / 3; border-radius: 1.75rem 0.375rem !important; }}

/* Key information (deep green band) */
{P} > .shg-grp__key {{ margin-top: 112px !important; }}
{P} .shg-grp__key .dmRespColsWrapper {{ grid-template-columns: minmax(0, 5fr) minmax(0, 7fr); gap: 32px 64px; align-items: center; padding: 64px !important; border-radius: 3rem 0.5rem !important; background: var(--shg-forest) !important; }}
{P} .shg-grp__key .dmNewParagraph.shg-grp__h2 {{ color: #fff !important; }}
{P} .dmNewParagraph.shg-grp__ticks ul {{ display: grid !important; gap: 16px; }}
{P} .dmNewParagraph.shg-grp__ticks li {{ display: flex !important; align-items: flex-start; gap: 14px; color: #fff !important; font-size: 19px !important; font-weight: 600 !important; line-height: 1.4 !important; }}
{P} .dmNewParagraph.shg-grp__ticks li::before {{ content: ""; width: 26px; height: 26px; flex: none; background: var(--shg-accent); -webkit-mask: {CHECK} center / contain no-repeat; mask: {CHECK} center / contain no-repeat; }}

/* Explore more groups */
{P} .shg-grp__groups .dmRespColsWrapper {{ grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 20px; }}
{P} .dmRespCol.shg-grp__group {{ display: flex !important; flex-direction: column; overflow: hidden !important; border-radius: 1.75rem 0.375rem !important; background: #fff !important; box-shadow: 0 1px 2px rgba(23, 58, 34, 0.06), 0 16px 40px -28px rgba(23, 58, 34, 0.55); }}
{P} .shg-grp__group-img img {{ aspect-ratio: 3 / 2; border-radius: 0 !important; }}
{P} .shg-grp__group > .dmNewParagraph {{ margin: 0 24px !important; }}
{P} .shg-grp__group > .dmNewParagraph.shg-grp__group-title {{ display: block !important; margin-top: 20px !important; color: var(--shg-forest) !important; font-size: 21px !important; font-weight: 700 !important; line-height: 1.25 !important; }}
{P} .shg-grp__group > .dmNewParagraph.shg-grp__group-link {{ margin-top: auto !important; padding: 14px 0 24px !important; font-size: 16px !important; }}

/* Closing panel */
{P} > .shg-grp__cta {{ margin-top: 112px !important; }}
{P} .shg-grp__cta .dmRespColsWrapper {{ grid-template-columns: minmax(0, 7fr) minmax(0, 5fr); gap: 32px 64px; align-items: center; padding: 64px !important; border-radius: 3rem 0.5rem !important; background: var(--shg-forest) !important; }}
{P} .shg-grp__cta .dmNewParagraph.shg-grp__h2 {{ color: #fff !important; }}
{P} .dmRespCol.shg-grp__cta-actions {{ display: flex !important; flex-wrap: wrap; gap: 12px; justify-content: flex-end; }}
{P} .shg-grp__cta-actions > .dmNewParagraph + .dmNewParagraph {{ margin-top: 0 !important; }}
{P} :is(.shg-grp__cta, .shg-grp__key) a:focus-visible {{ outline-color: var(--shg-gold) !important; }}

@media (prefers-reduced-motion: reduce) {{ {P} .dmNewParagraph.shg-grp__button a {{ transition: none; transform: none !important; }} }}

@media screen and (max-width: 1024px) {{
  {P} {{ --shg-grp-pad: 32px; padding-bottom: 88px !important; }}
  {P} :is(.shg-grp__hero, .shg-grp__about, .shg-grp__key, .shg-grp__cta) .dmRespColsWrapper {{ grid-template-columns: minmax(0, 1fr); }}
  {P} > .shg-grp__hero {{ padding-top: 48px !important; }}
  {P} .shg-grp__hero-img img {{ aspect-ratio: 16 / 10; border-radius: 2.5rem 0.5rem !important; }}
  {P} .dmRespCol.shg-grp__learn-list {{ grid-template-columns: repeat(2, minmax(0, 1fr)); }}
  {P} :is(> .shg-grp__about, > .shg-grp__head, > .shg-grp__key, > .shg-grp__cta) {{ margin-top: 88px !important; }}
  {P} :is(.shg-grp__key, .shg-grp__cta) .dmRespColsWrapper {{ padding: 48px !important; }}
  {P} .dmRespCol.shg-grp__cta-actions {{ justify-content: flex-start; }}
}}
@media screen and (max-width: 767px) {{
  {P} {{ --shg-grp-pad: 16px; padding-bottom: 64px !important; }}
  {P} > .shg-grp__hero {{ padding-top: 32px !important; }}
  {P} .dmNewParagraph.shg-grp__title {{ font-size: 46px !important; }}
  {P} .shg-grp__hero-text > .dmNewParagraph.shg-grp__button {{ flex: 1 0 100%; margin-top: 12px !important; }}
  {P} .shg-grp__hero-text > .dmNewParagraph.shg-grp__button:not(.shg-grp__button--quiet) {{ margin-top: 28px !important; }}
  {P} .dmNewParagraph.shg-grp__button a {{ width: 100% !important; }}
  {P} .shg-grp__hero-img img {{ aspect-ratio: 4 / 3; border-radius: 2rem 0.375rem !important; }}
  {P} :is(> .shg-grp__about, > .shg-grp__head, > .shg-grp__key, > .shg-grp__cta) {{ margin-top: 64px !important; }}
  {P} > .shg-grp__head {{ margin-bottom: 24px !important; }}
  {P} .dmNewParagraph.shg-grp__body {{ font-size: 17px !important; }}
  {P} .dmRespCol.shg-grp__learn-list {{ grid-template-columns: minmax(0, 1fr); gap: 10px; }}
  {P} .dmNewParagraph.shg-grp__point {{ min-height: 0; display: flex !important; align-items: center; padding: 18px 18px 18px 84px !important; font-size: 17px !important; border-radius: 1.25rem 0.375rem !important; }}
  {P} .dmNewParagraph.shg-grp__point::before, {P} .dmNewParagraph.shg-grp__point::after {{ left: 18px; top: 50%; width: 48px; height: 48px; margin-top: -24px; }}
  {P} > .shg-grp__photos {{ margin-top: 32px !important; }}
  {P} .shg-grp__photos .dmRespColsWrapper {{ grid-template-columns: repeat(2, 82%); overflow-x: auto; scroll-snap-type: x mandatory; gap: 12px; }}
  {P} .shg-grp__photo {{ scroll-snap-align: start; }}
  {P} :is(.shg-grp__key, .shg-grp__cta) .dmRespColsWrapper {{ padding: 32px 22px !important; border-radius: 2rem 0.375rem !important; gap: 20px; }}
  {P} .dmNewParagraph.shg-grp__ticks li {{ font-size: 17px !important; }}
  {P} .shg-grp__groups .dmRespColsWrapper {{ grid-template-columns: minmax(0, 1fr); gap: 14px; }}
  {P} .shg-grp__cta-actions > .dmNewParagraph {{ flex: 1 0 100%; }}
}}
'''
css += f'''
/* Accent colour per group */
html #dm .shg-grp.shg-grp--bee {{ --shg-accent: #E9B82B; --shg-accent-pale: #FBF1CF; --shg-accent-ink: #8A6A12; }}
html #dm .shg-grp.shg-grp--garden {{ --shg-accent: #3DB82A; --shg-accent-pale: #E3F2DC; --shg-accent-ink: #2F7D32; }}
html #dm .shg-grp.shg-grp--veg {{ --shg-accent: #D9734A; --shg-accent-pale: #FBE6DC; --shg-accent-ink: #934F4E; }}
/* Five "What you'll learn" cards sit five across on wide screens */
@media screen and (min-width: 1025px) {{ {P} .dmRespCol.shg-grp__learn-list:has(> .dmNewParagraph:nth-child(5)) {{ grid-template-columns: repeat(5, minmax(0, 1fr)); }} }}
/* A feature panel (e.g. "The changing seasons") */
{P} > .shg-grp__feature {{ margin-top: 112px !important; }}
{P} .shg-grp__feature .dmRespColsWrapper {{ grid-template-columns: minmax(0, 5fr) minmax(0, 7fr); gap: 24px 72px; align-items: center; padding: 64px !important; border-radius: 3rem 0.5rem !important; background: var(--shg-accent-pale) !important; }}
{P} .shg-grp__feature .dmNewParagraph.shg-grp__body {{ color: var(--shg-ink) !important; }}
@media screen and (max-width: 1024px) {{ {P} .shg-grp__feature .dmRespColsWrapper {{ grid-template-columns: minmax(0, 1fr); padding: 48px !important; }} {P} > .shg-grp__feature {{ margin-top: 88px !important; }} }}
@media screen and (max-width: 767px) {{ {P} .shg-grp__feature .dmRespColsWrapper {{ padding: 32px 22px !important; border-radius: 2rem 0.375rem !important; }} {P} > .shg-grp__feature {{ margin-top: 64px !important; }} }}
'''
(ROOT / 'duda/groups/group.css').write_text(css)
print('group.css', len(css))
