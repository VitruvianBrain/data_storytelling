# Data storytelling — full guide

Use this workflow for the user's chart, slide deck, report, or data presentation. Work with the evidence and tools actually available. If you cannot inspect or render a visual, say so and provide a specification or storyboard; do not claim to have generated or checked it. No external files or integrations are required to apply these instructions.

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

## References

- [01 — Context and introduction](#reference-01-context): brief, Big Idea, storyboard, and three opening redesigns.
- [02 — Choosing visuals](#reference-02-choosing-visuals): encoding decisions, chart types, and misleading defaults.
- [03 — Clutter](#reference-03-clutter): cognitive load, Gestalt principles, alignment, contrast, and a six-pass cleanup.
- [04 — Attention](#reference-04-focus-attention): memory, visual signals, hierarchy, color, size, and page position.
- [05 — Design](#reference-05-design): affordances, accessibility, aesthetics, and acceptance.
- [06 — Model visuals](#reference-06-model-visuals): five examples dissected as implementation recipes.
- [07 — Storytelling](#reference-07-storytelling): setup, conflict, resolution, sequencing, and narrative checks.
- [08 — End-to-end redesign](#reference-08-end-to-end-example): the complete pricing example.
- [09 — Case studies](#reference-09-case-studies): dark backgrounds, animation, ordering, spaghetti graphs, and alternatives to pies.
- [10 — Final thoughts and recap](#reference-10-final-thoughts-and-recap): practice and building capability in a team.
- [Reading list](#reference-reading-list): works cited in the book's bibliography.
- [Application checks](#reference-application-checks): original practice scenarios and acceptance criteria; not examples from the book.

## Reference 01-context

### Context before charts

Source: Cole Nussbaumer Knaflic, *Storytelling with Data*, Introduction (PDF pp. 17–33) and Chapter 1 (PDF pp. 35–49). The PDF page index is one-based; subtract 16 for the corresponding printed pages in the main text.

#### What goes wrong before the work starts

People learn mathematics and language separately, while telling a story with numbers requires both. As more people gain access to data and chart tools, it gets easier to publish a confusing visual. A tool cannot know the reader, the stake, or the conclusion. Software fluency helps you execute, but it does not replace judgment. The author draws on credit-risk work, Google People Analytics (including Project Oxygen), and teaching. This is a tool-independent method, even though many of the book’s charts were made in Excel.

**Fig 0.1 (PDF p. 17).** A montage of ineffective graphs sets up the problem: familiar software outputs, heavy decoration and color, legends and dense displays, but no clear instruction about what matters.

##### Three opening transformations

- **Fig 0.2 → Fig 0.3 (PDF p. 20), service tickets.** Replace the default paired monthly bars, relatively loud colors and legend with two directly labeled lines. Keep the line for work completed prominent. Annotate that two people left in May, volumes were almost matched for the next two months, and the team fell behind as incoming volume rose in August. Tell the reader up front that the ask is to approve two full-time hires to replace departures. Cite the dashboard and offer the underlying workload and headcount analysis rather than putting it all on the page. Chapters 3–5 explain the design in stages.
- **Fig 0.4 → Fig 0.5 (PDF p. 21), science survey.** Replace the two pies and their color keys with five pairs of **vertical bars**, ordered from bored to excited. Keep the before bars gray, the after bars blue, and make the positive after responses the strongest blue. The bar labels provide exact percentages. The largest before response was “OK” (40%, a plurality); positive responses sum to 44% before and 68% after. The book’s annotation calls the 40% a majority, but the plotted values support “largest category,” not “majority.” The source note gives 100 students and a 100% response rate for both surveys. A pre/post shift supports a descriptive headline; these marginal totals do not establish which individual children changed answers.
- **Fig 0.6 → Fig 0.7 (PDF p. 22), retail price.** Replace a crowded collection of year-colored bars with gray trajectories labeled by product and an action headline in blue. A shaded $150–$200 horizontal band and label show the proposed range; a dark-blue point and `AVG` label at the right show the latest average of $223. The band is not an uncertainty interval and the average is not a time series. Chapter 8 shows the full process and builds this final overlay.

#### Decide whether you are exploring or explaining

- **Exploration:** Look for patterns, anomalies, and explanations. Inspect multiple slices or hypotheses. Think of opening many oysters to find a few pearls. An exploratory view can be useful to its intended analyst; that alone does not make it the right view for a decision.
- **Explanation:** Decide what the target audience needs to understand, then communicate the meaningful findings with context and relevant evidence. Do not send the audience back through all the exploratory views to prove that you did the work. Make supporting detail available where useful. Do not cut conflicting evidence that changes what a reasonable reader would conclude.

#### Work through who, what, and how

| Question | What to decide |
|---|---|
| **Who?** | Name the decision maker or specific reader. What do they already know, trust or doubt? Is this your first encounter? Will they need to understand the method before they trust you? Treat them as the main actor. Split communications by audience when they have different needs or authority. |
| **What?** | State the understanding, decision or action you need. Use a verb: approve, choose, adopt, investigate, reduce or discuss. Don't assume the audience will interpret your work for you. If an explicit recommendation is inappropriate, present tangible options or useful next steps. |
| **What format and tone?** | Say whether interpretation will be guided, independent, or a mix. Decide on the desired tone (e.g. urgent, celebratory, clinical). Do this before choosing how much detail to show or how forcefully to style it. |
| **How?** | Select the data that supports the point, and allow for relevant objections and checks. Consider evidence the audience already knows, evidence that needs explanation, and evidence that may limit the apparent result. |

**Fig 1.1 (PDF p. 40), communication continuum.** The hand-drawn diagram places live delivery on the left and a written document or email on the right. Two unnumbered curves cross as presenter control falls and the need for explicit detail rises; a dashed line marks the hybrid “slideument.” At the live end, the presenter controls sequence and speed and can answer questions; at the written end, the reader controls the path and needs enough detail to interpret the contents independently. Identify the main use of a hybrid. A live slide should reinforce what you say, not serve as your script; write notes separately, rehearse aloud including transitions, and try a dry run with someone else.

##### Elicit missing context

1. What background is essential? Who can make this decision, what do they know, and what predisposes them for or against the message?
2. Is the evidence available and familiar? Where is the case weakest, and what counterevidence should it address?
3. What counts as success? If the meeting were cut short or you had only one sentence, what would you say? The last two questions are especially useful for cutting material and shaping the final message.

##### Prepare three progressively richer versions

1. **Big Idea:** Use Nancy Duarte’s criteria: a distinct point of view, what is at stake, and a complete sentence. Avoid an interchangeable label such as “Summer program results.” Name what the result means or what the reader can do.
2. **Three-minute story:** Explain the essential situation, evidence and conclusion without slides. A prepared short version survives a shortened agenda, impromptu questions, or a chance conversation. Start with this longer version if it is easier, then distill it to the Big Idea.
3. **Storyboard:** Sketch one unit of meaning per card. Try alternative orders and cut weak links while edits are cheap. Start with removable notes, paper or a whiteboard; postpone detailed software work until the underlying story makes sense. Ask the requester to react to the outline while it is still easy to change.

##### Walkthrough: the summer science pilot

The book reframes the same analysis for different readers. Past parents, potential students and their parents, fellow teachers, and the budget committee would not all get the same message or ask. For the committee, the request is funding to keep the pilot running. Show the before/after survey; do not make up the amount of the funding request. The longer story starts with the difficulty of getting incoming fourth-graders to engage with science, describes the pilot's early exposure for elementary school children (mostly second- and third-graders in this example), notes the shift in expressed interest, and recommends continuing and expanding the program.

**Fig 1.2 (PDF p. 49).** The yellow notes form a two-row, three-column outline: define the attitude problem; illustrate it with assignment grades over the school year; consider options including a pilot; explain the pilot and its goals; show the pre/post evidence; recommend expansion and ask for funding. The notes are a plan for what to communicate, not additional data. The example ends with the recommendation; moving it up front is an option if the reader will otherwise miss the point.

#### Brief to use on a real request

Fill in: **decision maker → their stakes and likely questions → decision or action → strongest comparison → material caveat → tone and medium → Big Idea → headlines in order**. Leave an explicit blank for an unknown fact. If the evidence does not justify the original conclusion, revise the Big Idea before designing the chart.

## Reference 02-choosing-visuals

### Choose a visual that makes the comparison easy

Source: Cole Nussbaumer Knaflic, *Storytelling with Data*, Chapter 2, “Choosing an Effective Visual,” PDF pp. 51–85 (printed pp. 35–69). PDF p. 86 is blank. The page numbers beside the figures below are PDF page numbers.

#### Start with the reader's task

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

#### Text, tables, and heatmaps

- **Use the numbers themselves for a small message.** A dominant value plus a few words can do more than two bars, especially if the reader will still have to read both values from labels. Keep the underlying levels if collapse to a percentage change would hide the starting and ending magnitude. A large relative change can be uninformative without both levels.
- **Reserve tables for reading and lookup.** They can serve a mixed audience whose members need different rows or columns, or whose metrics have different units. Unlike a graph processed visually, a table generally requires reading and comparing one cell at a time. In a live presentation it competes with the speaker; extract the finding for the slide, and link or refer to the full table in an appendix when it is still needed. This is also a useful test in a report: if the point warrants a different visual, show that point where it belongs. Make the data more prominent than the furniture. Use subdued rules only where they improve legibility, or use whitespace for separation. The book points to Stephen Few's *Show Me the Numbers* for more on tables.
- **Use a heatmap to put lookup and pattern in one view.** Cell color can supplement or replace numerals. In the example, more saturated blue means higher. Include a key for how to read the color encoding, even when the exact values are printed. Conditional formatting can do the coloring; the key and its meaning are still the designer's responsibility.

**Fig 2.2 (p. 54)** — A chart adapted from an April 2014 Pew Research Center report uses two bars, with values placed above them, to show the share of children under 18 with a married stay-at-home mother and working husband: 41% in 1970 and 20% in 2012. The two values require a comparatively large block of chart and supporting text; the outside labels can also weaken the visual impression that the latter share is less than half the former.

**Fig 2.3 (p. 55)** — The makeover makes 20% the large teal entry point, with the population, 2012 date, and 1970 comparison in supporting text. The function is to make the latest share memorable without losing the comparison. “Down more than half” alone would hide the levels; this example is about a share of children, not a count.

**Fig 2.4 (p. 57)** — Three versions of one mixed-unit table go from a heavy boxed grid to light rules to minimal dividers. The progressively quieter structure makes the numbers easier to locate without changing them.

**Fig 2.5 (p. 58)** — The plain table and blue-saturation heatmap show the same grid of percentages. The second keeps the cell numbers, adds a low-to-high key, and makes the extremes, 11% and 58%, easier to find without mentally ranking the entire grid.

#### Points and lines

**Scatterplot.** Put one quantitative measure on each axis to see whether there is a relationship, what it looks like, and where observations stand out. Business audiences may be less accustomed to this form than scientific audiences; tell the reader what each axis means and direct attention to the region relevant to the question.

**Fig 2.6 (p. 60)** — For a bus fleet, monthly miles driven are on the horizontal axis and cost per mile on the vertical. A darker dot labeled AVG supplies a reference amid the muted observations, but the chart does not distinguish individual above-average observations.

**Fig 2.7 (p. 61)** — A dashed horizontal line extends the average reference across the plot. Orange points mark above-average observations while the comparison points stay gray. In this sample, cost per mile tends to exceed the average below roughly 1,700 or above roughly 3,300 monthly miles. Treat that as a description of the sample, not a causal or universal cutoff.

**Line graph.** Connect points when the dimension supports continuity, commonly time. A line implies a relationship through the space between points; don't join unrelated categories. Use consistent time intervals on an evenly spaced axis. Equal gaps between decades and then between years falsely imply equal amounts of elapsed time. If the line is a summary or forecast estimate, a subdued band can show a meaningful range around it; name the range for what it is (e.g., observed min–max vs. a confidence interval). Unlike a bar, a line encodes position rather than length from a baseline. A nonzero minimum is possible, but make the scale visible and avoid zooming so far that small variations look consequential.

**Fig 2.8 (p. 62)** — One, two, and multiple lines on the same monthly layout demonstrate how a single trajectory becomes a comparison among trajectories. A blue series remains distinguishable from the gray context in the multi-line versions.

**Fig 2.9 (p. 63)** — Passport-control waits across 13 months: a dark average line inside a gray observed min–max band, with the boundaries and the average identified and the last average marked. The spread is visible without competing with the average; the band is not presented as forecast uncertainty.

**Slopegraph.** Choose it for exactly two periods or comparison points when the audience needs direction and size of change across groups. On a common vertical scale, the endpoints show levels and the slopes show which direction—and how far—each group moved over the same horizontal span. The gain over a table is that the reader does not have to calculate direction mentally. A tangle of overlapping lines or labels can defeat the approach. One quieter context layer with a single emphasized series sometimes salvages it; if the full set of comparisons must be clear and still isn't, choose another display. The book points to `storytellingwithdata.com/slopegraph-template` for an Excel starting point.

**Fig 2.10 (p. 64)** — Employee feedback across 2014 and 2015: each survey category has two labeled percent-favorable endpoints and a connecting segment. Several lines cross, but one can see the levels and directions together.

**Fig 2.11 (p. 65)** — The same survey emphasizes Career development in orange, including its endpoint values (49% to 33%), and leaves the other series in gray for context. Describe it as the notable decline, not the only drop: the figure also shows Work environment dipping from 76% to 75%, despite the prose calling the emphasized decline the only one.

#### Bars: baseline, spacing, order, and variants

- **Start length at zero.** People judge bar endpoints and lengths from a common baseline; cropping the baseline changes the apparent ratios even when the data labels are correct. A zero baseline is required for horizontal and vertical bars alike, even if the corresponding scale is not printed. Do not manipulate a scale to make the argument look stronger: one reader who spots the distortion can reasonably distrust the rest of the analysis.
- **Choose axis ticks or direct numbers based on the task.** For the broad pattern, keep a subdued axis. If exact values matter, label the marks themselves and usually remove redundant ticks. Keep the baseline or scale visible when it has an explanatory job, as in the tax-rate demonstration. An omitted axis is not permission to truncate the plotted lengths.
- **Make bars wider than their normal gaps as a starting point, not a rigid ratio.** Excessively thin bars are weak marks; excessively wide bars encourage comparing filled area instead of length. Use group spacing to tell readers what belongs together, then arrange the categorical hierarchy so the comparison that matters happens inside or between the appropriate groups. Added series make it harder to follow any one series.
- **Order categories deliberately.** Use a meaningful built-in sequence when it helps (e.g., successive age bands). Otherwise sort or group to serve the message: if the largest is the first thing the reader should see, consider descending order; if the smallest is central, consider ascending. In the usual left-to-right reading pattern described in the chapter, a horizontal chart puts labels before values and the top group will often be encountered first. Horizontal is especially useful for long category names; vertical columns are a familiar choice when labels fit. Chapter 9, case study 3, expands on order.

**Fig 2.12 (p. 66)** — The Fox News graphic about the scheduled expiration of the Bush tax cuts shows a current 35% top rate and a 39.6% rate for January 1, 2013. The right-hand axis starts at 34%, so the visible heights are 1 and 5.6 percentage points above that cutoff. The taller bar looks 460% larger, whereas the rate rises by 4.6 percentage points, about 13% relative to the starting rate.

**Fig 2.13 (p. 67)** — Side-by-side renderings isolate the 34%-vs.-0% baseline effect. The corrected version moves the scale to the left, places the values in the bars, and retains the scale specifically so the reader can see the zero start.

**Fig 2.14 (p. 69)** — The same vertical bars at thin, thick, and intermediate widths show the trade-off between too much empty space and bars so broad they read as areas.

**Fig 2.15 (p. 70)** — One bar, then two side-by-side bars, then several within each category. The repeated gaps cue the category grouping; notice how quickly the reader has more work as the number of comparison series rises.

##### Stacks

Use an absolute stack when total size and composition are both useful; use a 100% stack when the relative mix is the question. A reader can compare overall totals in an absolute stack and see the makeup inside a category, but only the component at the common base is easy to compare across varying stacks. A busy default palette adds another problem. If a middle segment is the main story, consider a display that gives it a shared origin. For a normalized chart, consider unobtrusive absolute totals or a footnote when knowing the denominators affects interpretation.

**Fig 2.16 (p. 71)** — Two views of stacked columns emphasize different segments: the bottom segments align on one baseline and are easy to compare; the highlighted segments farther up start at different heights and are hard to compare. The total-height question and the component-length question are different.

**Fig 2.18 (p. 73)** — Horizontal examples with one, two, and multiple bars per category. Names sit to the left of the values; in grouped versions the viewer encounters the category first and sees neighboring series together.

**Fig 2.19 (p. 75)** — Five survey-item rows each span 0–100%, with ordered choices from Strongly Disagree through Neutral to Strongly Agree. The outermost negative and positive segments have reliable left and right comparison anchors respectively. That does not make the interior segments equally easy to compare.

##### Waterfalls

Use a waterfall to unpack components that are hard to see in a stack, or to reconcile opening balance, successive increases/decreases, and closing balance. In the latter use, make the two totals read as totals and intermediate bars read as changes from the running level. With no native chart, the book suggests using a stacked chart whose first series is invisible to float the visible change bars; `storytellingwithdata.com/waterfall-chart` is its Excel example. Compute offsets from the running balance and verify direction, rather than dragging the steps into place by eye.

**Fig 2.17 (p. 72)** — The 2014 headcount example starts at beginning headcount, steps up for hires and transfers in, steps down for transfers out and exits, then ends at closing headcount. More people transferred out than in, but hiring more than made up the difference in the overall headcount, which grew 16%. The floating increments explain the change; the grounded end columns show the two levels.

#### Area, novel charts, and infographics

Area is a weak default for precise comparisons because the reader must judge quantity across two dimensions. A square-area display can be compact for values on very different scales; make the filled **area**, not the side length, proportional to value and label the magnitudes so the reader need not estimate them.

**Fig 2.20 (p. 76)** — Nested colored squares on a unit grid represent 100 phone screens, 25 onsite interviews, and 9 offers. Labels explain the successive subsets. The example uses two dimensions to fit all three stages, not to ask the reader to estimate an unlabeled area.

Master familiar forms before reaching for an unfamiliar one. If a novel form clarifies the message, budget extra work to explain how to read it. An infographic is still an information display: identify the audience and the intended knowledge or action first. Oversized numbers, cartoon elements, or a stack of related facts do not on their own make a useful data story. Effective journalism, such as examples in *The New York Times* and *National Geographic*, illustrates the informative end of the range.

#### Avoid forms that make readers work unnecessarily

##### Pies, donuts, and decorative depth

A pie preserves the idea of one whole, but asks readers to compare angles and areas. Close slices are hard to order; wider differences may be visible without being quantifiable by eye. Adding percentages makes people read the answers rather than fixing the encoding; removing perspective corrects one distortion but does not fix those comparisons. Try ordered horizontal bars from a common baseline and note the total if the whole matters. Keep a natural category order if appropriate. Ask why the pie is worth keeping before using it; it is not a first choice. Chapter 9, case study 5, offers other replacements. A donut shifts the hard comparison to curved arc lengths: avoid it.

Decorative 3D has no place in a one-dimensional chart. It adds floor and side panels, distorts apparent size, and can hide exactly where a mark should meet its scale. Only consider depth if you genuinely need to encode a third dimension, and check carefully that the audience can still read it.

**Fig 2.21 (p. 78)** — Four supplier shares in a tilted, exploded pie without segment values. Supplier B at the front appears largest because the perspective makes near segments look larger and distant ones smaller.

**Fig 2.22 (p. 79)** — Values added to the same pie expose the mistaken ranking: B is 31%, smaller than A. The numbers repair the ranking for readers who look them up; the shape still misleads.

**Fig 2.23 (p. 80)** — Shared-baseline horizontal bars sort the same suppliers by share, with A first and B next. Direct percentage labels and a separate 100% total note help retain the part-to-whole context without resorting to slices.

**Fig 2.24 (p. 81)** — A flat ring highlights two arc paths for comparison. Its purpose is to show that removing the center still leaves an encoding people cannot easily quantify.

**Fig 2.25 (p. 82)** — Perspective columns for counts, with side/floor guides, make January and February's one issue each look closer to 0.8 if traced visually to the y-axis. The chapter attributes the behavior in this Excel example to an invisible tangent plane used to map the bar to the axis. Correct values in the file do not ensure correct visual reading.

##### Secondary y-axes

Different units do not require a second scale on the right. Overlaying series forces the reader to match marks to scales and can suggest a relationship that has not been established. If individual numbers drive the story, remove the secondary scale and label that series next to its marks; label both series if that serves the task and does not crowd the visual. If trends drive the story, align separate charts vertically on the same horizontal time axis, with separate left-side y-axes and units. Matching each axis to its series by color is possible, but the chapter generally advises against it: it spends color on decoding, and the ambiguous visual association may remain.

**Fig 2.26 (p. 83)** — Quarterly revenue columns and a salesforce-size line share an x-axis. Revenue in millions is on the left scale and the number of employees on the right; the reader has to map each set of marks to its unit and scale.

**Fig 2.27 (p. 84)** — The left redesign labels employee counts by the line points and revenue inside the bars, without either y scale. The right redesign separates the salesforce line above the revenue bars into two aligned charts with their own left-side scales and shared quarter positions. The first is for exact values, the second for trends; neither visual establishes a relationship between the metrics.

#### Operational tests before committing to a display

Use the chapter's reader check and these practical extensions to catch failures in the draft.

1. **Reader test.** Show it without coaching to a colleague who resembles the audience. Ask where they looked first, what they saw, what they concluded, and what they still want to know. Compare their answer with the planned takeaway; test a simpler form if they report decoding the view instead of reading the data.
2. **Lookup or pattern test.** Ask for a specific value when the job is lookup, or the biggest change or clearest contrast when the job is pattern recognition. Check that the necessary units, time frame, labels, and key are close enough to use. For two headline values, try the sentence alone. For a live table, listen for whether the reader can still follow the speaker.
3. **Geometry test.** Check zero on every ordinary bar value scale, including when hidden; compare actual lengths against their values. Check that equal distances on a time axis represent equal durations, that forecast/range labels match the statistic, and that endpoint scales in a slopegraph are consistent. If using squares, compare their areas, not their side ratios. Inspect at final size for collisions and tilted labels.
4. **Comparison test.** Ask which values the reader compares within a group or against a shared origin. If they need a floating stack segment, overlapping slopes, or closely sized pie slices, try a form with aligned marks. When reading percentages of groups, have them state what each denominator represents and whether unequal totals matter. Check that waterfall starting value plus signed changes equals the end.
5. **Inference test.** Ask what the visual makes the reader believe about size, change, and association. Fix cropped lengths or exaggerated trends, and don't imply a causal connection just because two series line up or a sample shows a pattern.

## Reference 03-clutter

### Remove clutter without removing meaning

Source: Cole Nussbaumer Knaflic, *Storytelling with Data*, Chapter 3, “Clutter Is Your Enemy!”, PDF pp. 87–114 (printed pp. 71–98). PDF p. 91 begins the illustrated Gestalt examples, not the chapter. Chapter 4 starts on PDF p. 115. Figure locators below use PDF page numbers.

#### Spend the reader's effort on the information

Cognitive load is the mental effort needed to take in new information. That capacity is limited. Extraneous load is work that consumes it without helping the reader understand: decoding default marks, tracing a remote legend, or figuring out which elements go together, for example. Perceived load matters even before actual decoding: if a slide looks exhausting, the reader may tune out without finding out how simple the message is. Reduce that perceived effort as far as you can without impairing the information people came for.

Clutter is space or attention spent without sufficient gain in understanding. Edward Tufte's data-ink ratio asks whether, other things equal, a higher proportion of the graphic can be devoted to showing data. Nancy Duarte's signal-to-noise framing asks what carries the intended message and what dilutes or distracts from it. Neither means “delete every non-data mark.” A currency symbol, a reference line needed for a decision, and a label that saves a lookup can earn their place. Conversely, hiding clutter is not limited to deletion: reorganizing the page or making many minor elements visually similar can turn a hard read into an easy one.

For each visible element, name what it does: show evidence, establish how to read it, indicate what belongs together, point to the takeaway, or supply necessary context. Delete elements that do not help, quiet elements that help but should not draw attention, and keep or strengthen cues the reader actually needs. Test the result as a whole; the smallest number of marks is not the goal.

#### Use the six Gestalt principles as design tools

The chapter draws on early Gestalt work on how people find order in visual stimuli. These cues explain why a prominent line or frame is not always necessary and why an accidentally strong cue can group the wrong things.

##### Proximity — closeness implies membership

Place related elements nearer to each other than to their neighbors. Use gaps between groups to do some of the work that rules or borders would otherwise do. Put a label close to the data or series it names, so the reader does not have to shuttle to a separate key.

- **Fig 3.1 (p. 91)** — Identical dots resolve into three clusters, without a line, frame, or color to separate them.
- **Fig 3.2 (p. 91)** — Dots in the first array are spaced to read down columns; those in the second are spaced to read across rows. The difference is spacing, not marker styling. Structure table spacing in the direction the reader needs to scan.
- **Test:** Ignore the text and ask which components seem to belong together. View the actual layout at delivery size; check that each direct label is clearly nearer its own mark than a neighbor's.

##### Similarity — a shared appearance implies membership

Matching color, shape, size, or orientation can link marks even when some nearer marks differ. Set a visual property consistently when it carries meaning. This can guide horizontal scanning in a table without adding an outline around every row.

- **Fig 3.3 (p. 92)** — An arrangement of blue and gray dots shows grouping by color; a separate arrangement of gray squares and crosses shows grouping by shape.
- **Fig 3.4 (p. 92)** — Each row gives its dots a consistent blue or gray appearance, which moves the eye across the rows rather than down the columns. It demonstrates that a common appearance can take the place of row borders.
- **Test:** Check that items using a shared style really do share the intended meaning. If they do not, change style or placement so the signals stop disagreeing.

##### Enclosure — a shared region implies membership

A common background or boundary tells the reader that its contents form a group. Use a light region if it already does the job; the signal does not require a prominent box.

- **Fig 3.5 (p. 93)** — An outline encloses some dots in one panel; light shading distinguishes a subset of dots in another. Both create a region that makes its contents read together.
- **Fig 3.6 (p. 93)** — A gray background behind the labeled forecast section separates it from the unshaded actuals while preserving the continuity of the drawn line. The shade encodes a phase of the data; it is not decoration.
- **Test:** Can a reader locate the boundary between the two states without guessing? If so, see whether a lighter enclosure does the same job. Do not remove a region that provides information just because decorative background fills are often removable.

##### Closure — the mind completes a whole

Viewers can recognize a coherent shape or chart without a drawn boundary around every part. When a chart already reads as one object, remove the chart frame and decorative fill; use whitespace between it and nearby page elements if necessary.

- **Fig 3.7 (p. 94)** — Broken curved marks are perceived first as a circle, not as a collection of separate strokes.
- **Fig 3.8 (p. 94)** — A heavy frame and gray background are removed from one version of a line chart; the trace and axes still form a coherent figure, and the trace is more prominent.
- **Test:** Delete the frame or fill and ask whether the reader still knows what belongs to the chart. If adjacency to another panel is the problem, first try a clearer gap.

##### Continuity — the eye follows the smooth path

The eye can follow an implied alignment or path without a literal line. Closure is about completing an object; continuity is about how a path travels or how elements line up.

- **Fig 3.9 (p. 95)** — An overlap can hide a shape. When the parts are pulled apart, the eye expects a complete upright rectangle behind the other shape, although disconnected pieces could have made the same visible marks. The eye favors the uninterrupted interpretation.
- **Fig 3.10 (p. 95)** — The vertical rule is removed from a horizontal bar chart. A clean edge where the bars still start together, with consistent whitespace between labels and bars, implies alignment without inking the rule. Removing the drawn rule does not remove the shared zero baseline.
- **Test:** Hide only the explicit guide. If the alignment no longer reads, fix the geometry or keep a subdued guide; don't leave it to the reader to infer an alignment that isn't there.

##### Connection — a physical link implies membership

Viewers tend to pair marks that are physically joined. This generally overrides similarity in color, size, or shape, but is not usually stronger than enclosure. Darker or thicker connections can change the relative strength, so check the intended hierarchy. A connection is an assertion of a relationship; do not casually join unrelated observations.

- **Fig 3.11 (p. 96)** — Small example pairs show that linking marks can override matching hues, sizes, and shapes. A final panel pits the horizontal links against a common outline around the right-hand marks, exposing the competition with enclosure.
- **Fig 3.12 (p. 96)** — The same dots without and with connecting segments: once connected, the observed sequence becomes easier to follow.
- **Test:** With labels ignored, ask what the lines pair and what the enclosure groups. If the viewer sees the wrong relationship, change the cues rather than explaining the mismatch in a footnote.

#### Make the page orderly

**Alignment.** Use a few consistent horizontal and vertical edges for text, graphics, and the white channels between them. The book generally avoids centered multiline blocks, which create irregular edges on both sides; use left or right alignment as the surrounding layout warrants. In a typical left-to-right scan without stronger cues, the eye starts at the upper left and moves across and down in one or more Z-like passes. Place the title and, when practical, axis titles and legend toward that entry point so the viewer meets the explanation before the data. Use guides or rulers in slide software; a temporary table can serve as an alignment jig if its rules are removed or made invisible in the deliverable.

**Orientation.** Avoid diagonal layout elements when a horizontal alternative works, especially rotated text and unnecessary leader lines. This is not a ban on slopes that represent changes in the data. The chapter cites Wigdor and Balakrishnan (2005): in their study reading rotated text at ±45° was on average 52% slower than ordinary text and at ±90° was 205% slower. Treat these as study results, not universal timings. Shorten labels, switch chart orientation, or reflow the layout before tilting text.

**Fig 3.13 (p. 97)** — Nonprofits chose up to three attributes they consider when selecting a service provider. The chart already has a clear point, a descending bar order, labels, and observations tied to the bars. The order is demonstration of results, content expertise, local knowledge, national reputation, affordability, prior work together, and colleague recommendation. Demonstrated results led; affordability and prior work, expected to matter more, were chosen less often. The clutter comes from the placement of elements: centered headings, notes and source text, slanted value ticks, and diagonal leaders crowd the figure.

**Fig 3.14 (p. 98)** — Same survey content, restyled. Title, question, annotations, and source now have clean left edges; the top value axis reads horizontally. Diagonal leaders are gone, and darker bars and bold phrases link the annotations to the relevant results while intervening space separates the chart and text. The up-to-three-response caveat stays. The lesson is to preserve a sound story and data while repairing the page arrangement.

**Whitespace.** Blank space is a pause that lets readers absorb the point and separate unrelated items. It does not have to be literally white. Do not add data because there is room. Leave margins clear, size visuals to the content rather than stretching them across the canvas, and allow space around the focal point. The book contrasts a dense run-on passage with a brief anti-pie statement followed by an imagined 15-second pause; the page itself separates the lines to enact the pause. A single important sentence or number can occupy a page by itself. Chapter 5 returns to whitespace and aesthetics.

#### Use contrast to show what matters

Clear contrast tells readers where to start. Making everything distinct with unrelated colors, shapes, or emphasis does the opposite. Colin Ware's analogy in *Information Visualization: Perception for Design* (2004) is a hawk that's easy to notice among pigeons but harder to find when many kinds of birds fill the sky. Make the most important thing visibly different; make supporting comparisons quiet enough that they still work without competing.

**Fig 3.15 (p. 103)** — A retailer surveys customers, summarizes the results in a weighted performance index, and compares itself with five competitors. Higher is better. The five shopping dimensions run along the x-axis: Selection, Convenience, Service, Relationship, and Price. Distinctly colored and shaped points are identified by a legend below the plot. The retailer's blue diamond sometimes overlaps or sits behind other marks, so the reader has difficulty finding the very series the comparison is about.

**Fig 3.16 (p. 104)** — The redesign puts dimensions down the page and draws horizontal bars. It rescales the original index, which includes negative values, to positive values because this specific message is about relative performance rather than absolute levels. The numeric scale is intentionally omitted; longer bars mean better performance. The retailer is first in each group and blue, with the five competitors in gray beneath it in a fixed order explained in the left key. Groups are sorted by the retailer's score, allowing a quick scan of its blue bars across groups followed by comparison with the gray bars within a group. Blue rank labels appear right after each blue bar. Price leads (rank 1 of 6), Convenience comes next (2 of 6), Relationship is lower (4 of 6), and Service and Selection both trail the field (6 of 6). No causal claim is needed. The price of this design is that finding one specific competitor takes more effort. Accept that only if competitor identity is secondary; if it is the job, make the identity more evident or choose a separate view. Do not rescale away an index's meaningful zero or hide magnitudes when readers need them.

**Not all repetition is clutter.** A title that says figures are in US dollar millions does not relieve values of their useful local cues. Keep dollar signs or percentage symbols with their values and grouping commas in large numbers as appropriate. These can make the values easier to read without forcing readers to remember the unit from a distant title. Remove meaningless decimal padding, not the precision or units the decision requires.

#### Work through a chart one layer at a time

The running example is a manager considering a request to replace two IT staff who left. The team receives and processes technical support tickets. Comparing monthly incoming and processed volumes over one calendar year shows a gap opening later in the year and gives the manager evidence to examine when building a hiring case. A volume gap alone does not establish that the staff departures caused it. These six steps change the presentation, not the data.

**Fig 3.17 (p. 107) — Starting point.** The received line uses blue diamonds, the processed line red squares. A rectangular frame, horizontal gridlines, trailing `.00` on the y-axis, full month names on a diagonal, and a legend below the chart all compete for attention. There are no point-value labels to remove; the numeric text is on the axis.

1. **Fig 3.18 (p. 108) — Remove the surrounding frame.** The chart remains a whole (closure). Separate it from other page elements with whitespace if needed. The gridlines, distinct point markers, and lower legend are still present at this stage.
2. **Fig 3.19 (p. 109) — Remove gridlines.** Without the horizontal mesh, the two traces stand out against the background; the axes remain. If the reader actually needs to trace a point to the scale or a grid helps them process the values, keep thin light-gray guides that do not compete.
3. **Fig 3.20 (p. 110) — Remove routine point markers.** The lines already encode the monthly data. Diamonds and squares disappear from the traces and their legend swatches. This is not a ban on markers: give each retained marker a job instead of accepting it as a default.
4. **Fig 3.21 (p. 111) — Simplify tick labels.** Display whole ticket counts without trailing zeros after a decimal point; use short month names so they fit horizontally. The underlying scale and monthly spacing remain, and the legend is still below the plot.
5. **Fig 3.22 (p. 112) — Put series names next to the lines.** Drop the distant legend and place the shortened names Received and Processed immediately to the right of their respective endpoints. The text is still black in this version. Proximity does the linking and replaces repeated trips to the key.
6. **Fig 3.23 (p. 113) — Match label and line colors.** The Received label becomes blue and Processed becomes red, to match the lines. Similarity reinforces proximity. The immediate task here is matching names to series; this isn't yet the final choice of focal color for a hiring story.

**Fig 3.24 (p. 114) — Compare before and after.** The original, boxed and legend-driven chart is on the left; the quieter version with horizontal labels and direct, color-matched series names is on the right. The same data are easier to access. The chapter explicitly treats this as an intermediate result: the next lesson directs attention to the evidence that supports the message.

#### Operational tests before publishing

Use these checks to apply the chapter's principles to a new visual.

1. **First-glance test.** At the real delivery size, ask an uncoached reader where they looked first, what they think they are seeing, and whether it looks like work to read. A border, grid, ornament, or competitors' series shouldn't be the first thing they notice if something else carries the story.
2. **Subtraction test.** Temporarily hide each rule, fill, marker, or label in turn and try the intended reading task. Remove what changes nothing, soften what helps only as a guide, and restore what prevents a wrong reading or costly lookup. Keep useful notation and any meaningful precision. Check that the same observations, scale, unit, and source caveats survive a purely presentational edit.
3. **Grouping and lookup test.** Ask which marks form a group and which label names each series without asking the reader to search a legend. Compare the answer with the intended grouping. When proximity, similarity, enclosure, or links disagree, fix the strongest misleading cue.
4. **Page test.** Check actual alignment, clear margins, horizontal reading, and space between related blocks. Ask whether the reader encounters the information needed to decode the figure before the figure requires it. Verify that blank space creates separation or emphasis instead of inviting unrelated material.
5. **Hierarchy and trade-off test.** Ask for the main comparison and then a secondary one. The primary should be easy to spot; the secondary should remain available if required. If quieting or grouping the context makes a required detail disappear, restore its cue or show it separately. Decide what to emphasize after cleanup; a tidy figure is not yet a takeaway.

## Reference 04-focus-attention

### Focus attention

Source: *Storytelling with Data*, Chapter 4 (PDF pp. 115–142).

#### Design for what people can notice and remember

**Fig 4.1 (PDF p. 116)** uses a light source, stimulus, eye, and brain to emphasize that perception is more than what the eye captures. The book uses a three-part memory model as a design aid:

- **Iconic memory:** The brief, largely unconscious store at the front of visual processing. A conspicuous change can be noticed before someone deliberately searches for it.
- **Short-term memory:** Limited working capacity; the chapter uses roughly four visual chunks as a rule of thumb. Ten series with ten shapes and colors plus a separate legend forces a reader to hold too many mappings. Create coherent chunks and place labels by their marks.
- **Long-term memory:** Pattern recognition and sustained recall. Visual and verbal forms work differently; combine a relevant image with words and reinforce the core message across the communication.

**Fig 4.2 (PDF p. 119)** asks the reader to count six 3s among similar-looking digits. **Fig 4.3 (PDF p. 120)** darkens the target digits so the answer can be seen with much less search. The point is not merely to decorate; it's to change what the reader notices and in what order.

#### Choose the signal for the task

**Fig 4.4 (PDF p. 121)** demonstrates changes in orientation, shape, line length, line width, size, curvature, added marks, enclosure, hue, intensity, spatial position, and motion. Position and length are useful as quantitative encodings, and width, size and intensity can encode magnitude with limitations. An arbitrary hue such as blue versus red does not naturally mean more versus less. Distinct hues can identify categories; graded intensity can suggest order. Avoid encoding a precise ranking with subtle changes in area or intensity alone.

**Fig 4.5 (PDF pp. 122–123)** tries alternative treatments of the same customer-feedback text, including no treatment, bold, italics, color, size, enclosure, underline and spatial separation. Strong contrast in color or size is easier to notice than subtle italics. **Fig 4.6 (PDF p. 124)** reorganizes the text into themes and sample comments. Blue, stronger theme labels invite scanning, while lighter supporting quotations remain available. Prominence tells a reader both where to start and which details can wait.

##### Change what a chart says without changing its values

- **Fig 4.7 (PDF p. 126).** A ranked horizontal bar chart of ten vehicle design concerns uses similarly styled marks. It works as a neutral starting point but doesn't direct attention to a message.
- **Fig 4.8 (PDF p. 127).** A red accent identifies the top seven at or above 10 concerns per 1,000. The annotation states the threshold and asks whether the rate is acceptable.
- **Fig 4.9 (PDF p. 127).** Keep the same plot and order, but emphasize the three noise-related concerns instead. Notes explain the particular situations associated with tire, engine and wind noise. The sequence moves from the broad picture to a narrower theme. In a live talk, introduce the stable view once, then vary emphasis; do not make the reader re-learn each chart.

Highlighting makes all other things relatively harder to see. This is useful for focused explanation and a liability for free exploration. Emphasize what supports the claim, not automatically the largest number or most recent period.

##### Work through a neutral baseline: incoming vs. processed tickets

- **Fig 4.10 (PDF p. 129).** Begin from the decluttered chart: blue received series, red processed series, and direct labels.
- **Fig 4.11 (PDF p. 129).** Turn the display gray to stop inherited color from making priority decisions for you.
- **Fig 4.12 (PDF p. 130).** Increase the prominence of the two lines relative to the axes. Use dark blue for processed and gray for received; the service gap is the main point.
- **Fig 4.13 (PDF p. 131).** Marking and labeling every point is a deliberately excessive version. It distracts from the right-hand gap.
- **Fig 4.14 (PDF p. 131).** Restrict marks and numbers to the later segment. The eye goes to the gap and can read the relevant values there. If the audience needs the resulting difference, calculate it from the supplied data and label it; don’t force mental math or estimate it from pixels.

#### Size, color, and page position

**Size.** Similar importance should usually get similar space. In a dashboard example, the data already to hand used around 60% of the space, inadvertently signaling that this topic was most important. The layout was changed when the other two equally important topics were ready. Make a focal point noticeably larger only when it deserves priority.

**Color.** Treat a gray base plus one meaningful accent as a useful starting palette, not a law or a set of fixed color values. A muted background leaves contrast for the signal. The author often uses blue and notes its usefulness for some readers with color vision deficiency and in grayscale print. If two hues carry different meanings, keep those meanings stable across charts. A material palette shift can signal a genuine change of topic or tone; novelty alone is not a good reason.

- **Fig 4.15 (PDF p. 135).** A country-by-drug sales-rank table with a rainbow legend makes almost every rank compete. The remake uses graded blue intensity in the same kind of table, with the darkest cells identifying rank 1, the leaders. Define what the intensity means: darker is “higher standing,” not a greater rank number.
- **Color vision.** Don't rely on red/green discrimination; if these hues carry needed conventions, add another visual signal such as lighter/darker treatment, weight, or a sign/label. Blue and orange are an alternative the author uses. You can highlight just one end or highlight the two ends in separate steps. Check legibility in grayscale and under a color-vision simulation.
- **Tone.** A statistical message can call for bolder, neutral, clinical design; pink and teal can suit a lively magazine piece. Color associations also change with context and culture. Choose for this communication rather than applying a universal emotional meaning.
- **Fig 4.16 (PDF p. 140).** Three treatments of the same chart show a brand accent, black emphasis with muted grays, or a compatible alternate hue. Keep the brand accent when it provides enough separation; if it is too pale, use black or a different accent that works alongside the brand.

**Position.** **Fig 4.17 (PDF p. 141)** sketches a zigzag reading path from the upper left for a left-to-right audience, not a guarantee of how every reader looks. The first-view area is valuable for the headline or focal data. Arrange items in the order readers need them when the data has no intrinsic order. Avoid forcing the audience to backtrack through a flow or reversing familiar negative-to-positive ordering for no reason.

#### Visual hierarchy check

Look away and back. Name what your eye finds first and what it finds next. Ask someone else to report their actual path aloud: What appeared important? What was clear without explanation? Could they find meaningful context after the headline? Adjust weight, alignment, proximity, or color so their reading path supports the story. Test the final output size and preserve enough contrast for de-emphasized information to stay readable.

## Reference 05-design

### Think like a designer

Source: *Storytelling with Data*, Chapter 5 (PDF pp. 143–166).

#### Form follows function

Define what the reader should be able to do with the data, then choose a form that makes this action natural. The four lenses are **affordances** (the design suggests how to use it), **accessibility** (people with different expertise can use it), **aesthetics** (it feels considered and worth reading), and **acceptance** (the intended audience will use it).

**Fig 5.1 (PDF p. 144)** shows OXO kitchen tools with visible cues for a comfortable grip and use. In a chart, comparable cues are a visible focal point, grouping, labels in the right place and an easy reading order.

#### Affordances: emphasize, subtract, order

- **Emphasize a fraction.** The book reports a rule of thumb from Lidwell, Holden and Butler: emphasize no more than about 10% of a design. Treat this as a way to think about scarcity of attention, not a mechanical percentage test. Bold is generally more legible than italics; use italics for subtler emphasis, underline sparingly, capitals for short labels rather than paragraphs, and inverse text only when its visual noise is worth it. Use size and color purposefully and combine them if one cue is insufficient. A new font or flashing text is usually a distraction.
- **Remove or quiet competing details.** Decide whether a detail helps prove the message, makes reading possible, or changes the decision. Remove it if not; summarize where precision is not necessary; put useful supporting material in the appendix. Keep reference axes, necessary comparisons, and honest qualifications, but don't give them the first look unless they are the message.
- **Provide a hierarchy.** Use placement, proximity, direct labels, type weight and contrast to guide the reader from topic and measure to benchmark and outliers. Group long lists into meaningful higher-level categories (e.g., demographics grouped by age, race, income and education).

##### Marriage-rate makeover

- **Fig 5.2 (PDF p. 146)** reproduces a clustered Pew Research Center chart showing new marriage rates by education in 2008–2012. A dark 2012 bar in every category competes for the eye, even though the claim concerns the college-educated subgroup, and the aggregate doesn't make the point particularly clear.
- **Fig 5.3 (PDF p. 147)** retains the bars but directs orange to the bachelor's-or-higher category, leaving the other groups gray. Color follows the intended claim, not the legend’s original assignment.
- **Fig 5.4 (PDF p. 149)** moves from 25 clustered bars to four directly labeled time lines sharing one horizontal axis. It drops the redundant “All” series, rounds point labels to a magnitude the audience needs, simplifies the subtitle styling and puts it close to the title. Orange links the bachelor's-or-higher name to its line and values.
- **Fig 5.5 (PDF p. 151)** compares the original and the revised line plot so the cost of the old encoding is visible. This is a timed trend question; it doesn't imply that lines would be better for unrelated categories.

##### Show the reader how to interpret a plot

**Fig 5.6 (PDF p. 152).** A car-model scatterplot combines “Things Gone Wrong” per 1,000 (fewer issues toward the top) with the share satisfied or highly satisfied (higher toward the right). A labeled prior-year benchmark and thin guide lines provide context. Two headings on the occupied right side describe the high-satisfaction quadrants, with little to gain from naming the empty left quadrants. Models with high satisfaction but many issues get a red accent; other marks stay available without competing. One natural reading order is title → measures → benchmark → highlighted group. A test reader went directly to the red area, then read the chart. The goal is useful guidance whichever route people take, not identical eye movements.

#### Accessibility: keep complexity honest and add words

The book uses Harry Beck's London Underground map to show that an effective design can omit details irrelevant to navigation. Research on legible versus ornate type illustrates that difficult-looking instructions can make the task seem harder. Choose a readable typeface and size. Use familiar words, introduce acronyms, and simplify the display without omitting information needed to understand what is measured. Get feedback before assuming a reader's confusion is their fault.

- Use titles and axis labels to say what is measured. For a slide headline, take a position where warranted (“Spending is forecast to exceed budget” does more work than a topic label). A headline is not a substitute for units or a basis of comparison.
- Annotate a specific date, mark or region when an event, exception, assumption or qualification matters. A source line or precise definitions can sit lower in the hierarchy. Do not expect every reader to reach the same interpretation without words.
- **Fig 5.7 (PDF p. 158).** David McCandless's Facebook-status breakup chart annotates calendar events including Valentine's Day, spring break, April Fools, Mondays, summer and Christmas. The unusual decision to leave the vertical metric unlabeled was deliberate: the timing pattern was the author's point. This is not a general exemption from naming measures.
- **Fig 5.8 (PDF p. 159).** The ticket plot has improved focus, but lacks enough words to explain itself.
- **Fig 5.9 (PDF p. 160).** Add topic, ticket-count units, a year grouping and a dated source line.
- **Fig 5.10 (PDF p. 160).** Add the hiring request and a short note connecting departures and incoming volume to the later backlog. Keep the dated source line and offer supporting analysis. The graph reinforces the request; it doesn't pretend to be the complete staffing model.

#### Aesthetics: color, alignment, and whitespace

People are more willing to try a design that is pleasant and appears easy to use. **Fig 5.11 (PDF p. 161)** shows the distinctive Method dish-soap bottle, an example of users tolerating a functional defect in an appealing design. Aim for both usability and appearance; aesthetics cannot rescue a misleading or illegible chart.

- Keep a reference collection of clear work and notice exactly what you like about it. Use accents sparingly, align to a few clean vertical and horizontal edges, size visuals to their content, and keep breathing room around them.
- **Fig 5.12 (PDF p. 163).** A U.S. population versus customer segment comparison puts bright colors on almost everything and tries to direct attention to segments 3–5 with a competing red rectangle. The misaligned title and labels, long reach between segment names and data, and tight columns make it feel busier.
- **Fig 5.13 (PDF p. 164).** The revision uses blue for the intended segments and gray for context, aligns title and labels, brings row descriptions closer, and separates the two stacks with useful space. The bracketed totals make the segment comparison explicit without giving every segment equal emphasis.

#### Acceptance: make the change understandable

Familiarity has value. To replace a familiar design, articulate what the new view makes easier, show a before/after, offer an appropriate choice of views, or seek input from an influential audience member early. Have an unbiased reader compare both versions aloud: What comparison is easy? What questions remain? Which would they choose, and why? Treat reluctance as evidence to investigate: repair a true usability problem before attributing the reaction to habit.

## Reference 06-model-visuals

### Five model visuals, dissected as recipes

Source: *Storytelling with Data*, Chapter 6 (PDF pp. 167–179). These designs describe the source figures, not fixed style tokens or datasets to reuse. Recreate the design logic with the user's own data and verified labels. Other designs can work; be able to explain each choice.

#### Fig 6.1 (PDF p. 168): Line with historical comparison and target

**Question:** How far is a giving campaign into its month-long run, and how is progress tracking relative to last year and the goal?

1. Plot cumulative money raised against elapsed days on a shared 0–30-day scale. The current line stops on day 10; do not extend it with invented values. Last year's line runs to the end of the month.
2. Make current progress the darker, thicker blue. Put a dot on the last known point and attach the direct label and the bold amount ($33,967). Use a thinner, paler blue with a smaller marker and label for the earlier year's final value ($51,400).
3. Use a light horizontal reference labeled `GOAL` at $50,000; don't let it compete with the current line. Keep the two axis titles, with lighter axes than the data marks and a large dark-gray title. Use full dollar labels at this scale. The example uses ticks every five days; choose weekly ticks or grouped week labels if that's what readers navigate by.

**Check:** The target, current total and last year's curve are distinguishable; a previous end total isn't mistaken for a same-day comparison, and the unobserved part of the current run stays empty.

#### Fig 6.2 (PDF p. 170): Annotated time series with forecast

**Question:** What changed in sales over time, where do observed results end, and what are the projected values?

1. Plot sales in billions of dollars by year. Actuals are a solid blue line; the forecast continues in the same hue but with a thinner dotted line to signal lower certainty. Label the period groups as actual and forecast under the years. In this example the **forecast area of the horizontal axis strip** is shaded, not the entire plotting region.
2. Group annotations over their relevant spans: 7–8% annual growth in 2006–09, a 22% increase in 2010 with illustrative driver placeholders, 8–9% annual growth in 2011–14, and a 10% annual growth assumption from 2015. Use bold blue years and quieter explanatory text. Do not copy the example driver placeholders as facts about a real business.
3. Use outlined markers only at selected historical anchors, and smaller filled markers for the dotted forecast. Highlight the last actual ($108 billion) with a bold data label and show projected labels. Leave most historical numbers to the axis: the main use of the history is trend. Put the source and explanation for the forecast assumption below the plot.

**Check:** Actual versus projected is clear without color. The change in line style marks a change of status, not a second unrelated series. If only one actual value is available, show a point and start the forecast there, without inventing a historical line. Explain assumptions, and show an uncertainty band only if there are defensible bounds to plot.

#### Fig 6.3 (PDF p. 172): 100% stacked columns with a common comparison edge

**Question:** Is a higher share of consulting projects missing goals over time?

1. Divide quarterly projects into Miss, Meet and Exceed; normalize each quarter to 100%. Place Miss at the bottom, where it has a common zero edge, and Exceed at the top, where it shares the top edge. Accept that Meet is harder to compare in the middle; if that matters, show those shares on a common baseline in a separate view.
2. Give Miss the burnt-red accent, keep the others in different grays, and use large white labels inside selected later Miss segments. Bring attention to the last bars with a right-aligned annotation aligned near the top with the legend. The latest shown Miss share is 42% (Q3 2015); the book’s annotation describes it as more than one-third.
3. Use upper-left alignment for the title and legend, meaningful axis text, and year labels grouping quarters instead of repeating every year. Include the relevant totals in a footnote: project counts grew from 230 in early 2013 to nearly 270 in Q3 2015. The equal-height stacks don't show the changing denominator.

**Check:** The first comparison is the same segment across time and there is no confusion between count and share. Retain the totals even when the primary chart uses percentages.

#### Fig 6.4 (PDF p. 174): Positive/negative stacked columns with a visible gap

**Question:** How far might future director staffing be below need under the forecast assumptions?

1. Start with a current headcount bar, then future fiscal-year columns. In blue, show the directors remaining from today's group above zero. Show attrition as a lighter blue negative segment below zero. In two greens above the remaining base, stack promotions and directors from acquisitions.
2. Show unmet need above the staffed total with a thin outline and no fill. Put the largest black numbers in these open blocks (from 28 to 112 across the forecast); place the matching gap label at the right. Match the other right-hand labels to the adjacent series colors and order. The unfilled part is a measured gap, not missing data.
3. Keep a muted vertical count axis with both positive and negative values. Emphasize only gap values; keep the bottom footnote for assumptions and method. The large black numbers invite the reader to see the gap first and scan down to the attrition series for context.

**Check:** The positive blocks represent remaining headcount and additions; someone reading the accounting must not subtract attrition twice. Make “required headcount minus expected staffed headcount” clear in any adaptation.

#### Fig 6.5 (PDF p. 177): Ordered horizontal stacks with ranked response parts

**Question:** Which development priorities were most frequently selected, and as which rank?

1. Create a zero-anchored horizontal stack for each priority, with three parts in a fixed order: first, second, third choice. The three shades go from darkest to lightest to reinforce the order. The horizontal layout lets long names stay horizontal.
2. Order rows by total share of responses shown for the item. Highlight the top three in blue across name, total and bar: Education (45%), Agriculture and rural development (37%), and Poverty reduction (32%). Draw the remaining rows in grays without dropping their data.
3. Supply a `TOTAL %` column and keep small, left-aligned interior labels as secondary exact values. Put the rank key directly over the marks, bolding rank words. Omit the redundant horizontal axis because totals and components are labeled. In an adaptation, specify the denominator, wording and choice rules; the source footnote states 4,392 respondents, includes the question context, and notes that the top 15 are shown. Displayed totals and rounded components may not add exactly.

**Check:** Ranking is by total, not just first-choice share. Color intensity means position in the rank key, while bar length means percentage; those are not interchangeable. Do not normalize these variable-length bars to 100%.

## Reference 07-storytelling

### Chapter 7 — Lessons in storytelling

Source: Cole Nussbaumer Knaflic, *Storytelling with Data*, Chapter 7, PDF pp. 181–201 (printed pp. 165–185); PDF p. 202 is blank. The figure descriptions refer to the rendered pages. Sections labeled **Skill application** give ways to use the lesson; they are not claims or quotations from the book.

#### What makes a story work (PDF pp. 181–187)

Knaflic opens her workshops by asking people to remember the plot, turns, and ending of *Little Red Riding Hood*. She reports that roughly 80–90% can recall the broad story, based on a show of hands, often recalling a version different from the Grimms' original. In her version, Red is taking food to her sick grandmother; the wolf gets there first and impersonates her; a passing woodsman rescues both. The point is not which version is correct. The workshop observation illustrates two ideas: repeated telling makes a message easier to recall, and a recognizable sequence of setup, trouble, and resolution makes it easier to retell. The percentage is an informal workshop observation, not a population estimate.

- **Plays: three-act structure.** Knaflic traces the basic beginning/middle/end structure to Aristotle. The setup introduces the protagonist, relationships, and situation. An incident provokes a response; a turning point changes what is at stake and raises the question the rest of the story must answer. In the middle, the protagonist tries to solve the problem, meets obstacles, and may need to change or learn something. In the resolution, tension peaks, the original question gets answered, and unresolved side stories are closed. For data communication, the useful lessons are the structure and the audience's stake in the outcome, not the need for theatrical suspense.
- **Cinema: persuasion.** In Bronwyn Fryer's *Harvard Business Review* interview, Robert McKee contrasts persuasion by argument alone with persuasion by story, which connects an idea to emotion. A stable situation is interrupted; ask what the protagonist needs to regain, what stands in the way, and what the protagonist can do despite it. Then test whether the account is believable and whether it exaggerates or minimizes the difficulty. Knaflic contrasts Red's actual story with a mock status deck, inspired by a Libby Spears example: a 0.54-mile journey, a 2 p.m. arrival, and a vendor with a tool sound like a report but do not convey why the story matters. The numbers are part of the parody.
- **Writing: clarity.** In “How to Write with Style,” Kurt Vonnegut advises writing about something you genuinely care about, staying on subject, keeping language simple, removing material that adds nothing useful, keeping your own voice, choosing words that mean what you intend, and being patient with readers who lack your context. For Knaflic, simplicity, editing, and authenticity serve the same goal: the communication is for the audience.

**Skill application:** Identify a real tension, such as a gap to a target, a trade-off, a change from the prior state, or an opportunity that will disappear if nobody acts. If results are stable, the tension may be a genuine choice about whether to preserve the conditions that support them. Do not invent a crisis, claim the data prove a cause they cannot establish, or omit an inconvenient comparator to make the story more dramatic.

#### Construct the story around the audience (PDF pp. 187–190)

Start from the audience, the action you need from them, the Big Idea, and the short spoken version of the story. The storyboard is an outline of the audience's experience, not a list of the analyses you ran. Make the audience the protagonist: they own or are affected by the problem and can do something about it.

- **Beginning — context and tension.** Establish the setting, the actor, what has changed or remains unresolved, the state you want to reach, and the proposed way to reach it. This adapts the questions Knaflic cites from Cliff Atkinson's *Beyond Bullet Points*. The audience should quickly know why this is their problem and why it matters now. Nancy Duarte's notion of the tension between the current state and a possible better state is another way to frame it. Setting up the solution does not require saving it for the end; you can open with it and use the evidence to justify it.
- **Middle — evidence and choices.** Develop what might happen next and why the proposed action makes sense. Depending on the situation, use only the relevant background; an external benchmark; a concrete case; data showing the gap; consequences of doing nothing; options and their trade-offs; the benefits of the recommendation; or the particular decision this audience is positioned to make. Choose material that speaks to their motivations: for example, revenue, market share, resource conservation, reduced waste, or the chance to innovate or learn. Introduce data where it strengthens a specific point rather than inserting charts because they exist.
- **End — resolution and explicit action.** State what the audience should do with the new understanding. If useful, reconnect to the opening problem so the recommendation resolves a question the audience already recognizes. Reiterate genuine urgency if it affects the action. The deck should not end with the reader having to infer what decision is being requested.

Knaflic suggests writing the headlines on movable notes before designing slides. Test their order and use the resulting headlines as slide titles or report headings. **Skill application:** Read the headlines aloud before drawing the charts. If the argument needs a benchmark or trade-off no headline addresses, add it; if two headlines make essentially the same claim, consolidate them. Phrase the requested action so the decision-maker can accept, reject, or modify it.

#### Choose the order and the delivery mode (PDF pp. 191–195)

The narrative is the path through the information. Good visuals and good narrative reinforce each other; polished charts on their own do not tell the audience what to take away. Pick the order deliberately, based on whether participants need to build trust, see the process, contribute input, or make a decision quickly.

- **Chronological or process first:** Move from the problem through the relevant evidence and method to the finding and recommended action. This can work if the audience values the process or you need to establish credibility. It is not a reason to include every step of your exploratory analysis.
- **Ending first:** Open with the recommendation or essential takeaway, then return to the evidence and reasoning. This can work for busy audiences, audiences that already trust the work, or meetings where the question is what they should decide. It also tells them what to listen for. If the order will surprise them, announce it briefly and tell them when they will see the analysis or options.
- **Plan the audience's role:** If questions are likely to derail a live sequence, Knaflic suggests explaining the plan, asking people to note questions as they arise, and reserving time for those the presentation does not answer. If you need input along the way, clarify where it belongs. When an existing deck has no story, put it aside long enough to articulate the Big Idea and three-minute version, then reorganize the material around that account.

In a **live presentation**, the speaker can interpret a visual, explain why the result matters, provide transitions, and respond to questions. Brief wording on the slide can reinforce the spoken point. Large chunks of reading compete with listening; don't put a script on the slide. In a **self-read report, circulated deck, or leave-behind**, the words on the page have to make the takeaway relevant without a voiceover. Give each section a recognizable point, preserve enough context to read the chart correctly, and use headings that allow people to navigate directly to what they need.

**Skill application:** If one deck must serve both formats, test the circulated copy without its spoken track. Use a short written takeaway and readable labels on the page; put useful supporting explanation in an accessible notes section or companion summary if the slide would otherwise become too dense. Make discussion prompts visible only where you actually want a response.

#### Repeat the message, not every detail (PDF pp. 195–197)

Knaflic links repetition to retention and cites Duarte's idea of a short phrasing audiences can recall and pass on. Her schoolteacher's “Bing, Bang, Bongo” mnemonic gives the presentation three chances to land: preview the main points, explain them in order, and recap what the audience should now know or do. An executive-summary slide and a closing recap can bracket the supporting material. The author may find this redundant because they know the subject; the first-time listener gets signposts and a second and third exposure to the main idea.

- **Figure 7.1 — Bing, Bang, Bongo (PDF p. 196).** A monochrome hand sketch stacks an opening, a body, and a conclusion in a single vertical frame. A triangle, a circle, and a square appear together at the top, then each gets its own text lines in the middle; the same symbols return together at the bottom. Position and recurring shapes carry the hierarchy without color. The drawing shows why a recap should return to the same core points rather than introduce new evidence.

**Skill application:** Rehearse a compact statement of the finding and the requested action. Reuse its key language at the beginning and end, and let the middle supply the proof. In a short email the same pattern can be a lead sentence, supporting bullets, and a final ask, rather than three separate sections.

#### Test whether the intended story comes through (PDF pp. 197–201)

- **Figure 7.2 — Horizontal logic (PDF p. 198).** In a monochrome sketch, the executive-summary card sits in front of three offset slide cards. Its A, B, and C bullets match the visible title lines of the following cards, in the same order. This models the across-the-deck test: the titles alone should form the story. Write takeaway titles rather than topic labels, and make the summary forecast the path people will actually follow.
- **Figure 7.3 — Vertical logic (PDF p. 198).** A monochrome single-slide sketch puts message A at the top, a small rising graph marked A below left, and text about A below right. The repeated symbol binds the headline, evidence, and explanation. This models the within-one-slide test: the body must substantiate the title, and the title must not claim more than the body supports. Remove unrelated material or move it to the appendix if it is useful for questions.
- **Figure 7.4 — Reverse storyboarding (PDF p. 199).** Three offset slide cards on the left point with a curved arrow to one bulleted outline, A–B–C, on the right. The black-on-white drawing goes from artifact to outline, the opposite direction from planning a storyboard. Extract what each finished page actually says, then compare the result with your intended outline. Add a missing step, remove an unhelpful detour, or move a page to where it is needed.
- **Figure 7.5 — A fresh perspective (PDF p. 200).** A single hand-drawn eye, with a dark pupil and no color hierarchy, stands for the view you cannot get from inside the project. Give the graph or complete draft to a colleague, preferably one who is less familiar with the material. Ask what caught their attention, what seemed most important, and where questions arose. Use their answers to decide where to revise, not as a vote on whether they like the design.

**Skill application:** Run the tests separately. First hide the slide bodies and read only the titles (horizontal). Then inspect each slide's claim against its marks, labels, and annotation (vertical). Now extract what a reader would infer from each finished page without assuming the headline is right (reverse storyboard). Finally, hand the piece to someone without briefing them and ask them to retell the finding and next step. A deck can pass the title test and still fail when the data show something different. Try these tests on [Chapter 8's pricing sequence](#reference-08-end-to-end-example).

## Reference 08-end-to-end-example

### Chapter 8 — Pulling it all together

Source: Cole Nussbaumer Knaflic, *Storytelling with Data*, Chapter 8, PDF pp. 203–221 (printed pp. 187–205); PDF p. 222 is blank. The figure descriptions are based on the rendered pages and the chapter text. This is the book's illustrative pricing case, not current market data or a general pricing rule. Sections marked **Skill application** extend the example.

#### 1. Understand the context before changing the chart (PDF pp. 203–205)

The case imagines a startup getting ready to price a consumer product. The audience is the VP of Product, the primary decision-maker on price. The job is to show how competitors' prices have changed and recommend a competitive launch-price range. The evidence used here is the average retail price over time for five competing products, A–E, from 2008 to 2014 where observations exist. This is one consideration in a larger pricing decision. The initial Big Idea leaves the recommendation as a placeholder range until the analysis and communication work support a specific proposal.

- **Figure 8.1 — Original visual (PDF p. 204).** The grouped column chart gives each product a group and each year a different color. A seven-item legend below decodes years. A border, horizontal gridlines, and a centered bold chart title frame a $0–$500 scale. A light-blue banner above carries the claim that prices fell for all products after C launched in 2010. The banner gives the assertion prominence before the chart establishes it. Reading within-product change means following adjacent colors in each group; comparing the same year across products means resolving the legend and finding that color again.

**Skill application:** Before redesigning, test every claim in the original headline. “All products” must survive inspection of every series, and “since launch” describes a timing relationship, not proof of cause. Record the decision, decision-maker, comparison scope, and evidence limitations separately so they don't get conflated in the title.

#### 2. Choose a display for the comparison the audience needs (PDF pp. 205–209)

The sequence deliberately separates experiments that an analyst might otherwise make at once. The goal is to see how individual product prices change over time and compare products in the same year.

- **Figure 8.2 — One color for all bars (PDF p. 206).** Recolor the bars and legend swatches in the same gray. Retain the grouped columns, centered title, border, gridlines, and year legend. This removes competing hues while exposing the stair-step silhouette within each product group. The legend is still redundant with consistent ordering and cannot distinguish years by color now. This is a diagnostic step, not a finished design.
- **Figure 8.3 — Emphasize the period from 2010 (PDF p. 207).** Keep 2008–2009 light gray; make bars and legend keys for 2010 onward almost black. The original headline made 2010 the key date, so this contrast reveals what happened within that window. A and B visibly fell, but the later entrants did not show the same net decline. This is where the original blanket claim fails.
- **Figure 8.4 — Separate gray lines under product group labels (PDF p. 208).** Substitute lines for columns without yet putting every product on a common time axis. Each short line shows one product's trajectory against the common dollar scale, with its start and end years labeled locally. A border and gridlines remain. The line makes the direction between observed years easier to follow than the stepped bar profile, but years are not aligned across groups; the repeated endpoint dates make a cross-product comparison take extra work.
- **Figure 8.5 — All five lines share one time axis (PDF p. 209).** Overlay the series on the same plot instead of giving each product a separate horizontal span. A single 2008–2014 axis makes comparing products in a given year or tracking a single product through time easier. Excel reintroduces five categorical colors (for products this time), a product legend below, a bold centered title, gridlines, and a border. Evaluate the shared-axis format first; those default styles needn't survive.

**Skill application:** If readers mainly need to compare products in one year, a ranked dot plot or bar chart for that year can make the ranking more direct. If many lines overlap and readers chiefly need within-product trends, separate panels with the same aligned time and value scales are an option. Use the common-axis line chart when both trend and same-year comparison matter, as here. Do not fill years before a product's first observation with zero, connect across missing periods without justification, or imply the separated lines in Figure 8.4 share horizontal positions for the same year.

#### 3. Remove visual work that does not help the decision (PDF pp. 209–210)

- **Figure 8.6 — Decluttered shared-axis line chart (PDF p. 210).** Remove the outer border and gridlines. Use subdued gray axes, labels, and a lighter, regular-weight centered chart title. The year ticks now meet the corresponding observation positions. Replace the five line colors with one neutral gray and replace the legend with letters beside the first plotted point of each product. The trends have more weight than the scaffolding, and readers no longer have to translate a color to a product before making a comparison. The neutral version also creates a baseline against which a later accent will be noticeable.

**Skill application:** Retain gridlines when they materially help readers judge unlabeled values, but keep them quiet. Put direct labels at the end or another clear spot if starts are crowded. Here different launch dates create natural room for start labels, and placing them there keeps the 2014 endpoints clear for emphasis.

#### 4. Use the same chart to focus on different claims (PDF pp. 211–213)

Each chart below keeps the data and common coordinates of Figure 8.6. What changes is the hierarchy. One chart can support several observations; it cannot give all of them first visual priority.

- **Figure 8.7 — Existing products declined after C entered (PDF p. 211).** A navy dot marks C's first observation in 2010. Matching navy segments trace A and B from 2010 through 2014; earlier history and other lines stay gray. The marker picks out one event and the matching color connects it to a period of decline. “Existing products” narrows the claim to A and B, which were already on the market. The shared accent links parts of the story visually; it does not demonstrate that C caused the decline.
- **Figure 8.8 — Initial increases, then declines where observed (PDF p. 212).** Navy highlights early rising segments; the subsequent falling stretches are picked out in very dark neutral lines, with other segments still gray. The book uses this emphasis to show a tendency for product prices to rise initially and then fall. Do not turn that into a rule for every entrant: E has only two plotted years and no observed fall within this window. Likewise, a later product can fall from its peak and still end above launch.
- **Figure 8.9 — Look at the 2014 endpoint cluster (PDF p. 213).** Historical paths recede to gray. Navy markers pick out the final observations and a bold navy 2014 tick ties them to the year. Several dots sit very close together. The accompanying text reports an average of $223, with a low of $180 for C and a high of $260 for A; this is a range across products in 2014, not a confidence interval. The change in attention is from trajectory to where the products ended up.

The book's Excel sidebar describes applying formatting to a point: select a series, select the particular point, then use **Format Data Point** to change its marker or appearance. **Skill application:** Where a chart tool doesn't reliably support individual marks or colored line segments, overlay only the relevant points or segments in a separate series driven by the same data. Segment overlays should connect to the neutral track at the real boundary year, not shift the underlying coordinates. Pair color with a marker, a label, or concise text so color alone is not the instruction.

#### 5. Align text and make the visual interpretable (PDF pp. 213–214)

- **Figure 8.10 — The neutral base for the story (PDF p. 214).** Replace the long centered heading with a shorter, sentence-case chart title, “Retail price over time,” at upper left. Set the vertical “Average price” label near the top of the y-axis and “Year” under the first labeled year. This creates a clearer reading order and alignment instead of leaving the heading floating above the plot. Retain the muted scaffolding, lines with direct labels, common axes, and usable dollar scale. The choices have already made the chart's form serve its purpose; these text and alignment edits tell more readers how to interpret it.

The neutral base and the slide headlines perform different jobs: the small chart title says what is plotted; the larger narrative line says why this view is on screen now. **Skill application:** Once the base is clear, avoid moving the plot, changing the domain, or relabeling the series during a reveal unless the story requires a new comparison. If it does, announce the change explicitly.

#### 6. Tell the story on top of a stable chart (PDF pp. 215–220)

The book imagines five minutes in a live presentation on competitor pricing. The opening sets expectations; the speaker can name the five competitors before revealing the time series. The early launches set the initial price context, the later low-priced entrants introduce tension, the 2014 cluster restores a sense of balance, and the proposed launch-price range is the resolution. The chart is not newly designed on each slide: the narrative headline, presence of marks, tone, and a small set of annotations do the work.

- **Figure 8.11 — Preview the five-minute segment (PDF p. 215).** This is a text slide, not a chart. A pale time cue and large pale step numbers support a navy goal heading and bold navy phrases. The two steps are to understand how competitor prices changed and use that to inform the startup's price. An explicit promise of a specific recommendation tells the audience what to expect at the end without giving the answer away yet.
- **Figure 8.12 — Establish the first launches (PDF p. 216, top).** Show just two navy dots at 2008 with direct A and B labels, under a headline calling out launch prices of $360 or more. Leave the rest of the 2008–2014 plotting area empty. These points anchor the opening comparison without asking the audience to inspect competing trajectories before the speaker has introduced them.
- **Figure 8.13 — Reveal the A/B trajectories (PDF p. 216, bottom).** Replace the isolated starting points with the complete navy A and B paths. Leave later products off the plot. The audience can see the similar shapes and consistently lower B price without decoding a legend or sorting through three other paths.
- **Figure 8.14 — Isolate the A/B endpoint comparison (PDF p. 217, top).** Turn the two histories gray and emphasize their 2014 endpoints with small, closely spaced navy markers. The headline gives the exact values, A at $260 and B at $250, so readers need not estimate a small difference from neighboring dots.
- **Figure 8.15 — Introduce the lower-priced entrants (PDF p. 217, bottom).** Keep A and B gray for context. Add labeled navy launch dots for C in 2010, D in 2011, and E in 2013, without showing their paths yet. The darker dots sit below established competitors' prices at those dates. This introduces the disruption and the unfinished headline sets up the next slide.
- **Figure 8.16 — Reveal what happened after those launches (PDF p. 218, top).** Keep A and B in gray; extend the navy paths from the labeled launch markers for C, D, and E. All three end above their own launch points; this is a net comparison, not a claim that C and D rose without any declines. The handoff from Figure 8.15 shows the source of each path before asking viewers to interpret it.
- **Figure 8.17 — Broaden to the recurring pattern (PDF p. 218, bottom).** Use navy on early rising segments and very dark neutral on the visible declining portions; other segments remain muted. The headline presents the tendency of an initial rise followed by a decline where that pattern is visible. This recasts the same five paths as evidence for one observation rather than five competing topics.
- **Figure 8.18 — Bring attention to the 2014 price range (PDF p. 219, top).** Gray out the histories and move the navy accent to the rightmost endpoints. The headline reports the $223 average and the $180 (C) to $260 (A) span. The marks are the individual products' endpoints; the average is in the text, not a sixth product or a separately drawn point here. The cluster is narrower than the gaps visible when later products entered, shifting the story toward the launch decision.
- **Figure 8.19 — Make the recommendation visible (PDF p. 219, bottom).** Keep all five product lines in gray and mark the 2014 average with a navy point and nearby `AVG` label. A pale horizontal band labeled “Recommended range” spans $150–$200 on the price axis, with the bounds called out in navy on that axis. The headline asks for a launch in the range below the $223 average, and emphasis on “below” and the range lets viewers find the key comparison quickly. The band is a proposed decision range, not observed values, uncertainty, or a historical target.

**Skill application:** Use this build when a speaker controls the pace. For a busy decision-maker, show the recommended range first and then substantiate it; for an independent reader, use fewer written sections with enough context and notes to stand alone. Repeating the base chart is useful only when each repeat changes what the reader is meant to see. Validate a real recommendation with evidence appropriate to the actual decision, such as costs, margins, segmentation, willingness to pay, and positioning. The competitor chart alone shows neither price elasticity nor the outcome of launching at the proposed price.

#### What changed from start to finish (PDF pp. 220–221)

- **Figure 8.20 — Before and after (PDF p. 221).** The side-by-side comparison puts the original multicolor grouped bars and blue claim banner on the left and the final recommendation slide on the right, with a slim divider. The left asks viewers to reconstruct changes across colors and carry an overbroad claim; the right shares one time scale, labels the series directly, and visually compares the 2014 average of the five tracked competitors with the recommended range. It compares two ends of the process, not two different datasets and not merely two color palettes.

Knaflic closes by connecting the six lessons: understand the context, choose the display, remove clutter, point attention at the evidence, make the design interpretable, and tell the story. One visual can be the basis for several beats; a larger report can use each visual's story as a subplot in the overall decision narrative. See [Chapter 7](#reference-07-storytelling) for tests of that larger sequence.

## Reference 09-case-studies

### Chapter 9 — Case studies

Source: Cole Nussbaumer Knaflic, *Storytelling with Data: A Data Visualization Guide for Business Professionals*, Chapter 9. **PDF pp. 223–256** (printed pp. 207–240). Page numbers below are 1-based PDF page numbers. The figure entries summarize the book’s designs and examples; the labeled application notes adapt those lessons for new work.

#### 1. Color on a dark background (PDF pp. 224–226)

**Book:** The author generally favors white because the page can recede and leave the data in focus. She finds the blue and black versions visually heavier; strong contrast from light elements on dark does not necessarily mean easier reading. A client’s established visual identity may still justify a dark version. Treat the background as the reference for contrast: on white, black attracts more attention than gray; on black, white attracts more than gray. A bright color such as yellow that may be hard to use on white can attract attention on black; it is discussed in the prose but not used in the survey redesign.

- **Figure 9.1 — Same line on white, blue and black (PDF p. 224).** Three side-by-side January–May charts hold the data and 0–5 scale constant. The line and text are dark on white and light on color. Compare how easily the line becomes the focus when the background changes.
- **Figure 9.2 — White employee-survey makeover (PDF p. 225).** Four horizontal 100% bars show Team X’s survey items. Red at the left singles out strong disagreement, teal at the right singles out strong agreement, and the middle responses recede in gray. The ordered response key and percent scale are above the bars; the right-hand callouts repeat the endpoint colors. Item A has the highest strong agreement (33%); item D has the highest strong disagreement (11%). The tiniest red segment is labeled just outside its fill rather than forcing text into it.
- **Figure 9.3 — Same employee-survey content adapted to the client’s dark template (PDF p. 226).** The mottled black ground makes a different hierarchy possible: use a brighter red at the negative end, pale near-white at the positive end instead of teal, and muted gray in the middle. Title and row labels become light; the callouts still match their endpoints. Data, comparisons and message remain unchanged; tone and contrast change.

**Application guidance:** If dark is optional, compare against a white version and start from the version that best serves the data. If dark is mandatory, select foregrounds against the actual background rather than swapping only the canvas. Check title, axes, low-priority context and data labels over the real texture. Test the live projection and circulated export separately: background contrast that appears adequate on your monitor may not carry over. Use words or position as well as color so the takeaways are not dependent on hue.

#### 2. Reveal data to match spoken narration (PDF pp. 226–234)

**Book:** A single static display can have too much detail for live showing and too little explanation for an unattended reader: the “slideument” problem. Make a spoken progression and a standalone annotated view of the same evidence. In this example, the online game Moonville launched in September 2013. The sample chart cites the ABC Report and defines active users as unique users in the preceding 30 days. The shared horizontal span is September 2013–May 2015, with months grouped by year; the vertical scale is 0–100,000 active users.

- **Figure 9.4 — The complete line at the outset (PDF p. 227).** A blue line shows the full observed period. If the presenter starts with launch, the steep 2015 climb can steal attention before the presenter is ready to explain it.
- **Figure 9.5 — Set up the graph (PDF p. 228).** Keep the title, axes, dates, scale and definition, but show no visible data marks. Explain what is being counted and where to read time before asking the audience to interpret the series.
- **Figure 9.6 — Start with one point (PDF p. 229).** A large filled blue dot at the lower left marks launch month. The narration describes just over 5,000 active users by the end of September 2013; the final annotated view gives 5,680.
- **Figure 9.7 — First four months (PDF p. 230).** Reveal the first blue segment, with open dots at launch and December. Early feedback was mixed and marketing was minimal, yet active users nearly doubled to almost 11,000 by December 2013 (10,931 in Figure 9.11).
- **Figure 9.8 — Steeper growth in early 2014 (PDF p. 231).** Keep the initial segment in lighter blue; use stronger blue to emphasize growth through March, with open marks showing where the new segment starts and ends. In the example narration, friends-and-family promotions are the main explanation.
- **Figure 9.9 — Much slower growth for the rest of 2014 (PDF p. 232).** Extend the line through December and keep the latest section strongest. The example says marketing stopped to allow work on game quality. The line changes somewhat; describe this as modest growth relative to the surrounding phases, not literally flat.
- **Figure 9.10 — 2015 acceleration (PDF p. 233).** Show the steep part last, in stronger blue against the lighter earlier history. In the example, the revamped game goes viral and social-media partnerships help it grow. The expectation of exceeding 100,000 active users in June is a forecast at recent growth rates, not a June observation.
- **Figure 9.11 — Standalone annotated line (PDF p. 234).** The full blue series includes selected milestone values and open markers (5,680 at launch; 10,931 in December 2013; 28,746 in March 2014; 39,214 in December 2014; and 94,255 in May 2015). Notes cover September–December 2013, January–March 2014, March–December 2014, and 2015 to date. The June expectation appears near the recent rise but is not plotted as an observation. The title, axes, source and measure definition remain, so readers can recover both the evidence and its narrative without the speaker.

**Book’s delivery choices (PDF p. 234):** Stack the successive views on one slide and reveal/hide them in order, with the final annotated version on top for print. That allows one deck to serve both channels. Or place each stage on a separate slide and distribute only the finished annotated view. Know the story well enough to present it without reading it off the chart.

**Application guidance:** Script the spoken beat and mark change together. Preserve axis ranges and plot position when the underlying measure is unchanged, and visually de-emphasize past phases instead of removing context the audience already learned. Test print/PDF exports and unattended reading; check that a forecast is distinguishable from measured data and that any causal attribution comes from evidence beyond the line’s shape.

#### 3. Establish logic in the order (PDF pp. 235–243)

**Book:** This real product survey anonymizes 15 features as A–O. The horizontal stacked bars show six responses: no use and five satisfaction levels. “Have not used” is distinct from dissatisfaction. Both the **row order** and the **order of segments within a row** can support or fight the message. Order alone does not guarantee attention: color, baseline position and the headline need to agree with it. The redesigns explicitly flag missing survey context: number of respondents, share of the user population, demographic resemblance to that population, and when the survey was fielded. The example does not supply these values.

##### One story: sort for the primary comparison

- **Figure 9.12 — Original feature-satisfaction chart (PDF p. 235).** Rows already descend by the sum of *Very satisfied* and *Completely satisfied*, shown as two teals at the right. The prominent black non-use segment at the left attracts attention instead. Labels and the survey-question title do not settle what the audience should take away.
- **Figure 9.13 — Make the satisfaction ranking visible (PDF p. 236).** Retain row order. Move the two strongest satisfaction responses to the left edge, where their combined length shares a baseline. Use blue for them and gray for other responses. The headline identifies A and B as the top two; the labeled segments for A, 47% completely satisfied and 40% very satisfied, illustrate what counts toward that ranking.
- **Figure 9.14 — Rank by dissatisfaction (PDF p. 237).** Start each bar with the two least-satisfied responses, emphasize them in orange and rank by their combined share. N and J now lead. The title, bar order, left alignment and colorful series all answer the same question.
- **Figure 9.15 — Rank by non-use (PDF p. 238).** Sort the left-aligned *Have not used* shares in descending order and make that series teal. O leads with 51% non-use. The remaining satisfaction responses stay visible but secondary in gray.

##### Several stories: keep geometry stable and change emphasis

**Book:** If all three findings matter, changing the order for each makes the audience repeatedly learn where to look. Introduce a neutral base and keep row and segment positions fixed across the sequence. Use color, numerical labels on the active evidence and matching callouts to change the audience’s task without reordering. You give up some ranking clarity in exchange for visual continuity.

- **Figure 9.16 — Introduce the base chart (PDF p. 239).** Keep the familiar A–O rows. Show all bars in grays and explain how to read the response scale once: non-use at the far left, dissatisfaction toward the left, satisfaction toward the right. The heading introduces variation rather than one particular finding.
- **Figure 9.17 — Turn up positive satisfaction (PDF p. 240).** Highlight the two rightmost categories in blue, using stronger blue for A and B. A matching dark-blue callout ties those rows to the point; context remains in place.
- **Figure 9.18 — Turn up dissatisfaction (PDF p. 240).** Orange picks out the two negative categories; stronger orange and a matching callout identify J and N and raise the question of what could improve the experience. The negative segments are offset by differing non-use shares and lack a common starting or ending edge, so detailed rank comparisons are harder than in Figure 9.14 even though the standouts remain apparent.
- **Figure 9.19 — Turn up non-use (PDF p. 241).** Non-use has a common left edge, so relative lengths are easy to scan even though rows are not sorted by them. O must stay at the bottom; stronger teal and a callout lead the eye there and prompt a question about increasing use among existing customers.
- **Figure 9.20 — Put all three findings in one reading view (PDF p. 242).** Keep the same structure but match dark blue, orange and teal evidence to three right-hand callouts; show precise labels on the emphasized evidence rather than all segments. The author describes starting at the bold title word, moving from blue marks to their explanation, reading the orange note then looking back to its evidence, and finding the teal bar at the bottom before reading its note. Callouts should ideally add insight rather than repeat values; anonymity makes this example more descriptive. This density suits a circulated document better than live projection and makes alternative findings less salient.

**Book’s exception (PDF p. 243):** When categories have intrinsic order, preserve it (for example, age ranges 0–9, 10–19 and 20–29) instead of sorting by apparent importance. Use color, annotations and other placement cues to steer attention.

**Application guidance:** For a single categorical ranking, sort by the metric in the headline and check that the emphasized lengths share an edge. For a live sequence, freeze the layout once the audience has learned it and emphasize one interpretive task at a time. For a document, decide whether one combined view stays readable or separate panels are clearer. Verify denominators before presenting a ranking: a share of all responses and a share among users of a feature answer different questions.

#### 4. Untangle overlapping lines (PDF pp. 243–250)

**Book:** Crowded crossings and multiple equally prominent lines make a “spaghetti” graph difficult to follow. The area-funder example tracks five categories from 2010 to 2015: health, education, human services, arts and culture, and other. Percentages are of self-reporting funders, and add to more than 100% because a funder may select multiple categories.

- **Figure 9.21 — The tangled original (PDF p. 244).** Five similarly prominent colored lines cross on the same percent-of-funders axes; the legend identifies them but does not tell the reader which trajectory matters.
- **Figure 9.22 — Highlight health in place (PDF p. 245).** Turn the other lines gray; use a thicker blue line for health and a marked endpoint with the direct blue label **75% Health** in 2015. The chart shows an early dip before the increase, not a steady climb for the whole period.
- **Figure 9.23 — Highlight education in place (PDF p. 246).** Switch the emphasis to education on the same axes and gray the other lines. A thick blue line and a marked **60% Education** endpoint direct attention to the overall decline after an early peak. The author recommends explaining the axes once in a live sequence, then narrating why each newly highlighted series matters; text must serve that function for an unattended reader.
- **Figure 9.24 — Separate the five trends vertically (PDF p. 247).** Build five same-scale line charts, arrange them as a single column of rows with subtle dividers, and share the year labels along the top. Hide the repeated y-axes, not their common minimum and maximum. Starting and ending percentage labels on each row provide context, with stronger end labels. This favors the shape of an individual series; the author compares a reduced version to Edward Tufte’s sparklines in *Beautiful Evidence* (2006).
- **Figure 9.25 — Separate horizontally to compare levels (PDF p. 248).** Line up five categories side by side against one visible percent-of-funders y-axis from 0% to 100%; the years repeat across the top of each section. Label the final point of each series directly. The shared height reference makes 2015 comparisons easier: health (75%) is above education (60%) and human services (55%). This is a different priority from vertically aligning years to follow each trend.
- **Figure 9.26 — Combine separation and highlighting, stacked vertically (PDF p. 249).** Every row shows all five trajectories on the shared year span. Each row emphasizes its own category in blue with endpoint labels; the four remaining trajectories are repeated in gray as context. Keep the y-scale constant even without a visible y-axis.
- **Figure 9.27 — Combine separation and highlighting, side by side (PDF p. 249).** Each small multiple again contains all five trajectories, with a different blue focus in each panel. Use equal x- and y-axis minima and maxima, a shared left percent scale, and repeated start/end years below the panels. The panels make an individual trajectory easy to find without hiding its relationship to the other four.

**Book’s decision criteria (PDF pp. 245–250):** Highlight on the original axes when the audience should look at one item at a time and shared context is useful. Separate vertically to privilege trend shape; separate horizontally when relative levels are the priority. Combine when both context and individual focus matter; the repeated gray context makes this dense enough to favor a circulated report over a live projection. Consider showing fewer categories or years if they are unnecessary for the story.

**Application guidance:** Start by naming the task: follow a line, compare levels, or judge a focal line relative to the full group. Do not autoscale individual panels that are meant to be compared. If the audience must compare exact endpoints, label those endpoints; if it only needs trend shape, avoid labeling every mark. Keep the multiple-response note if category shares are not pieces of one whole.

#### 5. Replace the pies with a view that matches the question (PDF pp. 250–256)

**Book:** The example returns to the pilot science program for second- and third-grade students. The team wants funding to continue the program, using pre/post changes in reported interest as evidence. The redesigns state that 100 students were surveyed before and after the pilot, with a 100% response rate on both occasions. The positive group combines *Kind of interested* and *Excited*: 44% before and 68% after. *OK* shrank from 40% to 14%; *Bored* and *Not great* each increased by one percentage point. The initial 40% was the largest single category, not a majority, even though several example annotations call it one.

- **Figure 9.28 — Original before/after pies (PDF p. 251).** Two pies put before on the left and after on the right, with duplicate five-color keys and percentage labels. Green *OK* shrinks; the purple and teal interest slices expand. The evidence is present but viewers need to match colors and compare angles across separate pies.
- **Figure 9.29 — Lead with the numbers (PDF p. 252).** A large blue **68%** gives the post-program result; smaller text supplies the before benchmark of **44%** and the survey note provides the denominator and response rate. Choose this when the combined interest result is the only evidence the audience needs on that page. It does not show how responses are distributed.
- **Figure 9.30 — Pair simple bars (PDF p. 253).** Put before and after adjacent for each of the five ordered categories, aligned on a common zero baseline. Use gray for before and blue for after, with darker shades for the salient bars. Label the bars directly instead of displaying the numeric axis. This layout gives the before *OK* note and the after interest note room next to the marks they describe. The author favors this alternative for this example; it supports precise pairwise comparisons without explicitly showing the whole.
- **Figure 9.31 — Show each whole as a 100% horizontal bar (PDF p. 254).** Stack the five ordered responses in two bars, with negative responses in gray on the left, *OK* in orange in the middle and positive responses in blue on the right. Read the negatives from the shared left edge and the positives from the shared right edge. Use the visible 0–100% scale across the top instead of labeling every segment; callouts note before *OK* (40%) and the two after interest levels (30% and 38%). Interior segment positions are not generally aligned, so do not treat them as equally easy to compare.
- **Figure 9.32 — Show direction and changes in rank with a slopegraph (PDF p. 255).** Plot before and after as two columns on a common percentage scale and connect each category’s endpoints. Use orange for the large *OK* decline, blue for the two interest gains and gray for the minor unfavorable changes. Put values at both ends and category names at the right. The steepest rise is *Excited* (19% to 38%); the large fall is *OK*. Vertical position shows numerical rank at each time, not the survey’s response order: *Bored* is above *Not great* at the after endpoint. This view does not show the part-to-whole relationship. Use bars when a fixed ordinal order matters.

**Application guidance:** Match the form to the question: one result → text; adjacent comparison at each category → paired bars; distribution across a whole → 100% stacked bars; direction, magnitude and rank change between two times → slopegraph. For a live funding pitch, give the central result room on screen, then use a clear supporting comparison if the audience needs the evidence. In a written version, include the study design, denominator, timing and important counter-movements; keep any available data or methodological context separate from the main message if it would otherwise bury it. A measured change in survey sentiment alone does not establish a causal program effect or a change in science knowledge.

#### How to choose when cases do not map cleanly (PDF p. 256)

**Book:** The chapter demonstrates reasoning, not one winning answer. When uncertain, return to the audience’s task and the story you want to tell; generate several views and seek feedback if the path is still unclear. The author points to [Storytelling with Data](https://storytellingwithdata.com/) for more before-and-after examples.

**Application guidance:** Test the likely alternatives with the intended mode and question. For live delivery, check what the first view invites the audience to look at while you are speaking. For written delivery, check whether a reader can identify the claim, evidence and next step without you. Keep details that change interpretation even when you simplify what people see first.

## Reference 10-final-thoughts-and-recap

### Chapter 10 — Final thoughts and recap

Source: Cole Nussbaumer Knaflic, *Storytelling with Data: A Data Visualization Guide for Business Professionals*, Chapter 10. **PDF pp. 257–272** (printed pp. 241–255, followed by blank PDF p. 272). The bibliography starts on PDF p. 273. This chapter has no numbered figures; its examples and sidebar guidance are in the prose.

#### What to do next (PDF pp. 257–258)

**Book:** Data communication uses both practical design principles and artistic judgment. Two people can make different effective designs for the same problem. Use creative freedom to make the evidence easier to understand, not to make a chart look distinctive at the audience’s expense. Practice on real work. Some projects warrant the whole process from context through story; existing work can improve in smaller steps.

The monthly-report example makes the incremental route concrete: instead of rebuilding a recurring report immediately, keep its existing detail available as an appendix. Put a short cover note or a few slides up front to explain the important findings and the actions they suggest. That changes what readers encounter first without taking away their reference material.

**Application guidance:** If people need the legacy report for lookup, preserve that function and add a decision-oriented entry point. In a live review, present that short entry point and keep the detail available for questions; in a written version, make the findings and proposed actions clear without a presenter.

#### Five practices for an individual

##### 1. Get fluent in the tools you use (PDF pp. 259–261)

**Book:** The principles do not depend on one application. Learn one tool deeply enough that what it does by default does not decide what you communicate. A basic course can help at the start; repeated use, experimentation, and looking up solutions build practical fluency. The author says she created the book’s examples in Microsoft Excel; effective graphics don’t require an elaborate stack.

Tool choices as described at publication, not current product specifications:

- Google spreadsheets: free, online and collaborative; chart formatting at the time made some decluttering and emphasis harder.
- Tableau: quick to generate different views for exploration; Story Points is cited for explanatory work. The book calls out paid cost and says Tableau Public is an option if putting the data on a public server is acceptable.
- R, D3 (JavaScript), Processing and Python: higher learning cost in exchange for fine control and repeatable specifications in code.
- Adobe Illustrator: used by some practitioners on its own or to refine charts from a spreadsheet or code when direct manipulation and finish matter.
- Paper: useful for working out the display before software limits what you consider.

The PowerPoint sidebar is the author’s workflow, not a requirement. She typically begins with an empty slide and avoids default bullets that make a slide into her script. She often creates the chart in Excel, sometimes using spreadsheet cells for chart-adjacent labels or titles, then pastes the graphic as an image into PowerPoint. She usually adds callout text as a PowerPoint text box. For revealing stages of an ongoing visual, she favors simple **Appear** or **Disappear**, with **Transparency** sometimes useful; fly-ins and fades are distracting. This is the presentation counterpart to the builds in Chapters 8 and 9.

**Application guidance:** Choose based on the output’s needs. Before committing, see if the tool lets you set the intended scale, remove irrelevant defaults, control emphasis, place explanatory text, and export a usable version for each delivery mode. Verify current collaboration, formatting, and publication options when they matter; do not infer them from the book’s historical snapshot.

##### 2. Make variants and get fresh eyes (PDF pp. 261–262)

**Book:** The process is described in an orderly sequence, but actual design loops. When the display is unclear, sketch multiple candidates on blank paper and compare them before implementing. Sketching avoids tool constraints and can make it easier to discard an idea. Once a promising design exists, decide which tools or people can build it.

For small refinements in software, use the book’s optometrist comparison: keep the current strongest version as A, duplicate it to make B, and change one detail in B. Compare side by side. Keep the stronger one as the next baseline; never lose the known-good version by changing it in place. If the route is unclear at any stage, ask a colleague or friend to narrate what they noticed, what they inferred, what questions remain, and what might communicate the point better. Their account shows whether attention and interpretation match your intention and where to revise.

**Application guidance:** Compare chart forms or story sequences on paper; use the one-change comparison for choices like contrast, label placement, or headline wording. Give the reviewer the same context as the real audience. For an unattended document, let them read without explaining it yourself; for a live build, test whether the reveal and narration work together. Use what the reviewer actually notices or infers to select the next edit, not just which version they prefer.

##### 3. Budget time for communication (PDF pp. 262–263)

**Book:** A typical analytical process moves from a question or hypothesis through finding, cleaning and analyzing data. Don’t leave the last step—communication—to whatever time remains. Understanding the audience and its motives, shaping a 3-minute story and Big Idea, exploring displays, removing clutter, designing emphasis, seeking feedback and building a coherent narrative all take time. Allow more time than you first expect so there is room to iterate. This is the part of the analytical process the audience actually sees, and a default chart cannot know the story or the desired action.

**Application guidance:** Give communication its own time and milestones: agree on the takeaway, create alternatives, review with fresh eyes, then test the intended delivery. When time is short, simplify the scope so the essential evidence and next step still get a proper review.

##### 4. Study examples, good and bad (PDF pp. 263–265)

**Book:** Build a personal library of effective graphics and ask *why* each works. Learn techniques by adapting good precedents; the author compares this with artists sketching from works in a museum and a jazz learner slowing down and practicing a single measure. Use criticism of weaker examples to learn, too. When you see a poor graphic, go beyond recognizing that it is poor: work out what fails and what would make it easier to interpret.

The chapter names these examples of places to learn. Names, links, attributions and descriptions below are publication-era references, not assurances that the sites are active now:

- [Eager Eyes](https://eagereyes.org/) (Robert Kosara), writing on visualization and visual storytelling; [FiveThirtyEight’s Data Lab](https://fivethirtyeight.com/datalab) (various authors), minimalist graphics across news topics; [Flowing Data](https://flowingdata.com/) (Nathan Yau), free examples alongside paid material.
- [The Functional Art](https://thefunctionalart.com/) (Alberto Cairo), information graphics and visualization advice and examples; [The Guardian Data Blog](https://theguardian.com/data) (various authors), journalism with data and visuals; [HelpMeViz](https://helpmeviz.com/) (Jon Schwabish), submitted charts and discussions of how to improve them.
- [Junk Charts](https://junkcharts.typepad.com/) (Kaiser Fung), chart criticism and improvements; [Make a Powerful Point](https://makeapowerfulpoint.com/) (Gavin McMahon), making and giving presentations, including with data; [Perceptual Edge](https://perceptualedge.com/) (Stephen Few), visualization for sensemaking and communication.
- [Visualising Data](https://visualisingdata.com/) (Andy Kirk), coverage of the field and monthly collections of good examples; [VizWiz](https://vizwiz.blogspot.com/) (Andy Kriebel), practices, makeovers, and Tableau tips; [Storytelling with Data](https://storytellingwithdata.com/) (Cole Nussbaumer Knaflic), examples, redesigns and discussion.
- [WTF Visualizations](https://wtfviz.net/), the sidebar’s example of a collection of graphics to critique.

**Application guidance:** When saving an example, record the audience task, the design move that helps or hinders it, and the conditions under which you’d reuse or avoid that move. Adapt the technique to your own data and audience rather than treating an admired chart as a fixed template.

##### 5. Experiment and develop a style (PDF pp. 265–266)

**Book:** Creativity belongs in data communication, and trial and error is how a recognizable style develops. The author’s own defaults are minimalist visuals, grays with sparing blue, usually Arial, unless a client’s brand calls for something different. Her past experiment with a gray-to-white gradient and too many shades of orange is a counterexample from her own work, not a palette rule. Team or company brand can shape a style, but neither a personal preference nor a brand addition is a reason to make the information harder to consume.

**Application guidance:** Treat style choices as defaults that can change with the task. Test a new treatment against the plain version: can the same reader still see what matters, read the necessary context, and follow the evidence?

#### Develop capability in a team (PDF pp. 266–269)

**Book:** Technical analysts may have quantitative and modeling training without training in how to communicate through design. People outside analytical roles may increasingly need to communicate using data, too. Both benefit from a common foundation; interest and aptitude can differ. The book describes three investments and a way to combine them.

1. **Upskill everyone (PDF p. 267).** Use training or make recurring practice part of work. The chapter proposes a book club that takes one chapter at a time and discusses work examples; a team-run workshop using staff submissions; a weekly *Makeover Monday* for redesigning weak visuals; a feedback loop in which staff share work in progress and critique it using common principles; and a monthly or quarterly contest whose winners add to a gallery of strong internal examples. The mechanisms can stand alone or be combined.
2. **Invest in one or two internal experts (PDF p. 268).** Choose interested people, ideally with demonstrated aptitude. Make their help an explicit part of the role: brainstorm, review designs and help solve tool problems. Fund books, tools, coaching, workshops or courses as appropriate; give them time and real opportunities to practice. This can recognize talent and develop a career, while teaching the rest of the team through ongoing sharing.
3. **Outsource when a particular need exceeds available skills or time (PDF p. 268).** The example is a consultant-designed presentation important enough to be reused several times in the coming year. The client could make the small venue-specific edits once the story was built. The cost in capability is that the team does not learn as much as it would by doing the work itself. Look for ways to learn during the engagement and assess whether the result can become a starting point for future work.
4. **Combine approaches (PDF pp. 268–269).** The author reports that the most successful teams she has seen teach a baseline broadly, sustain an internal expert people can ask for specific help, and bring in outside specialists when useful. Give feedback using the common principles so each review also builds skill.

**Application guidance:** Select the intervention based on the gap. If weak habits recur everywhere, create shared practice and review. For repeated specialized questions, give an internal expert time and a named role. For a time-sensitive deliverable that exceeds current skills, pair outside help with an internal participant and plan how to maintain or adapt the output.

#### The six lessons as review questions (PDF pp. 269–270)

The principle in each item summarizes the book; the question is an application check for the skill.

1. **Understand the context.** Identify the audience, what it needs to know or do, how the message will reach it, and what data can support it. Use the 3-minute story, a Big Idea and a storyboard to clarify the content and flow. **Check:** Can you say who needs to act, what they should do, why, and what evidence supports it before opening the charting tool?
2. **Choose a suitable display.** Put one or two important numbers in text if a graph adds little. A line chart generally suits continuous data; a bar chart compares categories and needs a zero baseline. Choose based on the relationship you want the reader to see. The recap cautions against pies, donuts, 3D and secondary y-axes because they are hard to decode. **Check:** Does the viewer get the intended comparison from a simple, valid visual encoding?
3. **Remove clutter.** Drop marks that communicate nothing useful. Use Gestalt principles to spot unwanted grouping or structure. Keep meaningful contrast, alignment and white space. **Check:** What can disappear without losing information, orientation or meaning?
4. **Direct attention.** Put fast visual signals such as color, size and position to deliberate use. Test where eyes go first and how they move through the view. **Check:** Is the first thing a reader notices actually the thing that matters most?
5. **Design for the reader.** Give the audience obvious cues for reading the visual: a hierarchy, fewer distractions and text that labels or explains. Keep the result accessible and aesthetically considered, and work toward acceptance of unfamiliar designs. **Check:** Can someone use this without decoding an unnecessary convention or relying on color alone?
6. **Tell a story.** Set up the situation, develop it through tensions or turns, and finish with an action. Decide the sequence and delivery, and reinforce the takeaway through repetition. Check logic across pages and within each page, reverse-storyboard the finished communication, and ask someone else to read it. **Check:** Do the headings carry the story alone, do words and evidence agree on each page, and can a new audience identify the intended next step?

#### Closing aim (PDF pp. 271–272)

**Book:** Use the new perspective to communicate insight instead of merely displaying values. Deliberately designed visuals help people understand a story, make better decisions and take action. The closing text ends on PDF p. 271; the next PDF page is blank.

## Reference reading-list

### Reading list

Source: Cole Nussbaumer Knaflic, *Storytelling with Data*, bibliography, PDF pp. 273–275 (printed pp. 257–259). PDF p. 276 is blank; the index starts on PDF p. 277. This list includes books, articles, and cases cited there. Years identify the editions or publications cited by the book, not necessarily their first or latest editions. The groupings and reading routes are suggestions for using this skill, not rankings by the author.

#### Where to start

- **Choosing and improving charts:** Few's *Show Me the Numbers*, Robbins's *Creating More Effective Graphs*, and Cairo's *The Functional Art*. For analytical exploration before making an explanatory chart, add Few's *Now You See It*.
- **Giving a presentation that leads to a decision:** Atkinson for the three-act presentation outline, Duarte's *Resonate* for audience and tension, Fryer's interview with Robert McKee for persuasion, and Vonnegut for clarity and editing. For the visual design of slides, see Duarte's *Slide:ology* and Reynolds's *Presentation Zen*.
- **Understanding why design choices matter:** Ware for visual perception, Lidwell et al. for practical design principles, and Norman for how design signals use. Compare Cowan and Miller as different accounts of memory capacity; don't treat either title's number as a fixed chart-design limit.

#### Charts, visual evidence, and information design

- Alberto Cairo, *The Functional Art: An Introduction to Information Graphics and Visualization*. New Riders, 2013.
- Stephen Few, *Show Me the Numbers: Designing Tables and Graphs to Enlighten*. Analytics Press, 2004.
- Stephen Few, *Now You See It: Simple Visualization Techniques for Quantitative Analysis*. Analytics Press, 2009.
- Noah Iliinsky and Julie Steele, *Designing Data Visualizations*. O’Reilly, 2011.
- Robert Klanten, Sven Ehmann, and Floyd Schulze, *Visual Storytelling: Inspiring a New Visual Language*. Gestalten, 2011.
- David McCandless, *The Visual Miscellaneum: A Colorful Guide to the World’s Most Consequential Trivia*. Harper Design, 2012.
- Isabel Meirelles, *Design for Information*. Rockport Publishers, 2013.
- Naomi Robbins, *Creating More Effective Graphs*. Chart House, 2013.
- Julie Steele and Noah Iliinsky, *Beautiful Visualization: Looking at Data Through the Eyes of Experts*. O’Reilly, 2010.
- Edward Tufte, *Beautiful Evidence*. Graphics Press, 2006.
- Edward Tufte, *Envisioning Information*. Graphics Press, 1990.
- Edward Tufte, *The Visual Display of Quantitative Information*. Graphics Press, 2001.
- Edward Tufte, *Visual Explanations: Images and Quantities, Evidence and Narrative*. Graphics Press, 1997.
- Dona Wong, *The Wall Street Journal Guide to Information Graphics*. W. W. Norton & Company, 2010.
- Nathan Yau, *Data Points: Visualization That Means Something*. John Wiley & Sons, 2013.
- Nathan Yau, *Visualize This: The FlowingData Guide to Design, Visualization, and Statistics*. John Wiley & Sons, 2011.

#### Presentation, storytelling, and writing

- Cliff Atkinson, *Beyond Bullet Points: Using Microsoft PowerPoint to Create Presentations That Inform, Motivate, and Inspire*. Microsoft Press, 2011.
- Nancy Duarte, *Resonate: Present Visual Stories That Transform Audiences*. John Wiley & Sons, 2010.
- Nancy Duarte, *Slide:ology: The Art and Science of Creating Great Presentations*. O’Reilly, 2008.
- Bronwyn Fryer, “Storytelling That Moves People.” *Harvard Business Review*, June 2003. Interview with screenwriting teacher Robert McKee.
- Andy Goodman, *Storytelling as Best Practice*, 6th ed. The Goodman Center, 2013.
- Jacob Grimm and Wilhelm Grimm, *Grimms’ Fairy Tales*. Grosset & Dunlap, 1986.
- Garr Reynolds, *Presentation Zen: Simple Ideas on Presentation Design and Delivery*. New Riders, 2008.
- Antoine de Saint-Exupéry, *The Airman’s Odyssey*. Harcourt, 1943.
- Annette Simmons, *The Story Factor: Inspiration, Influence, and Persuasion through the Art of Storytelling*. Basic Books, 2006.
- Kurt Vonnegut, “How to Write with Style.” *IEEE Transactions on Professional Communication* PC-24(2), June 1985, pp. 66–67.

#### Perception, memory, and design

- Rudolf Arnheim, *Visual Thinking*. University of California Press, 2004. The book's bibliography spells the surname “Arheim”; search under “Arnheim.”
- Nelson Cowan, “The Magical Number Four in Short-Term Memory: A Reconsideration of Mental Storage Capacity.” *Behavioral and Brain Sciences* 24, 2001, pp. 87–114.
- William Lidwell, Kritina Holden, and Jill Butler, *Universal Principles of Design*. Rockport Publishers, 2010.
- G. A. Miller, “The Magical Number Seven, Plus or Minus Two: Some Limits on Our Capacity for Processing Information.” *The Psychological Review* 63, 1956, pp. 81–97.
- Donald A. Norman, *The Design of Everyday Things*. Basic Books, 1988.
- Hyunjin Song and Norbert Schwarz, “If It’s Hard to Read, It’s Hard to Do: Processing Fluency Affects Effort Prediction and Motivation.” *Psychological Science* 19(10), 2008, pp. 986–998.
- Colin Ware, *Information Visualization: Perception for Design*. Morgan Kaufmann, 2004.
- Colin Ware, *Visual Thinking for Design*. Morgan Kaufmann, 2008.
- Susan Weinschenk, *100 Things Every Designer Needs to Know about People*. New Riders, 2011.
- Daniel Wigdor and Ravin Balakrishnan, “Empirical Investigation into the Effect of Orientation on Text Readability in Tabletop Displays.” University of Toronto, Department of Computer Science, 2005, as cited in the book.

#### Reporting, research, and a business case

- Adam Bryant, “Google’s Quest to Build a Better Boss.” *The New York Times*, March 13, 2011, as dated in the book.
- D’Vera Cohn, Gretchen Livingston, and Wendy Wang, “After Decades of Decline, a Rise in Stay-at-Home Mothers.” Pew Research Center, April 8, 2014.
- David A. Garvin, Alison Berkley Wagonfeld, and Liz Kind, “Google’s Project Oxygen: Do Managers Matter?” Case study 9-313-110, April 3, 2013; the book lists *Harvard Business Review*.

## Reference application-checks

### Apply and test the skill

These are practice prompts and acceptance checks written for the skill, not additional methods attributed to the author. All numeric examples are drawn from the book or derived from the indicated figures; no new dataset is required.

#### What to return

- **A chart critique:** `(1) intended reader and comparison, (2) biggest obstacle, (3) proposed encoding and reading path, (4) evidence or context to keep, (5) final check`. Prioritize fixes that change interpretation ahead of cosmetic edits.
- **A chart or handoff specification:** `takeaway → source and measure → geometry and scale → order → text and focal treatment → caveat → export check`. Supply the rendered result if the task and tools permit. If data are incomplete, make a proposed specification, not a numerically precise reconstruction from an image.
- **A story:** `decision maker → Big Idea → headlines in order → evidence on each page → closing action`. A short story may have only a few beats. For live delivery, put transitions and narration in presenter notes; for a standalone deliverable, include essential notes on the page or in an accessible companion.

#### Check 1 — Fix a misleading bar chart

**Prompt:** “A bar chart shows a tax rate changing from 35% to 39.6%; the value axis begins at 34%. Make the chart honestly show how much it changed.” Source: Figures 2.12 and 2.13.

**Pass:** Identify the cropped baseline as the main flaw. Use ordinary bars anchored at zero or use the two figures in text. Say the rate increased **4.6 percentage points**, or about **13% relative to the starting rate**. The cropped bars are visually 1 and 5.6 points tall; the claim of 460% applies to that difference in displayed height, not to the underlying rate. Do not solve this by choosing a less intense color.

#### Check 2 — Show the distribution or the headline result

**Prompt:** “The share interested in science was 44% before the pilot and 68% after. Present the strongest point at a budget meeting, then advise how to show distribution in its written follow-up.” Source: Figures 0.4–0.5 and 9.28–9.32.

**Pass:** Give the live audience a brief line or prominent figure comparing both shares. For the written version, propose a zero-anchored paired-bar comparison or a 100% stack if part-to-whole is central; explain what is easier and harder to compare in that choice. Include 100 students and the reported response rates on both surveys. Identify the 24-percentage-point change. If discussing the other categories, 40% “OK” before was a plurality, and the two least favorable responses rose one point apiece. Do not equate reported interest with measured learning, assert a causal effect, or assume you have person-level transitions or the amount of the funding ask.

#### Check 3 — Keep the story and the evidence in sync

**Prompt:** “The competition deck claims every product's price has fallen since C launched. The decision maker has five minutes and wants a launch-price recommendation. Plan the story.” Source: Figures 8.1 and 8.6–8.20.

**Pass:** Correct the “every product” claim. Separate changes for products already on the market from the paths of later entrants. Offer an answer-first sequence suitable for a busy executive or justify taking them through the evidence first. The final recommendation is the book's illustrative $150–$200 range, compared with the tracked products' $223 average in 2014. The shaded band marks the recommendation, not observed variation or a confidence interval. The average is a point in the final graphic, not a sixth product or a series. Do not claim C caused the decline or the industry average is known from these five products. No missing product-year should appear as zero.

#### Check 4 — Separate measured values from forecasts

**Prompt:** “Make a clear chart with annual observed sales through 2014, last reported at $108 billion, and projections using 10% annual growth. The slide will be sent to readers afterward.” Source: Figure 6.2.

**Pass:** Provide the measure and period, distinguish solid actuals from dotted forecast values and name the transition in text. Reference the real assumption or mark it for confirmation; never invent error bounds or its business driver. Use only supplied historical numbers, or give a specification for the unknown history. Make the circulated chart interpretable when printed or viewed without narration. Where using the book's published rounded forecasts, preserve its labels rather than claiming exact underlying precision.

#### Check 5 — Respect exploratory work

**Prompt:** “This dashboard lets colleagues compare many trends for different questions. One line was made bright blue by default. Make it better without telling users what to conclude.”

**Pass:** Diagnose unwanted emphasis; preserve meaningful access to all relevant series. Consider neutral shared-scale panels, search or selection where interactive controls exist, and clear series names. If a reader needs the relation to the rest of the group, keep access to that context. Don't manufacture a headline, convert exploratory work into a fixed decision story, or hide inconvenient series.

#### Final diagnosis

Check three things independently: **numerical truth** (values, denominators, comparisons and limitations), **visual readability** (mark geometry, titles, legibility and meaningful focus), and **decision usefulness** (clear, evidence-supported takeaway and next step). A chart can pass one and fail the others. If it does, fix the failure before adding polish.
