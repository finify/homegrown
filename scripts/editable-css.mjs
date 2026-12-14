// Makes the generated CSS "editor-friendly" for Duda / 123-reg text widgets.
//
// The design CSS styles text widgets (.dmNewParagraph) with strong selectors and !important, so that
// Duda's own theme can't spoil it. That also meant changes made in the editor were overruled:
//   - the design panel writes rules like  #dm .dmBody div.u_123 { font-size: 20px !important }
//   - the text toolbar writes inline styles/classes on spans:  <span style="color:…" class="font-size-22">
//
// This step leaves layout (widths, grids) as it is, and moves the TEXT STYLING of text widgets, and the
// SPACING (padding, margin) of everything, into separate rules with zero specificity, :where(…),
// still !important:
//   - our styling still beats Duda's theme (which isn't !important), so pages look the same;
//   - a design-panel change (u_… rule, !important, higher specificity) now wins;
//   - inside a text widget, an element the editor has styled (style="color: …", class="font-size-…")
//     is left alone, so toolbar changes stick.
import fs from 'fs'
import path from 'path'
import { fileURLToPath } from 'url'
import postcss from 'postcss'
import selParser from 'postcss-selector-parser'
import valueParser from 'postcss-value-parser'

const TYPO = new Set(['font', 'font-family', 'font-size', 'font-weight', 'font-style', 'color', 'letter-spacing',
  'line-height', 'text-align', 'text-transform', 'text-shadow'])

// Boxes the editor's Spacing settings reach: rows, columns and widgets (Duda's dm… classes, or our shg- classes)
const BOX = /\.(dm(?![\w-]*(Input|Select|Textarea))[A-Z][\w-]*|imageWidget|shg-[\w-]+)/
const INNER = /^(input|select|textarea|option|li|a|img|span|ul|ol|label|button|svg|path|iframe|strong|em|b|i)\b/i
function isBox(sel) {
  const s = sel.trim()
  if (PSEUDO.test(s)) return false
  const last = lastCompound(s)
  return BOX.test(last) && !INNER.test(last)
}
function specificity(sel) {
  let best = [0, 0, 0]
  selParser((root) => { root.each((complex) => { const v = spec(complex); if (cmp(v, best) > 0) best = v }) }).processSync(sel)
  return best
}
function cmp(x, y) { return x[0] - y[0] || x[1] - y[1] || x[2] - y[2] }
function spec(container) {
  const v = [0, 0, 0]
  for (const n of container.nodes) {
    if (n.type === 'id') v[0]++
    else if (n.type === 'class' || n.type === 'attribute') v[1]++
    else if (n.type === 'tag') v[2]++
    else if (n.type === 'pseudo') {
      const name = n.value.toLowerCase()
      if (name.startsWith('::') || /^:(before|after|first-line|first-letter)$/.test(name)) v[2]++
      else if (name === ':where') { /* adds nothing */ }
      else if (/^:(is|not|has|matches|-webkit-any)$/.test(name)) {
        let best = [0, 0, 0]
        for (const arg of n.nodes) { const s = spec(arg); if (cmp(s, best) > 0) best = s }
        v[0] += best[0]; v[1] += best[1]; v[2] += best[2]
      } else v[1]++
    }
  }
  return v
}
// The same selector, matching the same elements, with specificity (0, 10a+b, c).
// :where(…) matches without specificity; :is(*, z z._._) matches anything and adds that specificity.
function lowered(sel) {
  const [a, b, c] = specificity(sel)
  const n = a * 10 + b
  const carrier = Array(c).fill('z').join(' ') + '._'.repeat(n)
  return `:where(${sel.trim()})` + (carrier ? `:is(*,${carrier})` : '')
}

// Classes our page HTML puts on rows (so a rule like .shg-places { padding … } is known to be a row's)
const ROW_CLASSES = new Set()
;(function scan(dir) {
  for (const f of fs.readdirSync(dir, { withFileTypes: true })) {
    const p = path.join(dir, f.name)
    if (f.isDirectory()) scan(p)
    else if (/\.html$/.test(f.name)) {
      for (const m of fs.readFileSync(p, 'utf8').matchAll(/class="([^"]*\bdmRespRow\b[^"]*)"/g))
        for (const c of m[1].split(/\s+/)) if (c.startsWith('shg-')) { ROW_CLASSES.add(c); if (c.startsWith('shg-grp')) ROW_CLASSES.add(c.replace('shg-grp', 'shg-bee')) }
    }
  }
})(path.join(path.dirname(fileURLToPath(import.meta.url)), '..', 'duda'))

const SPACE = /^(margin|padding)(-(top|right|bottom|left|inline|block)(-(start|end))?)?$/i

// Inline styles / Duda classes that mean "the editor set this property on this element"
const EDITED = {
  'color': [':not([style^="color"])', ':not([style*=" color"])', ':not([style*=";color"])'],
  'font-size': [':not([style*="font-size"])', ':not([class*="size-"])'],
  'font-family': [':not([style*="font-family"])'],
  'font-weight': [':not([style*="font-weight"])'],
  'font-style': [':not([style*="font-style"])'],
  'text-align': [':not([style*="text-align"])', ':not([class*="text-align"])'],
  'line-height': [':not([style*="line-height"])', ':not([class*="lh-"])'],
  'letter-spacing': [':not([style*="letter-spacing"])'],
  'text-transform': [':not([style*="text-transform"])'],
  'text-shadow': [':not([style*="text-shadow"])'],
  'font': [':not([style*="font"])', ':not([class*="size-"])'],
}

const PSEUDO = /((?:::?(?:before|after|first-line|first-letter|placeholder|marker|selection))+)\s*$/

function splitPseudo(sel) {
  const m = sel.match(PSEUDO)
  return m ? [sel.slice(0, m.index), m[1]] : [sel, '']
}
// The last compound selector (after the last combinator outside brackets)
function lastCompound(sel) {
  let depth = 0
  for (let i = sel.length - 1; i >= 0; i--) {
    const c = sel[i]
    if (c === ')' || c === ']') depth++
    else if (c === '(' || c === '[') depth--
    else if (depth === 0 && (c === ' ' || c === '>' || c === '+' || c === '~')) return sel.slice(i + 1)
  }
  return sel
}

export default function editable(css) {
  const root = postcss.parse(css)
  const made = new WeakSet() // rules this step creates: don't process them again
  root.walkRules((rule) => {
    if (made.has(rule)) return
    if (rule.parent && rule.parent.type === 'atrule' && /keyframes/i.test(rule.parent.name)) return
    const sels = rule.selectors
    const text = sels.filter((s) => s.includes('dmNewParagraph'))
    if (!text.length) return
    const typo = []
    rule.each((n) => { if (n.type === 'decl' && TYPO.has(n.prop.toLowerCase())) typo.push(n) })
    if (!typo.length) return

    const other = sels.filter((s) => !s.includes('dmNewParagraph'))
    if (other.length) made.add(rule.cloneBefore({ selectors: other })) // keeps all its declarations as before
    rule.selectors = text

    // One rule per property, so "edited" checks can be property-specific
    let after = rule
    for (const d of typo) {
      const prop = d.prop.toLowerCase()
      const selectors = text.map((s) => {
        const [base, pseudo] = splitPseudo(s.trim())
        const descendant = !lastCompound(base).includes('dmNewParagraph')
        const guarded = descendant ? base + (EDITED[prop] || []).join('') : base
        return `:where(${guarded})${pseudo}`
      })
      const r = postcss.rule({ selectors })
      made.add(r)
      r.append(d.clone())
      after.after(r)
      after = r
      d.remove()
    }
    if (!rule.nodes.length) rule.remove()
  })

  // Spacing (padding / margin) of rows, columns and widgets. The editor's Spacing settings write
  //   #dm .dmBody div.u_123 { padding-top: 40px !important }      specificity (1,2,1)
  // Our spacing rules for those boxes are rewritten with the same order of strength among themselves,
  // but without the ID: (a,b,c) becomes (0, 10a+b, c). So our rules still settle between themselves as
  // before, still beat Duda's theme, and an editor setting (which has the ID) now wins.
  // Inner parts the editor can't space (form inputs, links, list items, pseudo-elements) are left as they are.
  //
  // Rows are a special case. When you change one spacing value of a row, the editor saves all four sides,
  // measuring the sides at the editor's own width (e.g. 998.5px). So for rows only the top and bottom
  // follow the editor; the side padding stays ours (it adapts to the screen width).
  const isRowSel = (s) => {
    const last = lastCompound(s.trim())
    if (/\.dmRespRow\b/.test(last)) return true
    if (/\.dmRespCol\b|\.dmRespColsWrapper\b/.test(last)) return false
    return (last.match(/\.[\w-]+/g) || []).some((c) => ROW_CLASSES.has(c.slice(1)))
  }
  root.walkRules((rule) => {
    if (made.has(rule)) return
    if (rule.parent && rule.parent.type === 'atrule' && /keyframes/i.test(rule.parent.name)) return
    const boxes = rule.selectors.filter(isBox)
    if (boxes.some(isRowSel) && !boxes.every(isRowSel)) {
      // Mixed list: rows and other boxes are handled separately
      const rowRule = rule.cloneBefore({ selectors: rule.selectors.filter(isRowSel) })
      rule.selectors = rule.selectors.filter((s) => !isRowSel(s))
      spacing(rowRule)
    }
    spacing(rule)
  })
  function spacing(rule) {
    const sels = rule.selectors
    const boxes = sels.filter(isBox)
    if (!boxes.length) return
    const isRow = boxes.every(isRowSel)
    const space = []
    rule.each((n) => { if (n.type === 'decl' && n.important && SPACE.test(n.prop)) space.push(n) })
    if (!space.length) return
    const other = sels.filter((s) => !isBox(s))
    if (other.length) made.add(rule.cloneBefore({ selectors: other }))
    rule.selectors = boxes
    const r = postcss.rule({ selectors: boxes.map(lowered) })
    made.add(r)
    for (const d of space) {
      const prop = d.prop.toLowerCase()
      if (!isRow) { r.append(d.clone()); d.remove(); continue }
      if (prop === 'padding' || prop === 'margin') {
        // Split the shorthand: top/bottom follow the editor, left/right stay
        const parts = valueParser(d.value).nodes.filter((n) => n.type !== 'space').map((n) => valueParser.stringify(n))
        const [t, rt = t, bt = t, l = rt] = parts
        r.append(postcss.decl({ prop: prop + '-top', value: t, important: true }))
        r.append(postcss.decl({ prop: prop + '-bottom', value: bt, important: true }))
        d.before(postcss.decl({ prop: prop + '-right', value: rt, important: true }))
        d.before(postcss.decl({ prop: prop + '-left', value: l, important: true }))
        d.remove()
      } else if (/-(top|bottom|block)/.test(prop)) { r.append(d.clone()); d.remove() }
    }
    if (r.nodes.length) rule.after(r)
    if (!rule.nodes.length) rule.remove()
  }
  return root.toString()
}
