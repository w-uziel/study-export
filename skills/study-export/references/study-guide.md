# Building the study guide

The guide is a printable record of **this learner's** session, not a generic chapter summary. Everything in it comes from the objective list, the class materials and the recorded evidence. A guide that could have been written without the session is a bad guide.

If there is no session yet (the learner asked for a guide straight away), build it from the materials, mark every objective "Untested", skip "The night before" and "Watch out", and offer to start diagnosing afterwards.

## What goes in it, in order

1. **Header**: course, test name and date (if known), the date the guide was made, and one status line: "Mastered 14 of 16 objectives; 2 still need a check."
2. **The night before**: the 3 to 5 objectives that took the most teaching cycles, hints or misses. One line each on what to remember, phrased the way it finally clicked for this learner.
3. **Objectives**, grouped by unit in the same order as the scope list. For each one:
   - **Title** and status in words: Mastered, Developing, Needs work or Untested. Use words, not emoji, because emoji often print as empty boxes.
   - **Key idea**: 1 to 3 sentences using the class's definitions, notation and depth.
   - **Visual**: the one that worked in the session, simplified for print. Include it only when it shows structure (a process, a comparison, a graph).
   - **Watch out**: the learner's actual mistake, if they made one. Don't invent generic pitfalls.
   - **Source**: where it is in the materials ("Lecture 4, slide 12"), when known.
4. **Still to check**: every objective that isn't mastered, with the evidence still needed. Leave it out when everything is mastered.
5. **Self-test**: one question per objective, or per hard objective when there are more than about 15. Match the test's formats, and use questions that weren't asked in the session.
6. **Answer key** on its own page, so the learner can cover it. Work each answer out again before including it.

Aim for 2 to 4 pages before the answer key. To shorten it, cut wording rather than shrinking the type. For a "cheat sheet", keep only the header, "The night before" and one-line key ideas, on one page.

## Making the PDF

The template is `assets/study-guide-template.html` and the exporter is `scripts/export_pdf.py`, both relative to this skill's folder.

1. Copy the template to the working directory and fill it in. Each `REPEAT` block shows the markup for one item: copy it as often as needed, and delete any block you don't use. Keep the CSS as it is.
2. Visuals must render **without a network**: inline SVG, HTML tables, or `<pre class="diagram">` for ASCII diagrams. Mermaid, CDN scripts and remote images usually come out blank. Give each SVG a `viewBox`, keep it under about 600 x 300, and use text of at least 11px. Write math with Unicode and `<sup>`/`<sub>`, not LaTeX.
3. Export and check:

   ```bash
   python3 <skill-folder>/scripts/export_pdf.py study-guide.html "Study Guide - Biology Unit 3.pdf" --preview
   ```

   The script reports the page count and warns about near-empty pages, remote resources and unfilled placeholders. `--preview` saves a PNG of each page next to the PDF.
4. **Look at every preview** before sending. Check that nothing is cut across a page break, no text overflows, the visuals rendered, and the answer key starts a new page.
5. Fix problems in the HTML, export again, then send the PDF.

## When PDF export isn't available

- **Files work but no PDF renderer does**: send the filled HTML and tell the learner to open it in a browser and print to PDF.
- **No files at all**: write the same content as one document or artifact in the conversation, with visuals as tables or ASCII diagrams.
