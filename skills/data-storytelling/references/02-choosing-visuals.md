# Choose a visual that makes the comparison easy

Source: Cole Nussbaumer Knaflic, *Storytelling with Data*, Chapter 2, “Choosing an Effective Visual,” PDF pp. 51–85 (printed pp. 35–69). PDF p. 86 is blank. The page numbers beside the figures below are PDF page numbers.

## Start with the reader's task

Specify the audience and what they should learn before opening the chart menu. Ask what the reader will actually do: remember a number, find their own exact value, spot high and low cells, judge a relationship, follow a trend, compare categories, inspect a mix, or reconcile a change. Several displays can be valid. Prefer the one that makes this task easiest for this audience. Familiar forms are useful precisely because people can spend their effort on the data instead of decoding the display.

| Reader task | Start with | What to watch for |
| --- | --- | --- |
| Remember one or two values | Prominent number or short sentence | Keep the unit, referent, timeframe, and a meaningful comparison if needed. |
| Look up exact values; find a personal row; read several units | Table | For a talk, show the key comparison instead and point to the full table if needed. |
| Find high or low values in a grid while preserving lookup | Heatmap | Use saturation to show magnitude and explain the scale. |
| Judge how two quantitative measurements vary together | Scatterplot | Plot a point per observation; make the comparison of interest discoverable. |
| Follow a sequence through time or another continuous dimension | Line | Make time spacing honest; use a band when a range matters. |
| Compare the direction and size of change for several groups between two points | Slopegraph | Test for overlapping lines and labels; emphasize a particular series only if that addresses the question. |
| Rank or compare categorical values | Bar | Use a zero baseline, a deliberate order, and a layout that makes the intended comparisons adjacent. |
| Compare totals and see their makeup; or compare proportional mixes | Stacked bar | Most interior segments lack an aligned baseline. Normalize only for a composition task. |
| Account for how an opening quantity became a closing quantity | Waterfall | Make additions and deductions legible and reconcile endpoints. |
| Fit vastly different sizes into a small space | Consider square area | Area is harder to judge than length; label magnitudes and encode area honestly. |

**Fig 2.1 (pp. 52–53)** — Knaflic used these twelve forms across more than 150 workshop and consulting visuals in one year. Page 52 contrasts one oversized number, an exact-value table, and the same type of grid colored by value, alongside isolated scatter points, one connected time-like trace, and several lines between two columns of endpoints. Page 53 adds vertical and horizontal bars, their two stacked counterparts, a waterfall with floating steps, and a square grid with a smaller area picked out in color. This is a practical toolkit, not a catalog of every valid visual. The chapter treats “chart” and “graph” interchangeably; its graph families are points, lines, bars, and area.

## Text, tables, and heatmaps

- **Use the numbers themselves for a small message.** A dominant value plus a few words can do more than two bars, especially if the reader will still have to read both values from labels. Keep the underlying levels if collapse to a percentage change would hide the starting and ending magnitude. A large relative change can be uninformative without both levels.
- **Reserve tables for reading and lookup.** They can serve a mixed audience whose members need different rows or columns, or whose metrics have different units. Unlike a graph processed visually, a table generally requires reading and comparing one cell at a time. In a live presentation it competes with the speaker; extract the finding for the slide, and link or refer to the full table in an appendix when it is still needed. This is also a useful test in a report: if the point warrants a different visual, show that point where it belongs. Make the data more prominent than the furniture. Use subdued rules only where they improve legibility, or use whitespace for separation. The book points to Stephen Few's *Show Me the Numbers* for more on tables.
- **Use a heatmap to put lookup and pattern in one view.** Cell color can supplement or replace numerals. In the example, more saturated blue means higher. Include a key for how to read the color encoding, even when the exact values are printed. Conditional formatting can do the coloring; the key and its meaning are still the designer's responsibility.

**Fig 2.2 (p. 54)** — A chart adapted from an April 2014 Pew Research Center report uses two bars, with values placed above them, to show the share of children under 18 with a married stay-at-home mother and working husband: 41% in 1970 and 20% in 2012. The two values require a comparatively large block of chart and supporting text; the outside labels can also weaken the visual impression that the latter share is less than half the former.

**Fig 2.3 (p. 55)** — The makeover makes 20% the large teal entry point, with the population, 2012 date, and 1970 comparison in supporting text. The function is to make the latest share memorable without losing the comparison. “Down more than half” alone would hide the levels; this example is about a share of children, not a count.

**Fig 2.4 (p. 57)** — Three versions of one mixed-unit table go from a heavy boxed grid to light rules to minimal dividers. The progressively quieter structure makes the numbers easier to locate without changing them.

**Fig 2.5 (p. 58)** — The plain table and blue-saturation heatmap show the same grid of percentages. The second keeps the cell numbers, adds a low-to-high key, and makes the extremes, 11% and 58%, easier to find without mentally ranking the entire grid.

## Points and lines

**Scatterplot.** Put one quantitative measure on each axis to see whether there is a relationship, what it looks like, and where observations stand out. Business audiences may be less accustomed to this form than scientific audiences; tell the reader what each axis means and direct attention to the region relevant to the question.

**Fig 2.6 (p. 60)** — For a bus fleet, monthly miles driven are on the horizontal axis and cost per mile on the vertical. A darker dot labeled AVG supplies a reference amid the muted observations, but the chart does not distinguish individual above-average observations.

**Fig 2.7 (p. 61)** — A dashed horizontal line extends the average reference across the plot. Orange points mark above-average observations while the comparison points stay gray. In this sample, cost per mile tends to exceed the average below roughly 1,700 or above roughly 3,300 monthly miles. Treat that as a description of the sample, not a causal or universal cutoff.

**Line graph.** Connect points when the dimension supports continuity, commonly time. A line implies a relationship through the space between points; don't join unrelated categories. Use consistent time intervals on an evenly spaced axis. Equal gaps between decades and then between years falsely imply equal amounts of elapsed time. If the line is a summary or forecast estimate, a subdued band can show a meaningful range around it; name the range for what it is (e.g., observed min–max vs. a confidence interval). Unlike a bar, a line encodes position rather than length from a baseline. A nonzero minimum is possible, but make the scale visible and avoid zooming so far that small variations look consequential.

**Fig 2.8 (p. 62)** — One, two, and multiple lines on the same monthly layout demonstrate how a single trajectory becomes a comparison among trajectories. A blue series remains distinguishable from the gray context in the multi-line versions.

**Fig 2.9 (p. 63)** — Passport-control waits across 13 months: a dark average line inside a gray observed min–max band, with the boundaries and the average identified and the last average marked. The spread is visible without competing with the average; the band is not presented as forecast uncertainty.

**Slopegraph.** Choose it for exactly two periods or comparison points when the audience needs direction and size of change across groups. On a common vertical scale, the endpoints show levels and the slopes show which direction—and how far—each group moved over the same horizontal span. The gain over a table is that the reader does not have to calculate direction mentally. A tangle of overlapping lines or labels can defeat the approach. One quieter context layer with a single emphasized series sometimes salvages it; if the full set of comparisons must be clear and still isn't, choose another display. The book points to `storytellingwithdata.com/slopegraph-template` for an Excel starting point.

**Fig 2.10 (p. 64)** — Employee feedback across 2014 and 2015: each survey category has two labeled percent-favorable endpoints and a connecting segment. Several lines cross, but one can see the levels and directions together.

**Fig 2.11 (p. 65)** — The same survey emphasizes Career development in orange, including its endpoint values (49% to 33%), and leaves the other series in gray for context. Describe it as the notable decline, not the only drop: the figure also shows Work environment dipping from 76% to 75%, despite the prose calling the emphasized decline the only one.

## Bars: baseline, spacing, order, and variants

- **Start length at zero.** People judge bar endpoints and lengths from a common baseline; cropping the baseline changes the apparent ratios even when the data labels are correct. A zero baseline is required for horizontal and vertical bars alike, even if the corresponding scale is not printed. Do not manipulate a scale to make the argument look stronger: one reader who spots the distortion can reasonably distrust the rest of the analysis.
- **Choose axis ticks or direct numbers based on the task.** For the broad pattern, keep a subdued axis. If exact values matter, label the marks themselves and usually remove redundant ticks. Keep the baseline or scale visible when it has an explanatory job, as in the tax-rate demonstration. An omitted axis is not permission to truncate the plotted lengths.
- **Make bars wider than their normal gaps as a starting point, not a rigid ratio.** Excessively thin bars are weak marks; excessively wide bars encourage comparing filled area instead of length. Use group spacing to tell readers what belongs together, then arrange the categorical hierarchy so the comparison that matters happens inside or between the appropriate groups. Added series make it harder to follow any one series.
- **Order categories deliberately.** Use a meaningful built-in sequence when it helps (e.g., successive age bands). Otherwise sort or group to serve the message: if the largest is the first thing the reader should see, consider descending order; if the smallest is central, consider ascending. In the usual left-to-right reading pattern described in the chapter, a horizontal chart puts labels before values and the top group will often be encountered first. Horizontal is especially useful for long category names; vertical columns are a familiar choice when labels fit. Chapter 9, case study 3, expands on order.

**Fig 2.12 (p. 66)** — The Fox News graphic about the scheduled expiration of the Bush tax cuts shows a current 35% top rate and a 39.6% rate for January 1, 2013. The right-hand axis starts at 34%, so the visible heights are 1 and 5.6 percentage points above that cutoff. The taller bar looks 460% larger, whereas the rate rises by 4.6 percentage points, about 13% relative to the starting rate.

**Fig 2.13 (p. 67)** — Side-by-side renderings isolate the 34%-vs.-0% baseline effect. The corrected version moves the scale to the left, places the values in the bars, and retains the scale specifically so the reader can see the zero start.

**Fig 2.14 (p. 69)** — The same vertical bars at thin, thick, and intermediate widths show the trade-off between too much empty space and bars so broad they read as areas.

**Fig 2.15 (p. 70)** — One bar, then two side-by-side bars, then several within each category. The repeated gaps cue the category grouping; notice how quickly the reader has more work as the number of comparison series rises.

### Stacks

Use an absolute stack when total size and composition are both useful; use a 100% stack when the relative mix is the question. A reader can compare overall totals in an absolute stack and see the makeup inside a category, but only the component at the common base is easy to compare across varying stacks. A busy default palette adds another problem. If a middle segment is the main story, consider a display that gives it a shared origin. For a normalized chart, consider unobtrusive absolute totals or a footnote when knowing the denominators affects interpretation.

**Fig 2.16 (p. 71)** — Two views of stacked columns emphasize different segments: the bottom segments align on one baseline and are easy to compare; the highlighted segments farther up start at different heights and are hard to compare. The total-height question and the component-length question are different.

**Fig 2.18 (p. 73)** — Horizontal examples with one, two, and multiple bars per category. Names sit to the left of the values; in grouped versions the viewer encounters the category first and sees neighboring series together.

**Fig 2.19 (p. 75)** — Five survey-item rows each span 0–100%, with ordered choices from Strongly Disagree through Neutral to Strongly Agree. The outermost negative and positive segments have reliable left and right comparison anchors respectively. That does not make the interior segments equally easy to compare.

### Waterfalls

Use a waterfall to unpack components that are hard to see in a stack, or to reconcile opening balance, successive increases/decreases, and closing balance. In the latter use, make the two totals read as totals and intermediate bars read as changes from the running level. With no native chart, the book suggests using a stacked chart whose first series is invisible to float the visible change bars; `storytellingwithdata.com/waterfall-chart` is its Excel example. Compute offsets from the running balance and verify direction, rather than dragging the steps into place by eye.

**Fig 2.17 (p. 72)** — The 2014 headcount example starts at beginning headcount, steps up for hires and transfers in, steps down for transfers out and exits, then ends at closing headcount. More people transferred out than in, but hiring more than made up the difference in the overall headcount, which grew 16%. The floating increments explain the change; the grounded end columns show the two levels.

## Area, novel charts, and infographics

Area is a weak default for precise comparisons because the reader must judge quantity across two dimensions. A square-area display can be compact for values on very different scales; make the filled **area**, not the side length, proportional to value and label the magnitudes so the reader need not estimate them.

**Fig 2.20 (p. 76)** — Nested colored squares on a unit grid represent 100 phone screens, 25 onsite interviews, and 9 offers. Labels explain the successive subsets. The example uses two dimensions to fit all three stages, not to ask the reader to estimate an unlabeled area.

Master familiar forms before reaching for an unfamiliar one. If a novel form clarifies the message, budget extra work to explain how to read it. An infographic is still an information display: identify the audience and the intended knowledge or action first. Oversized numbers, cartoon elements, or a stack of related facts do not on their own make a useful data story. Effective journalism, such as examples in *The New York Times* and *National Geographic*, illustrates the informative end of the range.

## Avoid forms that make readers work unnecessarily

### Pies, donuts, and decorative depth

A pie preserves the idea of one whole, but asks readers to compare angles and areas. Close slices are hard to order; wider differences may be visible without being quantifiable by eye. Adding percentages makes people read the answers rather than fixing the encoding; removing perspective corrects one distortion but does not fix those comparisons. Try ordered horizontal bars from a common baseline and note the total if the whole matters. Keep a natural category order if appropriate. Ask why the pie is worth keeping before using it; it is not a first choice. Chapter 9, case study 5, offers other replacements. A donut shifts the hard comparison to curved arc lengths: avoid it.

Decorative 3D has no place in a one-dimensional chart. It adds floor and side panels, distorts apparent size, and can hide exactly where a mark should meet its scale. Only consider depth if you genuinely need to encode a third dimension, and check carefully that the audience can still read it.

**Fig 2.21 (p. 78)** — Four supplier shares in a tilted, exploded pie without segment values. Supplier B at the front appears largest because the perspective makes near segments look larger and distant ones smaller.

**Fig 2.22 (p. 79)** — Values added to the same pie expose the mistaken ranking: B is 31%, smaller than A. The numbers repair the ranking for readers who look them up; the shape still misleads.

**Fig 2.23 (p. 80)** — Shared-baseline horizontal bars sort the same suppliers by share, with A first and B next. Direct percentage labels and a separate 100% total note help retain the part-to-whole context without resorting to slices.

**Fig 2.24 (p. 81)** — A flat ring highlights two arc paths for comparison. Its purpose is to show that removing the center still leaves an encoding people cannot easily quantify.

**Fig 2.25 (p. 82)** — Perspective columns for counts, with side/floor guides, make January and February's one issue each look closer to 0.8 if traced visually to the y-axis. The chapter attributes the behavior in this Excel example to an invisible tangent plane used to map the bar to the axis. Correct values in the file do not ensure correct visual reading.

### Secondary y-axes

Different units do not require a second scale on the right. Overlaying series forces the reader to match marks to scales and can suggest a relationship that has not been established. If individual numbers drive the story, remove the secondary scale and label that series next to its marks; label both series if that serves the task and does not crowd the visual. If trends drive the story, align separate charts vertically on the same horizontal time axis, with separate left-side y-axes and units. Matching each axis to its series by color is possible, but the chapter generally advises against it: it spends color on decoding, and the ambiguous visual association may remain.

**Fig 2.26 (p. 83)** — Quarterly revenue columns and a salesforce-size line share an x-axis. Revenue in millions is on the left scale and the number of employees on the right; the reader has to map each set of marks to its unit and scale.

**Fig 2.27 (p. 84)** — The left redesign labels employee counts by the line points and revenue inside the bars, without either y scale. The right redesign separates the salesforce line above the revenue bars into two aligned charts with their own left-side scales and shared quarter positions. The first is for exact values, the second for trends; neither visual establishes a relationship between the metrics.

## Operational tests before committing to a display

Use the chapter's reader check and these practical extensions to catch failures in the draft.

1. **Reader test.** Show it without coaching to a colleague who resembles the audience. Ask where they looked first, what they saw, what they concluded, and what they still want to know. Compare their answer with the planned takeaway; test a simpler form if they report decoding the view instead of reading the data.
2. **Lookup or pattern test.** Ask for a specific value when the job is lookup, or the biggest change or clearest contrast when the job is pattern recognition. Check that the necessary units, time frame, labels, and key are close enough to use. For two headline values, try the sentence alone. For a live table, listen for whether the reader can still follow the speaker.
3. **Geometry test.** Check zero on every ordinary bar value scale, including when hidden; compare actual lengths against their values. Check that equal distances on a time axis represent equal durations, that forecast/range labels match the statistic, and that endpoint scales in a slopegraph are consistent. If using squares, compare their areas, not their side ratios. Inspect at final size for collisions and tilted labels.
4. **Comparison test.** Ask which values the reader compares within a group or against a shared origin. If they need a floating stack segment, overlapping slopes, or closely sized pie slices, try a form with aligned marks. When reading percentages of groups, have them state what each denominator represents and whether unequal totals matter. Check that waterfall starting value plus signed changes equals the end.
5. **Inference test.** Ask what the visual makes the reader believe about size, change, and association. Fix cropped lengths or exaggerated trends, and don't imply a causal connection just because two series line up or a sample shows a pattern.
