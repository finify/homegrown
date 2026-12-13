"""Generates the Beekeeping group page (duda/beekeeping/after/beekeeping-group.html) and its CSS (bee.css, built into base.css).
Words are the old page's own; nothing new is promised. Run: python3 scripts/duda-bee-html.py
"""
import glob, pathlib, random, re, urllib.parse

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / 'duda/beekeeping/after/beekeeping-group.html'
taken = set()
for f in glob.glob(str(ROOT / 'duda/**/*.html'), recursive=True):
    if pathlib.Path(f) != OUT:
        taken |= set(re.findall(r'\b1\d{9}\b', open(f).read()))
random.seed(1300)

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
FULL = 'large-12 medium-12 small-12'

hero = row('shg-bee__hero',
    col('large-7 medium-12 small-12', 'shg-bee__hero-text',
        text('shg-bee__eyebrow', 'Groups at Home Grown'),
        text('shg-bee__title', 'Beekeeping group', 'h1'),
        text('shg-bee__lead', 'Join our beekeeping group every Monday at 1pm.'),
        text('shg-bee__chips', '<ul><li>Every Monday, 1pm</li><li>Protective equipment provided</li><li>Recommended for ages 16 and over</li></ul>'),
        text('shg-bee__button', '<a href="/contact">Ask about joining</a>'),
        text('shg-bee__button shg-bee__button--quiet', '<a href="tel:+441915499444">Call 0191 549 9444</a>')),
    col('large-5 medium-12 small-12', 'shg-bee__hero-media',
        image('shg-bee__hero-img', C + '293257885_1131507570902878_3452411455125337265_n.jpg', 'Two people in beekeeping suits inspecting a frame of honeycomb.')))

about = row('shg-bee__about',
    col('large-5 medium-12 small-12', 'shg-bee__about-title',
        text('shg-bee__h2', 'Learn to care for honeybees', 'h2')),
    col('large-7 medium-12 small-12', 'shg-bee__about-text',
        text('shg-bee__body', 'Our informal beekeeping group aims to give anyone interested in taking up beekeeping the fundamental knowledge and practical skills needed for honeybee care.'),
        text('shg-bee__body', 'The group is ideal if you’d like to establish a hive of your own, or simply want to learn more about keeping bees.')))

learn = [('hive', 'The fundamental knowledge and practical skills for honeybee care'),
         ('colony', 'How honeybee colonies work'),
         ('cycle', 'The life cycle of a colony'),
         ('behaviour', 'How to interpret honeybee behaviour')]
learn_head = row('shg-bee__head', col(FULL, 'shg-bee__head-col', text('shg-bee__h2', 'What you’ll learn', 'h2')))
learn_row = row('shg-bee__learn', col(FULL, 'shg-bee__learn-list', *[text(f'shg-bee__point shg-bee__point--{k}', t) for k, t in learn]))

photos = row('shg-bee__photos shg-lightbox',
    col('large-6 medium-6 small-12', 'shg-bee__photo', image('shg-bee__img', C + '20220711_134446.jpg', 'Beekeepers in protective suits lifting a frame covered in bees from a hive.')),
    col('large-6 medium-6 small-12', 'shg-bee__photo', image('shg-bee__img', C + '20220711_134724_002.jpg', 'A beekeeper holding up a honeycomb frame beside an open hive, with a smoker in hand.')))

key = row('shg-bee__key',
    col('large-5 medium-12 small-12', 'shg-bee__key-title',
        text('shg-bee__eyebrow shg-bee__eyebrow--light', 'Key information'),
        text('shg-bee__h2', 'Before you come', 'h2')),
    col('large-7 medium-12 small-12', 'shg-bee__key-list',
        text('shg-bee__ticks', '<ul><li>We meet every Monday at 1pm.</li><li>Beekeeping protective equipment is provided to all participants.</li><li>Recommended for those aged 16 and older.</li></ul>')))

def group(img, alt, title, link):
    return col('large-4 medium-4 small-12', 'shg-bee__group',
        image('shg-bee__group-img', C + img, alt),
        text('shg-bee__group-title', title, 'h3'),
        text('shg-bee__group-link', f'<a href="{link}">Find out more</a>'))
more_head = row('shg-bee__head', col(FULL, 'shg-bee__head-col', text('shg-bee__h2', 'Explore more groups', 'h2')))
more = row('shg-bee__groups',
    group('Thompson-Park-pic-6a2d07eb.jpg', 'An old black and white photograph of Thompson Park’s gardens and paths.', 'Local history group', '/whats-on'),
    group('20220617_112022.jpg', 'Rows of onions growing in a raised bed.', 'Fruit and vegetables group', '/fruit-vegetables-group'),
    group('IMG_20210623_141906.jpg', 'The garden centre full of flowering plants beside the shop building.', 'Garden group', '/garden-group'))

cta = row('shg-bee__cta',
    col('large-7 medium-12 small-12', 'shg-bee__cta-text',
        text('shg-bee__h2', 'Interested in joining?', 'h2'),
        text('shg-bee__lead-light', 'Get in touch and we’ll tell you how to come along.')),
    col('large-5 medium-12 small-12', 'shg-bee__cta-actions',
        text('shg-bee__button', '<a href="/contact">Get in touch</a>'),
        text('shg-bee__button shg-bee__button--light', '<a href="tel:+441915499444">Call 0191 549 9444</a>')))

html = f'''<!-- *** ADD OR EDIT HTML INSIDE OF THE dmRespCol DIVS, SEE DOCUMENTATION FOR GUIDELINES *** -->
<!--
  Sunderland Home Grown redesign: BEEKEEPING GROUP page (/beekeeping-group)
  Replaces the whole page HTML. Styled by base.css (already linked site-wide).
  Every block is a normal Duda text or image widget. The two photos open in the site's photo viewer.
-->
<div dm:templateorder="170" class="dmHomeRespTmpl mainBorder dmRespRowsWrapper dmFullRowRespTmpl shg-bee" id="1716942098">
{hero}
{about}
{learn_head}
{learn_row}
{photos}
{key}
{more_head}
{more}
{cta}
</div>
'''
OUT.write_text(html)
ids = re.findall(r'\bid="(\d+)"', html)
print(f'{OUT.name}: {len(ids)} ids, unique={len(ids) == len(set(ids))}')

# ---------------- CSS ----------------
def svg(body):
    s = f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='black' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'>{body}</svg>"
    return 'url("data:image/svg+xml,' + urllib.parse.quote(s, safe="=/:' ") + '")'
ICONS = {
    'hive': '<path d="M6 4h12l2 4H4z"/><rect x="5" y="8" width="14" height="5" rx="1"/><rect x="5" y="13" width="14" height="7" rx="1"/><path d="M10 17h4"/>',
    'colony': '<path d="M12 2l4 2.3v4.6L12 11 8 8.9V4.3z"/><path d="M8 13l4 2.3v4.6L8 22l-4-2.1v-4.6z"/><path d="M16 13l4 2.3v4.6L16 22l-4-2.1v-4.6z"/>',
    'cycle': '<path d="M21 12a9 9 0 1 1-3-6.7"/><path d="M21 4v5h-5"/>',
    'behaviour': '<ellipse cx="12" cy="14" rx="5" ry="7"/><path d="M7.3 11.5h9.4M7.3 15.5h9.4M10 7.5 8 3M14 7.5 16 3"/>',
}
CHECK = svg('<path d="M20 6 9 17l-5-5"/>')
P = 'html #dm .shg-bee.shg-bee'
icons = '\n'.join(f'{P} .shg-bee__point--{k}::before {{ -webkit-mask-image: {svg(v)}; mask-image: {svg(v)}; }}' for k, v in ICONS.items())
css = f'''/* =====================================================================
   SUNDERLAND HOME GROWN REDESIGN: BEEKEEPING GROUP page (/beekeeping-group)
   Built into base.css. Page root: class shg-bee. Generated by scripts/duda-bee-html.py.
   ===================================================================== */
{P} {{ --shg-bee-pad: 40px; --shg-honey: #E9B82B; background-color: var(--shg-ground) !important; border: 0 !important; box-shadow: none !important; color: var(--shg-ink); font-family: var(--shg-font) !important; text-align: left !important; padding-bottom: 112px !important; }}
{P} > .dmRespRow {{ width: auto !important; max-width: none !important; margin: 0 !important; padding: 0 max(var(--shg-bee-pad), calc((100% - 88rem) / 2 + var(--shg-bee-pad))) !important; text-align: left !important; background: transparent !important; background-image: none !important; }}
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

{P} .dmNewParagraph.shg-bee__eyebrow {{ display: inline-flex !important; align-items: center; gap: 10px; color: var(--shg-forest) !important; font-size: 16px !important; font-weight: 700 !important; }}
{P} .dmNewParagraph.shg-bee__eyebrow::before {{ content: ""; width: 12px; height: 12px; flex: none; background: var(--shg-honey); border-radius: 0 100% 0 100%; }}
{P} .dmNewParagraph.shg-bee__eyebrow--light {{ color: var(--shg-honey) !important; }}
{P} .dmRespCol > .dmNewParagraph.shg-bee__eyebrow + .dmNewParagraph {{ margin-top: 14px !important; }}
{P} .dmNewParagraph.shg-bee__title {{ display: block !important; color: var(--shg-forest) !important; font-size: clamp(2.8rem, 6vw, 5.5rem) !important; font-weight: 800 !important; line-height: 1 !important; letter-spacing: -0.035em !important; }}
{P} .dmNewParagraph.shg-bee__h2 {{ display: block !important; color: var(--shg-forest) !important; font-size: clamp(2rem, 3.6vw, 3.25rem) !important; font-weight: 800 !important; line-height: 1.05 !important; letter-spacing: -0.025em !important; }}
{P} .dmNewParagraph.shg-bee__lead {{ max-width: 34ch !important; color: var(--shg-soft) !important; font-size: clamp(1.2rem, 1.8vw, 1.5rem) !important; line-height: 1.45 !important; }}
{P} .dmNewParagraph.shg-bee__lead-light {{ max-width: 40ch !important; color: rgba(255, 255, 255, 0.88) !important; font-size: clamp(1.05rem, 1.4vw, 1.25rem) !important; line-height: 1.5 !important; }}
{P} .dmNewParagraph.shg-bee__body {{ max-width: 60ch !important; color: var(--shg-soft) !important; font-size: 19px !important; }}

{P} .dmNewParagraph.shg-bee__button a {{ display: inline-flex !important; align-items: center; justify-content: center; min-height: 56px; padding: 0 28px !important; border-radius: var(--shg-leaf-corner) !important; background-color: var(--shg-gold) !important; color: var(--shg-forest) !important; font-size: 17px !important; text-decoration: none !important; transition: transform .18s ease, background-color .18s ease; }}
{P} .dmNewParagraph.shg-bee__button a:hover {{ background-color: var(--shg-gold-hover) !important; transform: translateY(-2px); }}
{P} .dmNewParagraph.shg-bee__button--quiet a {{ background-color: #fff !important; box-shadow: inset 0 0 0 2px var(--shg-forest); }}
{P} .dmNewParagraph.shg-bee__button--quiet a:hover {{ background-color: var(--shg-leaf-pale) !important; }}
{P} .dmNewParagraph.shg-bee__button--light a {{ background-color: transparent !important; color: #fff !important; box-shadow: inset 0 0 0 2px rgba(255, 255, 255, 0.75); }}

{P} .imageWidget {{ width: 100% !important; max-width: none !important; height: auto !important; margin: 0 !important; padding: 0 !important; }}
{P} .imageWidget :is(a, img) {{ display: block !important; width: 100% !important; }}
{P} .imageWidget img {{ height: auto !important; object-fit: cover; }}

/* Hero */
{P} > .shg-bee__hero {{ padding-top: 72px !important; }}
{P} .shg-bee__hero .dmRespColsWrapper {{ grid-template-columns: minmax(0, 7fr) minmax(0, 5fr); gap: 48px 64px; align-items: center; }}
{P} .dmRespCol.shg-bee__hero-text {{ display: flex !important; flex-wrap: wrap; align-items: center; gap: 0 12px; }}
{P} .shg-bee__hero-text > * {{ flex: 1 0 100%; }}
{P} .shg-bee__hero-text > .dmNewParagraph + .dmNewParagraph {{ margin-top: 24px !important; }}
{P} .shg-bee__hero-text > .dmNewParagraph.shg-bee__title {{ margin-top: 16px !important; }}
{P} .shg-bee__hero-text > .dmNewParagraph.shg-bee__button {{ flex: 0 0 auto; margin-top: 32px !important; }}
{P} .dmNewParagraph.shg-bee__chips ul {{ display: flex !important; flex-wrap: wrap; gap: 8px; }}
{P} .dmNewParagraph.shg-bee__chips li {{ display: inline-flex !important; align-items: center; gap: 8px; min-height: 40px; padding: 0 16px 0 12px !important; border-radius: 999px; background: #FBF1CF !important; color: var(--shg-forest) !important; font-size: 15px !important; font-weight: 700 !important; }}
{P} .dmNewParagraph.shg-bee__chips li::before {{ content: ""; width: 18px; height: 18px; flex: none; background: #8A6A12; -webkit-mask: {CHECK} center / contain no-repeat; mask: {CHECK} center / contain no-repeat; }}
{P} .shg-bee__hero-img img {{ aspect-ratio: 4 / 5; object-position: center 35%; border-radius: 3rem 0.5rem !important; }}

/* About */
{P} > .shg-bee__about {{ margin-top: 112px !important; }}
{P} .shg-bee__about .dmRespColsWrapper {{ grid-template-columns: minmax(0, 5fr) minmax(0, 7fr); gap: 24px 72px; align-items: start; }}

/* What you'll learn */
{P} > .shg-bee__head {{ margin-top: 112px !important; margin-bottom: 32px !important; }}
{P} .dmRespCol.shg-bee__learn-list {{ display: grid !important; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 16px; }}
{P} .shg-bee__learn-list > .dmNewParagraph + .dmNewParagraph {{ margin-top: 0 !important; }}
{P} .dmNewParagraph.shg-bee__point {{ position: relative; min-height: 180px; padding: 92px 24px 24px !important; border-radius: 1.75rem 0.375rem !important; background: #fff !important; box-shadow: 0 1px 2px rgba(23, 58, 34, 0.06), 0 14px 36px -26px rgba(23, 58, 34, 0.5); color: var(--shg-forest) !important; font-size: 18px !important; font-weight: 700 !important; line-height: 1.35 !important; }}
{P} .dmNewParagraph.shg-bee__point::after {{ content: ""; position: absolute; left: 24px; top: 24px; width: 52px; height: 52px; border-radius: 16px 4px; background: #FBF1CF; }}
{P} .dmNewParagraph.shg-bee__point::before {{ content: ""; position: absolute; z-index: 1; left: 24px; top: 24px; width: 52px; height: 52px; background: #8A6A12; -webkit-mask-size: 28px; mask-size: 28px; -webkit-mask-repeat: no-repeat; mask-repeat: no-repeat; -webkit-mask-position: center; mask-position: center; }}
{icons}

/* Photos */
{P} > .shg-bee__photos {{ margin-top: 48px !important; }}
{P} .shg-bee__photos .dmRespColsWrapper {{ grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 16px; }}
{P} .shg-bee__img img {{ aspect-ratio: 4 / 3; border-radius: 1.75rem 0.375rem !important; }}

/* Key information (deep green band) */
{P} > .shg-bee__key {{ margin-top: 112px !important; }}
{P} .shg-bee__key .dmRespColsWrapper {{ grid-template-columns: minmax(0, 5fr) minmax(0, 7fr); gap: 32px 64px; align-items: center; padding: 64px !important; border-radius: 3rem 0.5rem !important; background: var(--shg-forest) !important; }}
{P} .shg-bee__key .dmNewParagraph.shg-bee__h2 {{ color: #fff !important; }}
{P} .dmNewParagraph.shg-bee__ticks ul {{ display: grid !important; gap: 16px; }}
{P} .dmNewParagraph.shg-bee__ticks li {{ display: flex !important; align-items: flex-start; gap: 14px; color: #fff !important; font-size: 19px !important; font-weight: 600 !important; line-height: 1.4 !important; }}
{P} .dmNewParagraph.shg-bee__ticks li::before {{ content: ""; width: 26px; height: 26px; flex: none; background: var(--shg-honey); -webkit-mask: {CHECK} center / contain no-repeat; mask: {CHECK} center / contain no-repeat; }}

/* Explore more groups */
{P} .shg-bee__groups .dmRespColsWrapper {{ grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 20px; }}
{P} .dmRespCol.shg-bee__group {{ display: flex !important; flex-direction: column; overflow: hidden !important; border-radius: 1.75rem 0.375rem !important; background: #fff !important; box-shadow: 0 1px 2px rgba(23, 58, 34, 0.06), 0 16px 40px -28px rgba(23, 58, 34, 0.55); }}
{P} .shg-bee__group-img img {{ aspect-ratio: 3 / 2; border-radius: 0 !important; }}
{P} .shg-bee__group > .dmNewParagraph {{ margin: 0 24px !important; }}
{P} .shg-bee__group > .dmNewParagraph.shg-bee__group-title {{ display: block !important; margin-top: 20px !important; color: var(--shg-forest) !important; font-size: 21px !important; font-weight: 700 !important; line-height: 1.25 !important; }}
{P} .shg-bee__group > .dmNewParagraph.shg-bee__group-link {{ margin-top: auto !important; padding: 14px 0 24px !important; font-size: 16px !important; }}

/* Closing panel */
{P} > .shg-bee__cta {{ margin-top: 112px !important; }}
{P} .shg-bee__cta .dmRespColsWrapper {{ grid-template-columns: minmax(0, 7fr) minmax(0, 5fr); gap: 32px 64px; align-items: center; padding: 64px !important; border-radius: 3rem 0.5rem !important; background: var(--shg-forest) !important; }}
{P} .shg-bee__cta .dmNewParagraph.shg-bee__h2 {{ color: #fff !important; }}
{P} .dmRespCol.shg-bee__cta-actions {{ display: flex !important; flex-wrap: wrap; gap: 12px; justify-content: flex-end; }}
{P} .shg-bee__cta-actions > .dmNewParagraph + .dmNewParagraph {{ margin-top: 0 !important; }}
{P} :is(.shg-bee__cta, .shg-bee__key) a:focus-visible {{ outline-color: var(--shg-gold) !important; }}

@media (prefers-reduced-motion: reduce) {{ {P} .dmNewParagraph.shg-bee__button a {{ transition: none; transform: none !important; }} }}

@media screen and (max-width: 1024px) {{
  {P} {{ --shg-bee-pad: 32px; padding-bottom: 88px !important; }}
  {P} :is(.shg-bee__hero, .shg-bee__about, .shg-bee__key, .shg-bee__cta) .dmRespColsWrapper {{ grid-template-columns: minmax(0, 1fr); }}
  {P} > .shg-bee__hero {{ padding-top: 48px !important; }}
  {P} .shg-bee__hero-img img {{ aspect-ratio: 16 / 10; border-radius: 2.5rem 0.5rem !important; }}
  {P} .dmRespCol.shg-bee__learn-list {{ grid-template-columns: repeat(2, minmax(0, 1fr)); }}
  {P} :is(> .shg-bee__about, > .shg-bee__head, > .shg-bee__key, > .shg-bee__cta) {{ margin-top: 88px !important; }}
  {P} :is(.shg-bee__key, .shg-bee__cta) .dmRespColsWrapper {{ padding: 48px !important; }}
  {P} .dmRespCol.shg-bee__cta-actions {{ justify-content: flex-start; }}
}}
@media screen and (max-width: 767px) {{
  {P} {{ --shg-bee-pad: 16px; padding-bottom: 64px !important; }}
  {P} > .shg-bee__hero {{ padding-top: 32px !important; }}
  {P} .dmNewParagraph.shg-bee__title {{ font-size: 46px !important; }}
  {P} .shg-bee__hero-text > .dmNewParagraph.shg-bee__button {{ flex: 1 0 100%; margin-top: 12px !important; }}
  {P} .shg-bee__hero-text > .dmNewParagraph.shg-bee__button:not(.shg-bee__button--quiet) {{ margin-top: 28px !important; }}
  {P} .dmNewParagraph.shg-bee__button a {{ width: 100% !important; }}
  {P} .shg-bee__hero-img img {{ aspect-ratio: 4 / 3; border-radius: 2rem 0.375rem !important; }}
  {P} :is(> .shg-bee__about, > .shg-bee__head, > .shg-bee__key, > .shg-bee__cta) {{ margin-top: 64px !important; }}
  {P} > .shg-bee__head {{ margin-bottom: 24px !important; }}
  {P} .dmNewParagraph.shg-bee__body {{ font-size: 17px !important; }}
  {P} .dmRespCol.shg-bee__learn-list {{ grid-template-columns: minmax(0, 1fr); gap: 10px; }}
  {P} .dmNewParagraph.shg-bee__point {{ min-height: 0; display: flex !important; align-items: center; padding: 18px 18px 18px 84px !important; font-size: 17px !important; border-radius: 1.25rem 0.375rem !important; }}
  {P} .dmNewParagraph.shg-bee__point::before, {P} .dmNewParagraph.shg-bee__point::after {{ left: 18px; top: 50%; width: 48px; height: 48px; margin-top: -24px; }}
  {P} > .shg-bee__photos {{ margin-top: 32px !important; }}
  {P} .shg-bee__photos .dmRespColsWrapper {{ grid-template-columns: repeat(2, 82%); overflow-x: auto; scroll-snap-type: x mandatory; gap: 12px; }}
  {P} .shg-bee__photo {{ scroll-snap-align: start; }}
  {P} :is(.shg-bee__key, .shg-bee__cta) .dmRespColsWrapper {{ padding: 32px 22px !important; border-radius: 2rem 0.375rem !important; gap: 20px; }}
  {P} .dmNewParagraph.shg-bee__ticks li {{ font-size: 17px !important; }}
  {P} .shg-bee__groups .dmRespColsWrapper {{ grid-template-columns: minmax(0, 1fr); gap: 14px; }}
  {P} .shg-bee__cta-actions > .dmNewParagraph {{ flex: 1 0 100%; }}
}}
'''
(ROOT / 'duda/beekeeping/after/bee.css').write_text(css)
print('bee.css', len(css))
