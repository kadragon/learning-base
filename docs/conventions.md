# Conventions

## Deck Contract

Each deck uses `presentations/<kebab-case-slug>/index.html` plus `sources.md`.

`index.html` must contain:

- A valid `lang` attribute on `<html>`.
- One `<main>` containing slide sections. Native decks mark them with `data-slide` and handle
  forward and backward keyboard navigation. The imported workshop uses Reveal.js sections and
  its keyboard navigation.
- Local asset paths only.

For a collection of separate lesson files, mark the index with `<main data-presentation-collection>`
and link every collection page from it. Mark lesson links with `data-lesson`. Each lesson uses one
`<main>` containing one `<section data-slide>` and supports arrow-key navigation.
Supplemental reading pages also use `<main>`. Use relative paths for lesson links and runtime
assets so the collection opens both from disk and from Pages.

## Teaching Content

- State audience outcome before details: what attendees should understand or do afterward.
- One main claim per slide; move supporting detail to speaker notes or follow-up material.
- Introduce terminology before using abbreviations.
- Prefer executable examples and diagrams over dense prose.
- Distinguish verified facts, simplifications for teaching, and opinions.
- Record sources and verification notes in `sources.md`.
- Every `<pre><code>` declares its origin with `data-source`: `fixture:<path>` for text quoted from
  a file under the deck's `fixtures/`, `capture:<name>` for recorded command output named in
  `sources.md`, `uniweb:<path>` for an excerpt of that read-only checkout, or `illustration` for
  something invented to teach. Add `data-excerpt` when the block deliberately skips part of its
  file — and only when it is needed, since the checker rejects the marker on a block that matches
  unbroken. `tools/validate-slide-evidence.py` enforces this.
- Anchor `sources.md` entries to a slide `id`, not to a slide number. Ordinals move whenever a
  slide is inserted; the checker verifies every cited `id` exists **and rejects a section that
  names a slide by number without one**. Keep the number for reading; the `id` is what is checked.
- Mark an omission inside a code block with the deck's comment span
  (`<span class="c">...</span>`), on its own line, at the point where the omission actually is.
  The checker reads those spans to decide where a block may skip; an ellipsis written as plain
  content is treated as content, not as a marker.

## Visual Design

- Preserve readable contrast and visible focus states.
- Design for a 16:9 projector viewport and verify a narrower viewport.
- Keep code samples large enough to read from the back of a room.
- Avoid decorative motion that competes with explanation; respect `prefers-reduced-motion`.

## Git

- Branch before editing; never commit directly to `main` or `master`.
- Commit format: `[TYPE] description`.
- Types: `FEAT`, `FIX`, `REFACTOR`, `TEST`, `CONSTRAINT`, `DOCS`, `HARNESS`, `PLAN`.
