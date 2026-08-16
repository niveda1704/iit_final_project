# Swiggy Cuisine Performance Diagnostic — SQL, Spreadsheet & Tableau

**Author**: Niveda  
**Project Scope**: End-to-End Category Diagnostic & Revenue Reconciliation  

---

## Welcome to the Project

Hi! I built this diagnostic project to fix a real operational headache faced by category management teams at food delivery platforms like Swiggy: **inconsistent numbers across tools**. 

Before this project, three different team members would pull cuisine revenue using their own tools — SQL scripts, Excel sheets, and Tableau decks — leading to slightly different totals and confusing business reviews. 

To solve this, I designed **one unified, deterministic data pipeline**. Starting with a seeded SQLite database (`swiggy_capstone.db`), I exported a single master CSV (`monthly_cuisine_revenue.csv`), reconciled every single rupee in a multi-sheet Excel workbook (`Swiggy_Cuisine_Performance_Diagnostic.xlsx`), and visualized the final insights on Tableau Public. 

During the H1 2026 diagnostic window (Jan–Jun 2026), the platform generated **₹497,106** in delivered revenue across **358 completed orders**. Out of 6 listed cuisines:
- **3 Exceeded Targets**: North Indian, South Indian, and Italian.
- **2 Are on Watch List**: Chinese and Fast Food (within 15% of target).
- **1 Is in Critical Shortfall**: Desserts (behind by 21.22%).

---

## Live Tableau Public Dashboard

🔗 **Live Tableau Public Dashboard Link**: [Swiggy Cuisine Performance Diagnostic Dashboard on Tableau Public](https://public.tableau.com/authoring/nivedasreeiitproject/Sheet1#1)

*(Connected directly to `monthly_cuisine_revenue.csv`, featuring a monthly trend line, target-coded cuisine bar chart, 4 key KPI cards, and cross-worksheet filters).*

---

## Repository Structure

Here is how the project files are organized in this repository:

```
d:\project_iit\
│
├── generate_data.py                      # Python script to generate SQLite database with fixed seed (42)
├── swiggy_capstone.db                    # SQLite database (restaurants, customers, orders, cuisine_targets)
├── verify.sql                            # Verification queries (table row counts & order status distribution)
├── 01_foundations.sql                    # Core SQL queries (WHERE, DISTINCT, ORDER BY+LIMIT, LIKE %, IN, BETWEEN, IS NULL)
├── 02_aggregation_joins.sql              # INNER JOIN + HAVING > 40000 and LEFT JOIN zero-match preserving queries
├── 03_reporting.sql                      # 3-tier CASE WHEN classification, monthly breakdown, & target variance query
├── monthly_cuisine_revenue.csv           # Master CSV export of the monthly business report (34 data rows + header)
├── build_excel.py                        # Python script that builds the Excel reconciliation workbook
├── Swiggy_Cuisine_Performance_Diagnostic.xlsx # Multi-sheet Excel workbook (Monthly Data, Targets, Pivot, Cuisine Summary)
├── ai_log.md                             # AI Prompting Log (RCTCF framework & my empirical verification steps)
├── DATA_STORY.md                         # Executive Data Story & Category Team Recommendations
└── README.md                             # Project overview, setup guide, and documentation
```

---

## How to Rebuild the Database

If you want to regenerate `swiggy_capstone.db` from scratch, run `generate_data.py` using Python 3:

```bash
python generate_data.py
```

Because `generate_data.py` uses `random.seed(42)`, it outputs the exact same deterministic dataset every single time:
- `restaurants`: 15 rows
- `customers`: 50 rows
- `orders`: 420 total orders (358 Delivered, 35 Cancelled, 27 Pending)
- `cuisine_targets`: 6 rows

---

## SQL Scripts Index

All SQL scripts run on SQLite and are broken down cleanly by topic:

1. **[verify.sql](file:///d:/project_iit/verify.sql)**: Sanity check queries verifying row counts across all 4 tables and checking order status distribution.
2. **[01_foundations.sql](file:///d:/project_iit/01_foundations.sql)**: Labelled foundational queries:
   - `SELECT / WHERE`: Filter restaurants in Mumbai.
   - `DISTINCT`: Unique cuisine list.
   - `ORDER BY + LIMIT`: Top 5 highest order amounts.
   - `LIKE %`: Restaurants with 'Junction' in their name.
   - `IN`: Customers located in Mumbai or Bengaluru.
   - `BETWEEN / NOT BETWEEN`: Order amount filters.
   - `IS NULL`: Unrated orders (Cancelled or Pending).
3. **[02_aggregation_joins.sql](file:///d:/project_iit/02_aggregation_joins.sql)**:
   - INNER JOIN of orders to restaurants grouped by cuisine (`HAVING total_revenue > 40000` for Delivered orders).
   - LEFT JOIN of restaurants to orders grouped by restaurant to surface quiet/inactive restaurants while preserving 0-order rows.
4. **[03_reporting.sql](file:///d:/project_iit/03_reporting.sql)**:
   - 3-tier restaurant revenue classification using `CASE WHEN` ('High', 'Medium', 'Low').
   - Monthly business report by cuisine using `strftime('%Y-%m', order_date)` exported to `monthly_cuisine_revenue.csv`.
   - Target variance query joining cuisine revenue to target tables, using floating-point math (`* 100.0`) to compute exact percentage variance and tag performance (`Above Target`, `Below Target - Watch`, `Below Target - Critical`).

---

## Spreadsheet Reconciliation Workbook (`Swiggy_Cuisine_Performance_Diagnostic.xlsx`)

The workbook [Swiggy_Cuisine_Performance_Diagnostic.xlsx](file:///d:/project_iit/Swiggy_Cuisine_Performance_Diagnostic.xlsx) proves that spreadsheet numbers match SQL totals down to the last rupee across 4 clean sheets:
1. `Monthly Data`: Unmodified import of `monthly_cuisine_revenue.csv` (34 data rows + 1 header).
2. `Cuisine Targets`: Verbatim 6-row targets lookup table.
3. `Pivot Table`: Summarizes total revenue and order count by cuisine using `=SUMIF(...)` formulas.
4. `Cuisine Summary`: Dynamic summary sheet that:
   - Pulls revenue directly from the `Pivot Table` sheet cells.
   - Uses `=VLOOKUP(A4, 'Cuisine Targets'!$A$2:$B$7, 2, FALSE)` with `$` anchored absolute ranges to pull targets.
   - Calculates variance (`target - actual`) and percentage variance (`((actual - target) / target) * 100`).
   - Tags performance using nested `IF` statements.
   - Evaluates `Matches Part A SQL total?` as **`Yes`** across all 6 cuisines.

To rebuild the workbook via Python:
```bash
python build_excel.py
```

---

## Executive Data Story & Strategic Recommendations

I have documented the full data story and category management recommendations in **[DATA_STORY.md](file:///d:/project_iit/DATA_STORY.md)**.

### Summary Highlights:
- **Above Target**: North Indian (+20.17%), South Indian (+26.83%), Italian (+47.35%).
- **Below Target - Watch List**: Chinese (-8.69%), Fast Food (-8.13%).
- **Below Target - Critical Deficit**: Desserts (-21.22%).
- **Recommendation 1 (Chinese)**: Expand partner restaurant onboarding in underperforming cities like Delhi to capture demand and close the ₹12,160 shortfall.
- **Recommendation 2 (Desserts)**: Perform operational audits on quiet merchants like `Sweet Tooth Bakery` (only 5 orders) and launch dessert combo add-on prompts to capitalize on Desserts' high AOV (₹1,514.92).

---

## AI-Assisted Prompting Log

My prompt engineering process and verification notes following the **RCTCF framework** (Role, Context, Task, Constraints, Format) are documented in **[ai_log.md](file:///d:/project_iit/ai_log.md)**.
