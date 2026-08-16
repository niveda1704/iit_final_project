# AI-Assisted Prompting Log (`ai_log.md`)

**Author**: Niveda  
**Framework**: RCTCF (Role, Context, Task, Constraints, Format) + Empirical Verification  

This log details how I used AI assistants to assist with complex SQL logic and data story drafting during the Swiggy Cuisine Performance Diagnostic, along with the manual verification steps I performed on every output.

---

## Prompt #1 — SQL Query Engineering & SQLite Engine Adaptations (Part A)

### Prompt Specification (RCTCF)

- **Role**: Senior SQL Database Engineer specializing in relational analytics and SQLite optimizations.
- **Context**: I am building the Swiggy Cuisine Performance Diagnostic. I have an SQLite database (`swiggy_capstone.db`) with `orders` (containing `amount_inr`, `status`, `order_date`) and `restaurants` (containing `restaurant_id`, `name`, `cuisine`). I need to construct a target variance query that joins total revenue per cuisine from Delivered orders against a `cuisine_targets` lookup table.
- **Task**: Write an SQLite-compatible query joining total revenue per cuisine to `cuisine_targets`, computing `variance` (`target_revenue_inr - total_revenue`), `percentage_variance`, and assigning performance tags (`Above Target`, `Below Target - Watch`, or `Below Target - Critical`).
- **Constraints**:
  1. SQLite does not support `MONTH()` or `YEAR()`. Integer division on integers truncates results to 0. You must force floating-point division by multiplying by `100.0` or using `CAST(... AS REAL)`.
  2. Shortfalls within 15% (percentage variance between `-15.0%` and `0.0%`) must be tagged `'Below Target - Watch'`.
  3. Shortfalls beyond 15% (percentage variance `< -15.0%`) must be tagged `'Below Target - Critical'`.
  4. Use `COALESCE` to handle potential nulls if a cuisine has zero delivered orders.
- **Format**: Executable SQL query block with clear field alias comments.

### My Empirical Verification Step

> [!IMPORTANT]
> **Verification Performed**: Before accepting the AI's suggested query, I ran it directly against `swiggy_capstone.db` using Python's `sqlite3` driver and manually cross-checked 3 output rows against raw orders:
> 1. **North Indian**: Raw sum = ₹216,297 vs Target ₹180,000 → Variance = -36,297, Percentage Variance = `+20.165%` → Correctly tagged `Above Target`.
> 2. **Chinese**: Raw sum = ₹127,840 vs Target ₹140,000 → Variance = 12,160, Percentage Variance = `-8.6857%` → Shortfall is 8.69% (within 15%), correctly tagged `Below Target - Watch`.
> 3. **Desserts**: Raw sum = ₹19,694 vs Target ₹25,000 → Variance = 5,306, Percentage Variance = `-21.224%` → Shortfall is 21.22% (beyond 15%), correctly tagged `Below Target - Critical`.
>
> Every single calculated value matched my manual math to the exact rupee and percentage decimal.

---

## Prompt #2 — Tableau Calculation & Data Story Drafting (Part C)

### Prompt Specification (RCTCF)

- **Role**: Lead Business Intelligence Analyst and Category Strategy Consultant.
- **Context**: I am writing the final executive data story for Swiggy's monthly business review. The underlying dataset (`monthly_cuisine_revenue.csv`) covers January to June 2026 across 6 cuisines (North Indian, Chinese, South Indian, Fast Food, Desserts, Italian). Total delivered revenue is ₹497,106 across 358 delivered orders.
- **Task**: Draft an executive data story for Swiggy's category management team interpreting monthly revenue performance against targets, highlighting top performers and underperformers, and recommending two concrete strategic actions.
- **Constraints**:
  1. Ground all numbers strictly in the verified dataset (North Indian ₹216,297 [+20.17%], South Indian ₹63,417 [+26.83%], Italian ₹14,735 [+47.35%], Chinese ₹127,840 [-8.69%], Fast Food ₹55,123 [-8.13%], Desserts ₹19,694 [-21.22%]).
  2. Do not include ungrounded speculation or external market claims.
  3. Recommendations must focus on catalog expansion for high-demand watch-list cuisines and operational reviews for failing targets.
- **Format**: Structured Markdown report with Executive Summary, Performance Matrix Table, Detailed Breakdown, and Numbered Recommendations.

### My Empirical Verification Step

> [!IMPORTANT]
> **Verification Performed**: I cross-checked every single metric cited in the AI's narrative draft against my Tableau Public KPI cards and Excel summary formulas:
> 1. Verified total platform revenue sum across all cuisines = ₹497,106 (₹216,297 + ₹127,840 + ₹63,417 + ₹55,123 + ₹19,694 + ₹14,735).
> 2. Verified that exactly 3 cuisines cleared targets (North Indian, South Indian, Italian) and 3 missed (Chinese, Fast Food, Desserts).
> 3. Confirmed that Desserts suffered the largest shortfall (-21.22%, target ₹25,000 vs actual ₹19,694).
>
> All numbers in the final narrative were 100% verified against the database and spreadsheet outputs before I included them.
