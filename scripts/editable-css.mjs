// Makes the generated CSS "editor-friendly" for Duda / 123-reg text widgets.
//
// The design CSS styles text widgets (.dmNewParagraph) with strong selectors and !important, so that
// Duda's own theme can't spoil it. That also meant changes made in the editor were overruled:
//   - the design panel writes rules like  #dm .dmBody div.u_123 { font-size: 20px !important }
//   - the text toolbar writes inline styles/classes on spans:  <span style="color:…" class="font-size-22">
//
// This step leaves layout (widths, spacing, grids) as it is, and moves only the TEXT STYLING of text
// widgets into separate rules with zero specificity, :where(…), still !important:
//   - our styling still beats Duda's theme (which isn't !important), so pages look the same;
//   - a design-panel change (u_… rule, !important, higher specificity) now wins;
//   - inside a text widget, an element the editor has styled (style="color: …", class="font-size-…")
//     is left alone, so toolbar changes stick.
import postcss from 'postcss'

const TYPO = new Set(['font', 'font-family', 'font-size', 'font-weight', 'font-style', 'color', 'letter-spacing',
  'line-height', 'text-align', 'text-transform', 'text-shadow'])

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
  return root.toString()
}
