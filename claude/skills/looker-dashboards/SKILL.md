---
name: looker-dashboards
description: Design, build, review or change a LookML dashboard so every tile supports a decision and renders cleanly. Use when planning a new dashboard from a stakeholder request, adding, moving, cutting or restyling tiles in a .dashboard.lookml file, setting number formats, filters or sort orders, adding headline numbers, combining two queries in one tile, opening a dashboard pull request that depends on a new measure, or sharing a finished dashboard.
---

# Looker dashboards

## 1. Start from the decisions

- **Read everything said about the request before designing a tile:** the ticket, the request thread, the project's own channels and documents, and any decision already taken. The stated ask is often narrower than the decision behind it.
- **Name each decision, who makes it, and what they need to see.** Write this as a short table before touching the file.
- **Check for an existing dashboard on the same subject**, and link it rather than repeat its metrics.
- **Query the data before choosing tiles.** A split that shows no difference does not earn a tile; a split that shows a large one does.

## 2. Give every tile a purpose

- **Group the dashboard into sections, one per decision.** Open each section with a one-sentence text tile that names the decision.
- **Cut any tile that supports no decision**, including one that repeats a figure another tile already shows.
- **Cut any comparison that misleads**, such as two monthly flows that refer to different underlying items.
- **Check every column, not only every tile.** Drop a column another column already answers.
- **Keep a short known-gaps text tile at the end.** Name each gap, its size, the ticket, and the team that owns the fix.
- **Add one row-level table for investigating single cases**, as its own section.

## 3. Keep to one filter

- **Use one date filter where possible.** Let it change only the tables at the top. Show every other tile across all months.
- **Explain the filter in one plain sentence in the opening text tile.** Never describe several filters and which tiles follow each.
- **Pin tiles that ignore the filter with a fixed filter** wide enough to cover all data, so an explore's required filter is still met.

## 4. Render headline numbers at one size

- **Never rely on a font-size setting for a single-value tile.** There is none. Looker scales the value to fill its tile, so a shorter number renders larger.
- **Give every headline tile in a row the same width and height.**
- **Give every headline value in a row the same format.** Prefer a compact one, such as millions with one decimal (`value_format: '0.0,,"M"'`), so the values sit close in length.
- **Use one table tile instead when the sizes must match exactly**: a single row, one column per number, with `rows_font_size` and `header_font_size` set.
- **Set the same font sizes on every headline table**, and keep them at 12. Larger rows cut off labels and wrap headers.

## 5. Fit every title, header and label

- **Keep a single-value title short enough to fit the tile's width.** A longer title is cut off with an ellipsis.
- **Move the qualifier into the tile note** ("in the selected period", "excluding suspicious users") when the title does not fit.
- **Keep column headers to about 20 characters** in a table with many columns. Move the detail into the tile note.
- **Name categories so they sort themselves**, such as `£0–150`, `£150–200` and `£500+`, rather than with a number prefix.
- **Mark exception rows in an existing text column**, such as "FR (billing bug)", rather than adding a flag column. Conditional formatting colours only number cells, so it cannot colour a row by a text value.
- **Use the same word for the same count everywhere.** Never call a paid-out claim "claimed" in one tile and "compensated" in another.

## 6. Format numbers with built-in formats

- **Use built-in format names**: `decimal_0`, `decimal_2`, `percent_1`, `percent_2`. Put the currency in the header, such as "Claim (£)".
- **Never put a currency symbol other than `$` unquoted in a format string.** Looker reads format strings as ECMA-376 codes, and a bare `£` or `€` breaks the tile with "Invalid Format String".
- **Mark a custom table-calculation format with `value_format_name: __custom`**, if a custom string is unavoidable. Without it the format is ignored and raw values show.
- **Avoid `series_value_format` in tables.** It needs a nested `name` and `format_string` block, and still failed to apply. Let measures keep the formats from the model.
- **Show identifiers as text through a table calculation**, `to_string(${view.id})`, with the numeric id kept in the query and listed in `hidden_fields`. Set `column_order` so the text column sits where the id was. A custom dimension cannot use `to_string`, because it runs as SQL, and the tile fails with "Invalid function for sql context".
- **Turn off the bar Looker draws in the first number column** with `series_cell_visualizations` and `is_active: false` on every table.

## 7. Order rows newest first

- **Sort any table that gains a row each month newest first**, so the latest month needs no scrolling.
- **Keep charts oldest to newest**, so the time axis reads left to right.
- **Group a point-in-time count by month**, and never show it in a totals row. A count of open items over several months counts each item once across them all.
- **Mark periods that are still maturing**, such as "ended" or "still open", so a rising rate is not read as final.

## 8. Combine two filter contexts with a merged query

- **Merge 2 queries on a shared dimension** when one tile needs figures from different filters, such as items open at the selected month end beside the history of items that have ended.
- **Give `listen` one entry per query**, with `{}` for a query that follows no filter.
- **Expect no totals row on a merged result.** Put a total that matters into the model as a measure.

## 9. Grid and whitespace

- **Shift every tile below an inserted tile down by the new tile's height.**
- **List each tile's row, col, width and height after any move**, and check that no two tiles overlap and no row exceeds 24 columns.
- **Match the file's existing whitespace.** One blank line between tiles, never two, and none inside a tile.

## 10. Land the measure before the dashboard

- **Add a filtered count to the model as a named measure** rather than filtering a generic count in each tile, so the dashboard and the explore share one definition.
- **Open the dashboard pull request as a draft** while any measure it uses is not yet in the view.
- **Expect LookML validation to fail with "Unknown field"** until the view change merges. A second warning about unpivoted dimensions on the same tiles comes from the unknown field, and clears with it.
- **Update the dashboard branch from main after the view change merges.** That re-runs validation. A pull request that is behind main does not re-run on its own.

## 11. Check it rendered

- **Never treat a passing validation as a working dashboard.** Validation does not check number formats, custom fields or merged queries.
- **Ask for a screenshot of each new or changed tile**, and fix what it shows before calling the work done.
- **Work out each tile's expected figures with SQL**, and list them in the pull request as the checks to make.
- **Give the dashboard link as `/dashboards/<model>::<dashboard_name>`.** In development mode it loads only when the workspace is on the pull request's branch.

## 12. Share it with the observations

- **Write the observations into the message that shares the dashboard.** Lead with the headline number, then each finding with its size, then numbered questions.
- **Explain any data issue there to the person it affects**, with the ticket and who is deciding on it.
- **Create the message as a Slack draft** and share its link. Never send it.

## Worked cases

1. **Decisions:** a request asked for three monitoring figures. The surrounding threads showed the real decision: how to report the item now it was permanent. That added an expected-cost tile, the figure the decision needed most.
2. **Purpose:** a first version had 18 tiles. Four repeated figures shown elsewhere or compared flows that referred to different items. Cutting them left four sections, each named for its decision.
3. **One filter:** three date filters needed a paragraph to explain which tiles followed which. One filter for the top tables, with everything else showing all months, needed one sentence.
4. **Headline size:** three headline tiles, 4 columns wide each, showed a 9-digit, a 7-digit and a 9-digit count. The 7-digit value rendered visibly larger. The fix gave all three tiles `value_format: '0.0,,"M"'`. Separately, two headline tables at row size 16 cut off their category labels; size 12 fit.
5. **Headers:** a 10-column table had headers such as "Expected cost if claimed at that rate (£)". "Expected cost (£)", with the detail in the note, fit.
6. **Formats:** a chart failed with "Invalid Format String" because of `£#,##0.00`. Quoting the symbol, and later switching to `decimal_2` with the currency in the header, fixed it. Transaction ids showed as `22,558,720,4…`. A `to_string` custom dimension then broke the tile; the same expression as a table calculation worked.
7. **Order:** a monthly totals table sorted oldest first, so the latest month dropped below the fold as it grew.
8. **Merged query:** expected cost needed open items at the selected month end and claim rates from items that had ended. Two queries merged on price band gave both in one tile.
9. **Grid:** an automated format change left a blank line inside five tiles. YAML still parsed, but the next scripted edit failed on it.
10. **Measure first:** three filtered counts went into the model as named measures. The dashboard pull request stayed a draft until the generated view change merged.
11. **Render:** validation passed on a version where every currency column showed raw, unrounded values. Only a screenshot showed it.
12. **Share:** a few fee lines carried another country's VAT because of a billing bug. The sharing message named the ticket and who was deciding on it, so the tax reviewer would not be surprised when reconciling.
