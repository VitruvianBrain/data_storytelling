# Five model visuals, dissected as recipes

Source: *Storytelling with Data*, Chapter 6 (PDF pp. 167–179). These designs describe the source figures, not fixed style tokens or datasets to reuse. Recreate the design logic with the user's own data and verified labels. Other designs can work; be able to explain each choice.

## Fig 6.1 (PDF p. 168): Line with historical comparison and target

**Question:** How far is a giving campaign into its month-long run, and how is progress tracking relative to last year and the goal?

1. Plot cumulative money raised against elapsed days on a shared 0–30-day scale. The current line stops on day 10; do not extend it with invented values. Last year's line runs to the end of the month.
2. Make current progress the darker, thicker blue. Put a dot on the last known point and attach the direct label and the bold amount ($33,967). Use a thinner, paler blue with a smaller marker and label for the earlier year's final value ($51,400).
3. Use a light horizontal reference labeled `GOAL` at $50,000; don't let it compete with the current line. Keep the two axis titles, with lighter axes than the data marks and a large dark-gray title. Use full dollar labels at this scale. The example uses ticks every five days; choose weekly ticks or grouped week labels if that's what readers navigate by.

**Check:** The target, current total and last year's curve are distinguishable; a previous end total isn't mistaken for a same-day comparison, and the unobserved part of the current run stays empty.

## Fig 6.2 (PDF p. 170): Annotated time series with forecast

**Question:** What changed in sales over time, where do observed results end, and what are the projected values?

1. Plot sales in billions of dollars by year. Actuals are a solid blue line; the forecast continues in the same hue but with a thinner dotted line to signal lower certainty. Label the period groups as actual and forecast under the years. In this example the **forecast area of the horizontal axis strip** is shaded, not the entire plotting region.
2. Group annotations over their relevant spans: 7–8% annual growth in 2006–09, a 22% increase in 2010 with illustrative driver placeholders, 8–9% annual growth in 2011–14, and a 10% annual growth assumption from 2015. Use bold blue years and quieter explanatory text. Do not copy the example driver placeholders as facts about a real business.
3. Use outlined markers only at selected historical anchors, and smaller filled markers for the dotted forecast. Highlight the last actual ($108 billion) with a bold data label and show projected labels. Leave most historical numbers to the axis: the main use of the history is trend. Put the source and explanation for the forecast assumption below the plot.

**Check:** Actual versus projected is clear without color. The change in line style marks a change of status, not a second unrelated series. If only one actual value is available, show a point and start the forecast there, without inventing a historical line. Explain assumptions, and show an uncertainty band only if there are defensible bounds to plot.

## Fig 6.3 (PDF p. 172): 100% stacked columns with a common comparison edge

**Question:** Is a higher share of consulting projects missing goals over time?

1. Divide quarterly projects into Miss, Meet and Exceed; normalize each quarter to 100%. Place Miss at the bottom, where it has a common zero edge, and Exceed at the top, where it shares the top edge. Accept that Meet is harder to compare in the middle; if that matters, show those shares on a common baseline in a separate view.
2. Give Miss the burnt-red accent, keep the others in different grays, and use large white labels inside selected later Miss segments. Bring attention to the last bars with a right-aligned annotation aligned near the top with the legend. The latest shown Miss share is 42% (Q3 2015); the book’s annotation describes it as more than one-third.
3. Use upper-left alignment for the title and legend, meaningful axis text, and year labels grouping quarters instead of repeating every year. Include the relevant totals in a footnote: project counts grew from 230 in early 2013 to nearly 270 in Q3 2015. The equal-height stacks don't show the changing denominator.

**Check:** The first comparison is the same segment across time and there is no confusion between count and share. Retain the totals even when the primary chart uses percentages.

## Fig 6.4 (PDF p. 174): Positive/negative stacked columns with a visible gap

**Question:** How far might future director staffing be below need under the forecast assumptions?

1. Start with a current headcount bar, then future fiscal-year columns. In blue, show the directors remaining from today's group above zero. Show attrition as a lighter blue negative segment below zero. In two greens above the remaining base, stack promotions and directors from acquisitions.
2. Show unmet need above the staffed total with a thin outline and no fill. Put the largest black numbers in these open blocks (from 28 to 112 across the forecast); place the matching gap label at the right. Match the other right-hand labels to the adjacent series colors and order. The unfilled part is a measured gap, not missing data.
3. Keep a muted vertical count axis with both positive and negative values. Emphasize only gap values; keep the bottom footnote for assumptions and method. The large black numbers invite the reader to see the gap first and scan down to the attrition series for context.

**Check:** The positive blocks represent remaining headcount and additions; someone reading the accounting must not subtract attrition twice. Make “required headcount minus expected staffed headcount” clear in any adaptation.

## Fig 6.5 (PDF p. 177): Ordered horizontal stacks with ranked response parts

**Question:** Which development priorities were most frequently selected, and as which rank?

1. Create a zero-anchored horizontal stack for each priority, with three parts in a fixed order: first, second, third choice. The three shades go from darkest to lightest to reinforce the order. The horizontal layout lets long names stay horizontal.
2. Order rows by total share of responses shown for the item. Highlight the top three in blue across name, total and bar: Education (45%), Agriculture and rural development (37%), and Poverty reduction (32%). Draw the remaining rows in grays without dropping their data.
3. Supply a `TOTAL %` column and keep small, left-aligned interior labels as secondary exact values. Put the rank key directly over the marks, bolding rank words. Omit the redundant horizontal axis because totals and components are labeled. In an adaptation, specify the denominator, wording and choice rules; the source footnote states 4,392 respondents, includes the question context, and notes that the top 15 are shown. Displayed totals and rounded components may not add exactly.

**Check:** Ranking is by total, not just first-choice share. Color intensity means position in the rank key, while bar length means percentage; those are not interchangeable. Do not normalize these variable-length bars to 100%.
