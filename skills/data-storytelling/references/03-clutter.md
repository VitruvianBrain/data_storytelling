# Remove clutter without removing meaning

Source: Cole Nussbaumer Knaflic, *Storytelling with Data*, Chapter 3, “Clutter Is Your Enemy!”, PDF pp. 87–114 (printed pp. 71–98). PDF p. 91 begins the illustrated Gestalt examples, not the chapter. Chapter 4 starts on PDF p. 115. Figure locators below use PDF page numbers.

## Spend the reader's effort on the information

Cognitive load is the mental effort needed to take in new information. That capacity is limited. Extraneous load is work that consumes it without helping the reader understand: decoding default marks, tracing a remote legend, or figuring out which elements go together, for example. Perceived load matters even before actual decoding: if a slide looks exhausting, the reader may tune out without finding out how simple the message is. Reduce that perceived effort as far as you can without impairing the information people came for.

Clutter is space or attention spent without sufficient gain in understanding. Edward Tufte's data-ink ratio asks whether, other things equal, a higher proportion of the graphic can be devoted to showing data. Nancy Duarte's signal-to-noise framing asks what carries the intended message and what dilutes or distracts from it. Neither means “delete every non-data mark.” A currency symbol, a reference line needed for a decision, and a label that saves a lookup can earn their place. Conversely, hiding clutter is not limited to deletion: reorganizing the page or making many minor elements visually similar can turn a hard read into an easy one.

For each visible element, name what it does: show evidence, establish how to read it, indicate what belongs together, point to the takeaway, or supply necessary context. Delete elements that do not help, quiet elements that help but should not draw attention, and keep or strengthen cues the reader actually needs. Test the result as a whole; the smallest number of marks is not the goal.

## Use the six Gestalt principles as design tools

The chapter draws on early Gestalt work on how people find order in visual stimuli. These cues explain why a prominent line or frame is not always necessary and why an accidentally strong cue can group the wrong things.

### Proximity — closeness implies membership

Place related elements nearer to each other than to their neighbors. Use gaps between groups to do some of the work that rules or borders would otherwise do. Put a label close to the data or series it names, so the reader does not have to shuttle to a separate key.

- **Fig 3.1 (p. 91)** — Identical dots resolve into three clusters, without a line, frame, or color to separate them.
- **Fig 3.2 (p. 91)** — Dots in the first array are spaced to read down columns; those in the second are spaced to read across rows. The difference is spacing, not marker styling. Structure table spacing in the direction the reader needs to scan.
- **Test:** Ignore the text and ask which components seem to belong together. View the actual layout at delivery size; check that each direct label is clearly nearer its own mark than a neighbor's.

### Similarity — a shared appearance implies membership

Matching color, shape, size, or orientation can link marks even when some nearer marks differ. Set a visual property consistently when it carries meaning. This can guide horizontal scanning in a table without adding an outline around every row.

- **Fig 3.3 (p. 92)** — An arrangement of blue and gray dots shows grouping by color; a separate arrangement of gray squares and crosses shows grouping by shape.
- **Fig 3.4 (p. 92)** — Each row gives its dots a consistent blue or gray appearance, which moves the eye across the rows rather than down the columns. It demonstrates that a common appearance can take the place of row borders.
- **Test:** Check that items using a shared style really do share the intended meaning. If they do not, change style or placement so the signals stop disagreeing.

### Enclosure — a shared region implies membership

A common background or boundary tells the reader that its contents form a group. Use a light region if it already does the job; the signal does not require a prominent box.

- **Fig 3.5 (p. 93)** — An outline encloses some dots in one panel; light shading distinguishes a subset of dots in another. Both create a region that makes its contents read together.
- **Fig 3.6 (p. 93)** — A gray background behind the labeled forecast section separates it from the unshaded actuals while preserving the continuity of the drawn line. The shade encodes a phase of the data; it is not decoration.
- **Test:** Can a reader locate the boundary between the two states without guessing? If so, see whether a lighter enclosure does the same job. Do not remove a region that provides information just because decorative background fills are often removable.

### Closure — the mind completes a whole

Viewers can recognize a coherent shape or chart without a drawn boundary around every part. When a chart already reads as one object, remove the chart frame and decorative fill; use whitespace between it and nearby page elements if necessary.

- **Fig 3.7 (p. 94)** — Broken curved marks are perceived first as a circle, not as a collection of separate strokes.
- **Fig 3.8 (p. 94)** — A heavy frame and gray background are removed from one version of a line chart; the trace and axes still form a coherent figure, and the trace is more prominent.
- **Test:** Delete the frame or fill and ask whether the reader still knows what belongs to the chart. If adjacency to another panel is the problem, first try a clearer gap.

### Continuity — the eye follows the smooth path

The eye can follow an implied alignment or path without a literal line. Closure is about completing an object; continuity is about how a path travels or how elements line up.

- **Fig 3.9 (p. 95)** — An overlap can hide a shape. When the parts are pulled apart, the eye expects a complete upright rectangle behind the other shape, although disconnected pieces could have made the same visible marks. The eye favors the uninterrupted interpretation.
- **Fig 3.10 (p. 95)** — The vertical rule is removed from a horizontal bar chart. A clean edge where the bars still start together, with consistent whitespace between labels and bars, implies alignment without inking the rule. Removing the drawn rule does not remove the shared zero baseline.
- **Test:** Hide only the explicit guide. If the alignment no longer reads, fix the geometry or keep a subdued guide; don't leave it to the reader to infer an alignment that isn't there.

### Connection — a physical link implies membership

Viewers tend to pair marks that are physically joined. This generally overrides similarity in color, size, or shape, but is not usually stronger than enclosure. Darker or thicker connections can change the relative strength, so check the intended hierarchy. A connection is an assertion of a relationship; do not casually join unrelated observations.

- **Fig 3.11 (p. 96)** — Small example pairs show that linking marks can override matching hues, sizes, and shapes. A final panel pits the horizontal links against a common outline around the right-hand marks, exposing the competition with enclosure.
- **Fig 3.12 (p. 96)** — The same dots without and with connecting segments: once connected, the observed sequence becomes easier to follow.
- **Test:** With labels ignored, ask what the lines pair and what the enclosure groups. If the viewer sees the wrong relationship, change the cues rather than explaining the mismatch in a footnote.

## Make the page orderly

**Alignment.** Use a few consistent horizontal and vertical edges for text, graphics, and the white channels between them. The book generally avoids centered multiline blocks, which create irregular edges on both sides; use left or right alignment as the surrounding layout warrants. In a typical left-to-right scan without stronger cues, the eye starts at the upper left and moves across and down in one or more Z-like passes. Place the title and, when practical, axis titles and legend toward that entry point so the viewer meets the explanation before the data. Use guides or rulers in slide software; a temporary table can serve as an alignment jig if its rules are removed or made invisible in the deliverable.

**Orientation.** Avoid diagonal layout elements when a horizontal alternative works, especially rotated text and unnecessary leader lines. This is not a ban on slopes that represent changes in the data. The chapter cites Wigdor and Balakrishnan (2005): in their study reading rotated text at ±45° was on average 52% slower than ordinary text and at ±90° was 205% slower. Treat these as study results, not universal timings. Shorten labels, switch chart orientation, or reflow the layout before tilting text.

**Fig 3.13 (p. 97)** — Nonprofits chose up to three attributes they consider when selecting a service provider. The chart already has a clear point, a descending bar order, labels, and observations tied to the bars. The order is demonstration of results, content expertise, local knowledge, national reputation, affordability, prior work together, and colleague recommendation. Demonstrated results led; affordability and prior work, expected to matter more, were chosen less often. The clutter comes from the placement of elements: centered headings, notes and source text, slanted value ticks, and diagonal leaders crowd the figure.

**Fig 3.14 (p. 98)** — Same survey content, restyled. Title, question, annotations, and source now have clean left edges; the top value axis reads horizontally. Diagonal leaders are gone, and darker bars and bold phrases link the annotations to the relevant results while intervening space separates the chart and text. The up-to-three-response caveat stays. The lesson is to preserve a sound story and data while repairing the page arrangement.

**Whitespace.** Blank space is a pause that lets readers absorb the point and separate unrelated items. It does not have to be literally white. Do not add data because there is room. Leave margins clear, size visuals to the content rather than stretching them across the canvas, and allow space around the focal point. The book contrasts a dense run-on passage with a brief anti-pie statement followed by an imagined 15-second pause; the page itself separates the lines to enact the pause. A single important sentence or number can occupy a page by itself. Chapter 5 returns to whitespace and aesthetics.

## Use contrast to show what matters

Clear contrast tells readers where to start. Making everything distinct with unrelated colors, shapes, or emphasis does the opposite. Colin Ware's analogy in *Information Visualization: Perception for Design* (2004) is a hawk that's easy to notice among pigeons but harder to find when many kinds of birds fill the sky. Make the most important thing visibly different; make supporting comparisons quiet enough that they still work without competing.

**Fig 3.15 (p. 103)** — A retailer surveys customers, summarizes the results in a weighted performance index, and compares itself with five competitors. Higher is better. The five shopping dimensions run along the x-axis: Selection, Convenience, Service, Relationship, and Price. Distinctly colored and shaped points are identified by a legend below the plot. The retailer's blue diamond sometimes overlaps or sits behind other marks, so the reader has difficulty finding the very series the comparison is about.

**Fig 3.16 (p. 104)** — The redesign puts dimensions down the page and draws horizontal bars. It rescales the original index, which includes negative values, to positive values because this specific message is about relative performance rather than absolute levels. The numeric scale is intentionally omitted; longer bars mean better performance. The retailer is first in each group and blue, with the five competitors in gray beneath it in a fixed order explained in the left key. Groups are sorted by the retailer's score, allowing a quick scan of its blue bars across groups followed by comparison with the gray bars within a group. Blue rank labels appear right after each blue bar. Price leads (rank 1 of 6), Convenience comes next (2 of 6), Relationship is lower (4 of 6), and Service and Selection both trail the field (6 of 6). No causal claim is needed. The price of this design is that finding one specific competitor takes more effort. Accept that only if competitor identity is secondary; if it is the job, make the identity more evident or choose a separate view. Do not rescale away an index's meaningful zero or hide magnitudes when readers need them.

**Not all repetition is clutter.** A title that says figures are in US dollar millions does not relieve values of their useful local cues. Keep dollar signs or percentage symbols with their values and grouping commas in large numbers as appropriate. These can make the values easier to read without forcing readers to remember the unit from a distant title. Remove meaningless decimal padding, not the precision or units the decision requires.

## Work through a chart one layer at a time

The running example is a manager considering a request to replace two IT staff who left. The team receives and processes technical support tickets. Comparing monthly incoming and processed volumes over one calendar year shows a gap opening later in the year and gives the manager evidence to examine when building a hiring case. A volume gap alone does not establish that the staff departures caused it. These six steps change the presentation, not the data.

**Fig 3.17 (p. 107) — Starting point.** The received line uses blue diamonds, the processed line red squares. A rectangular frame, horizontal gridlines, trailing `.00` on the y-axis, full month names on a diagonal, and a legend below the chart all compete for attention. There are no point-value labels to remove; the numeric text is on the axis.

1. **Fig 3.18 (p. 108) — Remove the surrounding frame.** The chart remains a whole (closure). Separate it from other page elements with whitespace if needed. The gridlines, distinct point markers, and lower legend are still present at this stage.
2. **Fig 3.19 (p. 109) — Remove gridlines.** Without the horizontal mesh, the two traces stand out against the background; the axes remain. If the reader actually needs to trace a point to the scale or a grid helps them process the values, keep thin light-gray guides that do not compete.
3. **Fig 3.20 (p. 110) — Remove routine point markers.** The lines already encode the monthly data. Diamonds and squares disappear from the traces and their legend swatches. This is not a ban on markers: give each retained marker a job instead of accepting it as a default.
4. **Fig 3.21 (p. 111) — Simplify tick labels.** Display whole ticket counts without trailing zeros after a decimal point; use short month names so they fit horizontally. The underlying scale and monthly spacing remain, and the legend is still below the plot.
5. **Fig 3.22 (p. 112) — Put series names next to the lines.** Drop the distant legend and place the shortened names Received and Processed immediately to the right of their respective endpoints. The text is still black in this version. Proximity does the linking and replaces repeated trips to the key.
6. **Fig 3.23 (p. 113) — Match label and line colors.** The Received label becomes blue and Processed becomes red, to match the lines. Similarity reinforces proximity. The immediate task here is matching names to series; this isn't yet the final choice of focal color for a hiring story.

**Fig 3.24 (p. 114) — Compare before and after.** The original, boxed and legend-driven chart is on the left; the quieter version with horizontal labels and direct, color-matched series names is on the right. The same data are easier to access. The chapter explicitly treats this as an intermediate result: the next lesson directs attention to the evidence that supports the message.

## Operational tests before publishing

Use these checks to apply the chapter's principles to a new visual.

1. **First-glance test.** At the real delivery size, ask an uncoached reader where they looked first, what they think they are seeing, and whether it looks like work to read. A border, grid, ornament, or competitors' series shouldn't be the first thing they notice if something else carries the story.
2. **Subtraction test.** Temporarily hide each rule, fill, marker, or label in turn and try the intended reading task. Remove what changes nothing, soften what helps only as a guide, and restore what prevents a wrong reading or costly lookup. Keep useful notation and any meaningful precision. Check that the same observations, scale, unit, and source caveats survive a purely presentational edit.
3. **Grouping and lookup test.** Ask which marks form a group and which label names each series without asking the reader to search a legend. Compare the answer with the intended grouping. When proximity, similarity, enclosure, or links disagree, fix the strongest misleading cue.
4. **Page test.** Check actual alignment, clear margins, horizontal reading, and space between related blocks. Ask whether the reader encounters the information needed to decode the figure before the figure requires it. Verify that blank space creates separation or emphasis instead of inviting unrelated material.
5. **Hierarchy and trade-off test.** Ask for the main comparison and then a secondary one. The primary should be easy to spot; the secondary should remain available if required. If quieting or grouping the context makes a required detail disappear, restore its cue or show it separately. Decide what to emphasize after cleanup; a tidy figure is not yet a takeaway.
