# Context before charts

Source: Cole Nussbaumer Knaflic, *Storytelling with Data*, Introduction (PDF pp. 17–33) and Chapter 1 (PDF pp. 35–49). The PDF page index is one-based; subtract 16 for the corresponding printed pages in the main text.

## What goes wrong before the work starts

People learn mathematics and language separately, while telling a story with numbers requires both. As more people gain access to data and chart tools, it gets easier to publish a confusing visual. A tool cannot know the reader, the stake, or the conclusion. Software fluency helps you execute, but it does not replace judgment. The author draws on credit-risk work, Google People Analytics (including Project Oxygen), and teaching. This is a tool-independent method, even though many of the book’s charts were made in Excel.

**Fig 0.1 (PDF p. 17).** A montage of ineffective graphs sets up the problem: familiar software outputs, heavy decoration and color, legends and dense displays, but no clear instruction about what matters.

### Three opening transformations

- **Fig 0.2 → Fig 0.3 (PDF p. 20), service tickets.** Replace the default paired monthly bars, relatively loud colors and legend with two directly labeled lines. Keep the line for work completed prominent. Annotate that two people left in May, volumes were almost matched for the next two months, and the team fell behind as incoming volume rose in August. Tell the reader up front that the ask is to approve two full-time hires to replace departures. Cite the dashboard and offer the underlying workload and headcount analysis rather than putting it all on the page. Chapters 3–5 explain the design in stages.
- **Fig 0.4 → Fig 0.5 (PDF p. 21), science survey.** Replace the two pies and their color keys with five pairs of **vertical bars**, ordered from bored to excited. Keep the before bars gray, the after bars blue, and make the positive after responses the strongest blue. The bar labels provide exact percentages. The largest before response was “OK” (40%, a plurality); positive responses sum to 44% before and 68% after. The book’s annotation calls the 40% a majority, but the plotted values support “largest category,” not “majority.” The source note gives 100 students and a 100% response rate for both surveys. A pre/post shift supports a descriptive headline; these marginal totals do not establish which individual children changed answers.
- **Fig 0.6 → Fig 0.7 (PDF p. 22), retail price.** Replace a crowded collection of year-colored bars with gray trajectories labeled by product and an action headline in blue. A shaded $150–$200 horizontal band and label show the proposed range; a dark-blue point and `AVG` label at the right show the latest average of $223. The band is not an uncertainty interval and the average is not a time series. Chapter 8 shows the full process and builds this final overlay.

## Decide whether you are exploring or explaining

- **Exploration:** Look for patterns, anomalies, and explanations. Inspect multiple slices or hypotheses. Think of opening many oysters to find a few pearls. An exploratory view can be useful to its intended analyst; that alone does not make it the right view for a decision.
- **Explanation:** Decide what the target audience needs to understand, then communicate the meaningful findings with context and relevant evidence. Do not send the audience back through all the exploratory views to prove that you did the work. Make supporting detail available where useful. Do not cut conflicting evidence that changes what a reasonable reader would conclude.

## Work through who, what, and how

| Question | What to decide |
|---|---|
| **Who?** | Name the decision maker or specific reader. What do they already know, trust or doubt? Is this your first encounter? Will they need to understand the method before they trust you? Treat them as the main actor. Split communications by audience when they have different needs or authority. |
| **What?** | State the understanding, decision or action you need. Use a verb: approve, choose, adopt, investigate, reduce or discuss. Don't assume the audience will interpret your work for you. If an explicit recommendation is inappropriate, present tangible options or useful next steps. |
| **What format and tone?** | Say whether interpretation will be guided, independent, or a mix. Decide on the desired tone (e.g. urgent, celebratory, clinical). Do this before choosing how much detail to show or how forcefully to style it. |
| **How?** | Select the data that supports the point, and allow for relevant objections and checks. Consider evidence the audience already knows, evidence that needs explanation, and evidence that may limit the apparent result. |

**Fig 1.1 (PDF p. 40), communication continuum.** The hand-drawn diagram places live delivery on the left and a written document or email on the right. Two unnumbered curves cross as presenter control falls and the need for explicit detail rises; a dashed line marks the hybrid “slideument.” At the live end, the presenter controls sequence and speed and can answer questions; at the written end, the reader controls the path and needs enough detail to interpret the contents independently. Identify the main use of a hybrid. A live slide should reinforce what you say, not serve as your script; write notes separately, rehearse aloud including transitions, and try a dry run with someone else.

### Elicit missing context

1. What background is essential? Who can make this decision, what do they know, and what predisposes them for or against the message?
2. Is the evidence available and familiar? Where is the case weakest, and what counterevidence should it address?
3. What counts as success? If the meeting were cut short or you had only one sentence, what would you say? The last two questions are especially useful for cutting material and shaping the final message.

### Prepare three progressively richer versions

1. **Big Idea:** Use Nancy Duarte’s criteria: a distinct point of view, what is at stake, and a complete sentence. Avoid an interchangeable label such as “Summer program results.” Name what the result means or what the reader can do.
2. **Three-minute story:** Explain the essential situation, evidence and conclusion without slides. A prepared short version survives a shortened agenda, impromptu questions, or a chance conversation. Start with this longer version if it is easier, then distill it to the Big Idea.
3. **Storyboard:** Sketch one unit of meaning per card. Try alternative orders and cut weak links while edits are cheap. Start with removable notes, paper or a whiteboard; postpone detailed software work until the underlying story makes sense. Ask the requester to react to the outline while it is still easy to change.

### Walkthrough: the summer science pilot

The book reframes the same analysis for different readers. Past parents, potential students and their parents, fellow teachers, and the budget committee would not all get the same message or ask. For the committee, the request is funding to keep the pilot running. Show the before/after survey; do not make up the amount of the funding request. The longer story starts with the difficulty of getting incoming fourth-graders to engage with science, describes the pilot's early exposure for elementary school children (mostly second- and third-graders in this example), notes the shift in expressed interest, and recommends continuing and expanding the program.

**Fig 1.2 (PDF p. 49).** The yellow notes form a two-row, three-column outline: define the attitude problem; illustrate it with assignment grades over the school year; consider options including a pilot; explain the pilot and its goals; show the pre/post evidence; recommend expansion and ask for funding. The notes are a plan for what to communicate, not additional data. The example ends with the recommendation; moving it up front is an option if the reader will otherwise miss the point.

## Brief to use on a real request

Fill in: **decision maker → their stakes and likely questions → decision or action → strongest comparison → material caveat → tone and medium → Big Idea → headlines in order**. Leave an explicit blank for an unknown fact. If the evidence does not justify the original conclusion, revise the Big Idea before designing the chart.
