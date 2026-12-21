# Overflow guidelines

What to do when the compiled PDF has more pages than planned (a one-page CV
spilling a few lines onto page 2, say). The planned page count is fixed: the
CV comes back inside it, never grows a page. A full page matters as much as
fitting: one that ends with a band of empty space looks unfinished.

**Only after the first clean compile**, with the template's defaults, and
after fixing every bullet whose last line holds only one or two words: that
alone often removes a small overflow. Never tighten the layout ahead of time.

The method: work out how much space is needed, take it from the fit settings
in one computed jump, recompile once, then fine-tune step by step near the
boundary, where small changes decide whether a line fits.

## Reading the fit

The template reports its fit at the end of every run:

```bash
grep -A1 "Resume fit\|Class resume Warning" main.log
# Resume fit: 1 page(s), 1 planned
# Resume fit: 23.9bp free at the bottom of page 1 (about 2.1 lines)
# or, when it overflows:
# Class resume Warning: The CV runs to 2 pages, but 1 are planned: 2.9 lines
# spilled onto page 2.
```

A "line" is one body line, `\bodyLeading` (11.6bp at the default). The page is
**full** when it fits with at most about two lines free.

## What each setting can save

All fit settings are in `theme/settings.tex` (default, minimum, step), and are
overridden only in the preamble of `main.tex`. Never change font sizes. The
saving of a setting is its reduction times how often it occurs on the page:

| Order | Setting | Default, minimum, step | Occurs | Count it with |
|---|---|---|---|---|
| 1 | `\pageMarginX` | 18, 14, 1 bp | - | can't be computed (see below) |
| 2 | `\pageMarginBottom` | 12, 10, 1 bp | once | - |
| 3 | `\heroHeight` | 80.25, 72.25, 2 bp | once | - |
| 4 | `\sectionTopGap` | 4.75, 2.5, 0.75 bp | per section | `\Section` in the sections `main.tex` inputs |
| 5 | `\sectionBottomGap` | 6, 4, 1 bp | per section | same |
| 6 | `\entryBottomGap` | 2.3, 1, 0.5 bp | per entry with bullets | `\begin{Job}` and `\begin{Project}` |
| 7 | `\bulletTopGap` | 1.15, 0.5, 0.25 bp | per entry with bullets | same |
| 8 | `\heroBottomGap` | 3.65, 2, 0.5 bp | once | - |
| 9 | `\entryLeading` | 12.25, 11.5, 0.25 bp | per heading line | entry headings, degrees, skill lines on the rendered page |
| 10 | `\bodyLeading` | 11.6, 11, 0.2 bp | per body line | bullet and summary lines on the rendered page |

For example, lowering `\bodyLeading` from 11.6 to 11.2bp on a page with 40
body lines saves about 16bp, about 1.4 lines.

These are estimates: an entry's bottom gap and the next section's top gap
overlap rather than add up, and a line that moves can drag its neighbors. The
recompile is the truth; the estimate only chooses where to start.

`\pageMarginX` widens every line. That saves a line only where a bullet's last
line was nearly empty, so its effect can't be computed: try it, and measure.

## The procedure

1. **Measure the need.** Overflow: the spilled lines times `\bodyLeading`,
   plus about 3bp for safety. "2.9 lines spilled" means about 2.9 × 11.6 + 3,
   about 37bp.

2. **Side margins first.** Lower `\pageMarginX` to its minimum in one go,
   recompile, and measure again. If the CV fits, go to step 5.

3. **One computed jump.** Go down the table from setting 2, taking from each
   setting as much as it can give (down to its minimum) until the savings
   cover the need. From the last setting used, take only enough, rounded up to
   a whole step. Write all the new values in the preamble at once, recompile
   once, and read the fit.

4. **Fine-tune near the boundary.**
   - **Still overflows by two lines or less:** continue one step at a time from
     where the jump stopped (the next step of the last setting moved, then the
     next settings in the table), recompiling after each, until it fits.
   - **Still overflows by more:** the estimate was off; measure again and
     repeat step 3 from where it stopped.
   - **Fits:** go to step 5.
   - **Every setting at its minimum and it still overflows:** go to
     "Content".

5. **Give back what isn't needed.** If the CV fits with more than about two
   lines free, the jump overshot. Compute the excess (the free space minus
   about one line) and give it back in reverse table order, starting with the
   last setting moved, the same way: in one computed step, then recompile.
   Then fine-tune one step at a time, keeping each step that still fits, and
   undoing the first one that doesn't. Stop when the page is full or every
   setting is back at its default.

6. **Check the result.** Look at the rendered page: the hero text sits inside
   the banner, no line is clipped at the bottom, the log shows no new
   warnings, and the page ends full. Then continue with the rest of the
   process (the checks against the report and the final review).

## Content

Only when every setting is at its minimum and the CV still overflows. One
change at a time, recompiling after each, stopping as soon as it fits:

1. **Short last lines.** A bullet whose last line holds only a few characters
   but takes a whole line: reword it to end a line earlier without losing its
   point. Each one saves a line.
2. **The weakest bullet.** When no short last lines are left, remove the
   weakest bullet: the one that proves no priority, must-have, or
   differentiator, preferring older and tangential entries. Never the only
   bullet proving a must-have or a top priority, and never the last bullet of
   a job (the timeline keeps every job). Don't ask first: note the cut in
   `plan.md` and name it in the delivery message, so the user can ask for it
   back.

Then give back unused space as in step 5: first restore the last cut, or a
shorter version of it, if it now fits, then the settings.

The same procedure applies to a two-page CV (`\renewcommand{\plannedPages}{2}`)
that spills onto page 3.
