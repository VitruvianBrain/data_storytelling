---
name: data-storytelling
description: >-
  Creates and reviews data stories, charts, graphs, tables, dashboards, analytical reports,
  infographics, slides, and data presentations using Cole Nussbaumer Knaflic's Storytelling
  with Data. Use for chart selection, "make this chart better," visual makeovers, executive
  briefings, action titles, annotations, storyboards, or turning analysis into a clear recommendation.
---

# Data storytelling

Turn analysis into a clear claim and a useful decision. The chart supports the story; it does not have to tell the whole story alone. This is a practical implementation of the six lessons in *Storytelling with Data: A Data Visualization Guide for Business Professionals* by Cole Nussbaumer Knaflic.

## Choose the mode

- **Explore:** Help people investigate and discover. Preserve access to meaningful series, detail, and comparisons; do not use selective emphasis to imply that there is already one answer. Change to explanatory mode when the evidence and decision are clear.
- **Explain or redesign:** Follow the six steps. Match the size of the response to the work: for a one-chart review, identify the main mismatch, propose or make the fix, and check its effect. For a deck or report, also build and test the narrative.
- **Plan without evidence:** Draft a conditional headline, storyboard, or visual specification. Clearly mark missing inputs and placeholders. Do not invent findings, data points, quotations, source details, or numeric labels.

## Six steps

### 1. Understand the context
Identify **who** can act, **what** they should know or do, and **how** evidence can help. Establish their knowledge, incentives, resistance, and relationship to the presenter. Decide whether this is live, self-serve, or a hybrid, and set a fitting tone. For a deck or report, write a three-minute version without slides, then a **Big Idea**: one complete sentence that states a point of view and what's at stake. Storyboard message headlines before building slides. For a single chart, start with the one-sentence takeaway or the comparison the reader needs. Examine evidence that weakens or qualifies the story; don't hide it. If an explicit recommendation is inappropriate, offer concrete options or frame a discussion.

### 2. Choose a visual that answers the question

- One or two numbers → prominent text with the appropriate comparison. Exact lookup or mixed units → table; add a labeled intensity scale if patterns matter too.
- Two quantitative measures → scatterplot. Trend at meaningful, consistently spaced intervals → line; two dates across categories → consider a slopegraph if crossing and labels are manageable. Do not connect unrelated categories.
- Category comparison → bars anchored at zero; horizontal for long labels or a ranked list, vertical when it fits the ordering or groups. If the task is trend or comparison, avoid a legend full of series. If the task is total plus composition, use a stack and prioritize segments at a common baseline; if it's share, consider 100% stacked bars and preserve important changes in totals nearby. For start + signed changes = end, consider a waterfall.
- Prefer aligned position or length for accurate comparisons. Try text, bars, or a slopegraph instead of pie or donut charts; avoid decorative 3D and dual y-axes. Try direct labels for exact values, or aligned separate panels for two trends with distinct units. Label a nonzero line scale clearly and don't overzoom.

### 3. Remove clutter without removing meaning
Remove redundant frames, heavy gridlines, default markers, repeated legend lookups, and needless precision. Keep necessary units, baselines, dates, source notes, uncertainty, and context. Align text and plots, use readable horizontal labels, and leave space. Use proximity or direct labels to do the comparing work for the reader. Choose axis labels for approximate trend reading; prefer direct values when exact numbers are the task. Avoid showing both by default, but retain the scale when it is needed to interpret the picture.

### 4. Focus attention intentionally
Begin in muted tones; reintroduce emphasis only where it supports the claim. Use color, intensity, size, weight, position, or selected marks to make the desired reading order clear. Pair color with words, shape, or position where needed. Keep color meaning stable. In a live walkthrough, reveal different messages with successive views of the same stable chart; for a self-serve document, make the final reading path explicit in the artifact. Ask what attracted attention first; if it isn't the intended point, make another pass.

### 5. Design for use
Make the right action obvious. Give charts meaningful titles and name axes unless there is a good reason not to. Put takeaway headlines and annotations near the evidence. Use plain language, consistent formats, aligned edges, and room around the important parts. Put useful detail behind the main story (e.g., appendix) when the main audience doesn't need it immediately. Treat visual appeal as part of usability. When people prefer a familiar but weaker chart, explain the benefit, compare alternatives, or ask a reader to think aloud; diagnose real design problems as well as resistance.

### 6. Tell the story
Set the situation and stakes; use comparisons, options, or consequences to explain the gap; end with the action or decision. Make the audience the main actor. Lead with the answer if the audience needs it immediately; build to it if context or trust needs to come first. Repeat the central message deliberately, not every number. For live talks, put the spoken transitions in notes and rehearse. For self-serve reading, include the evidence, definitions, and caveats someone needs without you. Check **horizontal logic** (headlines alone tell the story), **vertical logic** (each page proves its headline), then reverse-storyboard and ask a new reader to recount the takeaway and next step.

## Deliver and check

1. **Match the request.** For a review: give the main issue, the revised chart or chart specification, and any material trade-off. For a new story: give the Big Idea, ordered headline storyboard, relevant visuals or specs, and a closing action. For a live deck, separate speaker notes and appendix from projected slides.
2. **Check the evidence.** Values, units, denominators, groups, time windows, scale and sort order agree with the source. Distinguish observed, forecast and assumed values. Preserve material counterevidence; do not turn an association or a before/after comparison into a causal claim by design or wording. If a necessary value or comparison is unavailable, state the gap.
3. **Check what the reader sees.** The visual makes its intended comparison easy; the takeaway, benchmark, and qualifications can be found; labels are readable at output size and don't collide. Review the rendered result when available. Ask a reader to say what they saw first, what conclusion they drew, and what they would do next.

## Open the references you need

- [01 — Context and introduction](references/01-context.md): brief, Big Idea, storyboard, and three opening redesigns.
- [02 — Choosing visuals](references/02-choosing-visuals.md): encoding decisions, chart types, and misleading defaults.
- [03 — Clutter](references/03-clutter.md): cognitive load, Gestalt principles, alignment, contrast, and a six-pass cleanup.
- [04 — Attention](references/04-focus-attention.md): memory, visual signals, hierarchy, color, size, and page position.
- [05 — Design](references/05-design.md): affordances, accessibility, aesthetics, and acceptance.
- [06 — Model visuals](references/06-model-visuals.md): five examples dissected as implementation recipes.
- [07 — Storytelling](references/07-storytelling.md): setup, conflict, resolution, sequencing, and narrative checks.
- [08 — End-to-end redesign](references/08-end-to-end-example.md): the complete pricing example.
- [09 — Case studies](references/09-case-studies.md): dark backgrounds, animation, ordering, spaghetti graphs, and alternatives to pies.
- [10 — Final thoughts and recap](references/10-final-thoughts-and-recap.md): practice and building capability in a team.
- [Reading list](references/reading-list.md): works cited in the book's bibliography.
- [Application checks](references/application-checks.md): original practice scenarios and acceptance criteria; not examples from the book.
