# Apply and test the skill

These are practice prompts and acceptance checks written for the skill, not additional methods attributed to the author. All numeric examples are drawn from the book or derived from the indicated figures; no new dataset is required.

## What to return

- **A chart critique:** `(1) intended reader and comparison, (2) biggest obstacle, (3) proposed encoding and reading path, (4) evidence or context to keep, (5) final check`. Prioritize fixes that change interpretation ahead of cosmetic edits.
- **A chart or handoff specification:** `takeaway → source and measure → geometry and scale → order → text and focal treatment → caveat → export check`. Supply the rendered result if the task and tools permit. If data are incomplete, make a proposed specification, not a numerically precise reconstruction from an image.
- **A story:** `decision maker → Big Idea → headlines in order → evidence on each page → closing action`. A short story may have only a few beats. For live delivery, put transitions and narration in presenter notes; for a standalone deliverable, include essential notes on the page or in an accessible companion.

## Check 1 — Fix a misleading bar chart

**Prompt:** “A bar chart shows a tax rate changing from 35% to 39.6%; the value axis begins at 34%. Make the chart honestly show how much it changed.” Source: Figures 2.12 and 2.13.

**Pass:** Identify the cropped baseline as the main flaw. Use ordinary bars anchored at zero or use the two figures in text. Say the rate increased **4.6 percentage points**, or about **13% relative to the starting rate**. The cropped bars are visually 1 and 5.6 points tall; the claim of 460% applies to that difference in displayed height, not to the underlying rate. Do not solve this by choosing a less intense color.

## Check 2 — Show the distribution or the headline result

**Prompt:** “The share interested in science was 44% before the pilot and 68% after. Present the strongest point at a budget meeting, then advise how to show distribution in its written follow-up.” Source: Figures 0.4–0.5 and 9.28–9.32.

**Pass:** Give the live audience a brief line or prominent figure comparing both shares. For the written version, propose a zero-anchored paired-bar comparison or a 100% stack if part-to-whole is central; explain what is easier and harder to compare in that choice. Include 100 students and the reported response rates on both surveys. Identify the 24-percentage-point change. If discussing the other categories, 40% “OK” before was a plurality, and the two least favorable responses rose one point apiece. Do not equate reported interest with measured learning, assert a causal effect, or assume you have person-level transitions or the amount of the funding ask.

## Check 3 — Keep the story and the evidence in sync

**Prompt:** “The competition deck claims every product's price has fallen since C launched. The decision maker has five minutes and wants a launch-price recommendation. Plan the story.” Source: Figures 8.1 and 8.6–8.20.

**Pass:** Correct the “every product” claim. Separate changes for products already on the market from the paths of later entrants. Offer an answer-first sequence suitable for a busy executive or justify taking them through the evidence first. The final recommendation is the book's illustrative $150–$200 range, compared with the tracked products' $223 average in 2014. The shaded band marks the recommendation, not observed variation or a confidence interval. The average is a point in the final graphic, not a sixth product or a series. Do not claim C caused the decline or the industry average is known from these five products. No missing product-year should appear as zero.

## Check 4 — Separate measured values from forecasts

**Prompt:** “Make a clear chart with annual observed sales through 2014, last reported at $108 billion, and projections using 10% annual growth. The slide will be sent to readers afterward.” Source: Figure 6.2.

**Pass:** Provide the measure and period, distinguish solid actuals from dotted forecast values and name the transition in text. Reference the real assumption or mark it for confirmation; never invent error bounds or its business driver. Use only supplied historical numbers, or give a specification for the unknown history. Make the circulated chart interpretable when printed or viewed without narration. Where using the book's published rounded forecasts, preserve its labels rather than claiming exact underlying precision.

## Check 5 — Respect exploratory work

**Prompt:** “This dashboard lets colleagues compare many trends for different questions. One line was made bright blue by default. Make it better without telling users what to conclude.”

**Pass:** Diagnose unwanted emphasis; preserve meaningful access to all relevant series. Consider neutral shared-scale panels, search or selection where interactive controls exist, and clear series names. If a reader needs the relation to the rest of the group, keep access to that context. Don't manufacture a headline, convert exploratory work into a fixed decision story, or hide inconvenient series.

## Final diagnosis

Check three things independently: **numerical truth** (values, denominators, comparisons and limitations), **visual readability** (mark geometry, titles, legibility and meaningful focus), and **decision usefulness** (clear, evidence-supported takeaway and next step). A chart can pass one and fail the others. If it does, fix the failure before adding polish.
