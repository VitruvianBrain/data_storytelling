# Chapter 10 — Final thoughts and recap

Source: Cole Nussbaumer Knaflic, *Storytelling with Data: A Data Visualization Guide for Business Professionals*, Chapter 10. **PDF pp. 257–272** (printed pp. 241–255, followed by blank PDF p. 272). The bibliography starts on PDF p. 273. This chapter has no numbered figures; its examples and sidebar guidance are in the prose.

## What to do next (PDF pp. 257–258)

**Book:** Data communication uses both practical design principles and artistic judgment. Two people can make different effective designs for the same problem. Use creative freedom to make the evidence easier to understand, not to make a chart look distinctive at the audience’s expense. Practice on real work. Some projects warrant the whole process from context through story; existing work can improve in smaller steps.

The monthly-report example makes the incremental route concrete: instead of rebuilding a recurring report immediately, keep its existing detail available as an appendix. Put a short cover note or a few slides up front to explain the important findings and the actions they suggest. That changes what readers encounter first without taking away their reference material.

**Application guidance:** If people need the legacy report for lookup, preserve that function and add a decision-oriented entry point. In a live review, present that short entry point and keep the detail available for questions; in a written version, make the findings and proposed actions clear without a presenter.

## Five practices for an individual

### 1. Get fluent in the tools you use (PDF pp. 259–261)

**Book:** The principles do not depend on one application. Learn one tool deeply enough that what it does by default does not decide what you communicate. A basic course can help at the start; repeated use, experimentation, and looking up solutions build practical fluency. The author says she created the book’s examples in Microsoft Excel; effective graphics don’t require an elaborate stack.

Tool choices as described at publication, not current product specifications:

- Google spreadsheets: free, online and collaborative; chart formatting at the time made some decluttering and emphasis harder.
- Tableau: quick to generate different views for exploration; Story Points is cited for explanatory work. The book calls out paid cost and says Tableau Public is an option if putting the data on a public server is acceptable.
- R, D3 (JavaScript), Processing and Python: higher learning cost in exchange for fine control and repeatable specifications in code.
- Adobe Illustrator: used by some practitioners on its own or to refine charts from a spreadsheet or code when direct manipulation and finish matter.
- Paper: useful for working out the display before software limits what you consider.

The PowerPoint sidebar is the author’s workflow, not a requirement. She typically begins with an empty slide and avoids default bullets that make a slide into her script. She often creates the chart in Excel, sometimes using spreadsheet cells for chart-adjacent labels or titles, then pastes the graphic as an image into PowerPoint. She usually adds callout text as a PowerPoint text box. For revealing stages of an ongoing visual, she favors simple **Appear** or **Disappear**, with **Transparency** sometimes useful; fly-ins and fades are distracting. This is the presentation counterpart to the builds in Chapters 8 and 9.

**Application guidance:** Choose based on the output’s needs. Before committing, see if the tool lets you set the intended scale, remove irrelevant defaults, control emphasis, place explanatory text, and export a usable version for each delivery mode. Verify current collaboration, formatting, and publication options when they matter; do not infer them from the book’s historical snapshot.

### 2. Make variants and get fresh eyes (PDF pp. 261–262)

**Book:** The process is described in an orderly sequence, but actual design loops. When the display is unclear, sketch multiple candidates on blank paper and compare them before implementing. Sketching avoids tool constraints and can make it easier to discard an idea. Once a promising design exists, decide which tools or people can build it.

For small refinements in software, use the book’s optometrist comparison: keep the current strongest version as A, duplicate it to make B, and change one detail in B. Compare side by side. Keep the stronger one as the next baseline; never lose the known-good version by changing it in place. If the route is unclear at any stage, ask a colleague or friend to narrate what they noticed, what they inferred, what questions remain, and what might communicate the point better. Their account shows whether attention and interpretation match your intention and where to revise.

**Application guidance:** Compare chart forms or story sequences on paper; use the one-change comparison for choices like contrast, label placement, or headline wording. Give the reviewer the same context as the real audience. For an unattended document, let them read without explaining it yourself; for a live build, test whether the reveal and narration work together. Use what the reviewer actually notices or infers to select the next edit, not just which version they prefer.

### 3. Budget time for communication (PDF pp. 262–263)

**Book:** A typical analytical process moves from a question or hypothesis through finding, cleaning and analyzing data. Don’t leave the last step—communication—to whatever time remains. Understanding the audience and its motives, shaping a 3-minute story and Big Idea, exploring displays, removing clutter, designing emphasis, seeking feedback and building a coherent narrative all take time. Allow more time than you first expect so there is room to iterate. This is the part of the analytical process the audience actually sees, and a default chart cannot know the story or the desired action.

**Application guidance:** Give communication its own time and milestones: agree on the takeaway, create alternatives, review with fresh eyes, then test the intended delivery. When time is short, simplify the scope so the essential evidence and next step still get a proper review.

### 4. Study examples, good and bad (PDF pp. 263–265)

**Book:** Build a personal library of effective graphics and ask *why* each works. Learn techniques by adapting good precedents; the author compares this with artists sketching from works in a museum and a jazz learner slowing down and practicing a single measure. Use criticism of weaker examples to learn, too. When you see a poor graphic, go beyond recognizing that it is poor: work out what fails and what would make it easier to interpret.

The chapter names these examples of places to learn. Names, links, attributions and descriptions below are publication-era references, not assurances that the sites are active now:

- [Eager Eyes](https://eagereyes.org/) (Robert Kosara), writing on visualization and visual storytelling; [FiveThirtyEight’s Data Lab](https://fivethirtyeight.com/datalab) (various authors), minimalist graphics across news topics; [Flowing Data](https://flowingdata.com/) (Nathan Yau), free examples alongside paid material.
- [The Functional Art](https://thefunctionalart.com/) (Alberto Cairo), information graphics and visualization advice and examples; [The Guardian Data Blog](https://theguardian.com/data) (various authors), journalism with data and visuals; [HelpMeViz](https://helpmeviz.com/) (Jon Schwabish), submitted charts and discussions of how to improve them.
- [Junk Charts](https://junkcharts.typepad.com/) (Kaiser Fung), chart criticism and improvements; [Make a Powerful Point](https://makeapowerfulpoint.com/) (Gavin McMahon), making and giving presentations, including with data; [Perceptual Edge](https://perceptualedge.com/) (Stephen Few), visualization for sensemaking and communication.
- [Visualising Data](https://visualisingdata.com/) (Andy Kirk), coverage of the field and monthly collections of good examples; [VizWiz](https://vizwiz.blogspot.com/) (Andy Kriebel), practices, makeovers, and Tableau tips; [Storytelling with Data](https://storytellingwithdata.com/) (Cole Nussbaumer Knaflic), examples, redesigns and discussion.
- [WTF Visualizations](https://wtfviz.net/), the sidebar’s example of a collection of graphics to critique.

**Application guidance:** When saving an example, record the audience task, the design move that helps or hinders it, and the conditions under which you’d reuse or avoid that move. Adapt the technique to your own data and audience rather than treating an admired chart as a fixed template.

### 5. Experiment and develop a style (PDF pp. 265–266)

**Book:** Creativity belongs in data communication, and trial and error is how a recognizable style develops. The author’s own defaults are minimalist visuals, grays with sparing blue, usually Arial, unless a client’s brand calls for something different. Her past experiment with a gray-to-white gradient and too many shades of orange is a counterexample from her own work, not a palette rule. Team or company brand can shape a style, but neither a personal preference nor a brand addition is a reason to make the information harder to consume.

**Application guidance:** Treat style choices as defaults that can change with the task. Test a new treatment against the plain version: can the same reader still see what matters, read the necessary context, and follow the evidence?

## Develop capability in a team (PDF pp. 266–269)

**Book:** Technical analysts may have quantitative and modeling training without training in how to communicate through design. People outside analytical roles may increasingly need to communicate using data, too. Both benefit from a common foundation; interest and aptitude can differ. The book describes three investments and a way to combine them.

1. **Upskill everyone (PDF p. 267).** Use training or make recurring practice part of work. The chapter proposes a book club that takes one chapter at a time and discusses work examples; a team-run workshop using staff submissions; a weekly *Makeover Monday* for redesigning weak visuals; a feedback loop in which staff share work in progress and critique it using common principles; and a monthly or quarterly contest whose winners add to a gallery of strong internal examples. The mechanisms can stand alone or be combined.
2. **Invest in one or two internal experts (PDF p. 268).** Choose interested people, ideally with demonstrated aptitude. Make their help an explicit part of the role: brainstorm, review designs and help solve tool problems. Fund books, tools, coaching, workshops or courses as appropriate; give them time and real opportunities to practice. This can recognize talent and develop a career, while teaching the rest of the team through ongoing sharing.
3. **Outsource when a particular need exceeds available skills or time (PDF p. 268).** The example is a consultant-designed presentation important enough to be reused several times in the coming year. The client could make the small venue-specific edits once the story was built. The cost in capability is that the team does not learn as much as it would by doing the work itself. Look for ways to learn during the engagement and assess whether the result can become a starting point for future work.
4. **Combine approaches (PDF pp. 268–269).** The author reports that the most successful teams she has seen teach a baseline broadly, sustain an internal expert people can ask for specific help, and bring in outside specialists when useful. Give feedback using the common principles so each review also builds skill.

**Application guidance:** Select the intervention based on the gap. If weak habits recur everywhere, create shared practice and review. For repeated specialized questions, give an internal expert time and a named role. For a time-sensitive deliverable that exceeds current skills, pair outside help with an internal participant and plan how to maintain or adapt the output.

## The six lessons as review questions (PDF pp. 269–270)

The principle in each item summarizes the book; the question is an application check for the skill.

1. **Understand the context.** Identify the audience, what it needs to know or do, how the message will reach it, and what data can support it. Use the 3-minute story, a Big Idea and a storyboard to clarify the content and flow. **Check:** Can you say who needs to act, what they should do, why, and what evidence supports it before opening the charting tool?
2. **Choose a suitable display.** Put one or two important numbers in text if a graph adds little. A line chart generally suits continuous data; a bar chart compares categories and needs a zero baseline. Choose based on the relationship you want the reader to see. The recap cautions against pies, donuts, 3D and secondary y-axes because they are hard to decode. **Check:** Does the viewer get the intended comparison from a simple, valid visual encoding?
3. **Remove clutter.** Drop marks that communicate nothing useful. Use Gestalt principles to spot unwanted grouping or structure. Keep meaningful contrast, alignment and white space. **Check:** What can disappear without losing information, orientation or meaning?
4. **Direct attention.** Put fast visual signals such as color, size and position to deliberate use. Test where eyes go first and how they move through the view. **Check:** Is the first thing a reader notices actually the thing that matters most?
5. **Design for the reader.** Give the audience obvious cues for reading the visual: a hierarchy, fewer distractions and text that labels or explains. Keep the result accessible and aesthetically considered, and work toward acceptance of unfamiliar designs. **Check:** Can someone use this without decoding an unnecessary convention or relying on color alone?
6. **Tell a story.** Set up the situation, develop it through tensions or turns, and finish with an action. Decide the sequence and delivery, and reinforce the takeaway through repetition. Check logic across pages and within each page, reverse-storyboard the finished communication, and ask someone else to read it. **Check:** Do the headings carry the story alone, do words and evidence agree on each page, and can a new audience identify the intended next step?

## Closing aim (PDF pp. 271–272)

**Book:** Use the new perspective to communicate insight instead of merely displaying values. Deliberately designed visuals help people understand a story, make better decisions and take action. The closing text ends on PDF p. 271; the next PDF page is blank.
