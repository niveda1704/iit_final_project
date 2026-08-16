import csv
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

def build_workbook():
    wb = openpyxl.Workbook()
    # Remove default sheet
    wb.remove(wb.active)

    # Styles
    header_font = Font(name='Calibri', size=11, bold=True, color='FFFFFF')
    header_fill = PatternFill(start_color='1F4E78', end_color='1F4E78', fill_type='solid')
    title_font = Font(name='Calibri', size=14, bold=True, color='1F4E78')
    bold_font = Font(name='Calibri', size=11, bold=True)
    regular_font = Font(name='Calibri', size=11)
    
    thin_border = Border(
        left=Side(style='thin', color='D9D9D9'),
        right=Side(style='thin', color='D9D9D9'),
        top=Side(style='thin', color='D9D9D9'),
        bottom=Side(style='thin', color='D9D9D9')
    )

    # 1. Sheet: Monthly Data
    ws_monthly = wb.create_sheet(title='Monthly Data')
    with open('monthly_cuisine_revenue.csv', 'r', encoding='utf-8') as f:
        reader = csv.reader(f)
        for r_idx, row in enumerate(reader, 1):
            if r_idx == 1:
                ws_monthly.append(row)
                for c_idx in range(1, len(row) + 1):
                    cell = ws_monthly.cell(row=1, column=c_idx)
                    cell.font = header_font
                    cell.fill = header_fill
                    cell.alignment = Alignment(horizontal='center', vertical='center')
            else:
                cuisine, month, order_count, total_revenue, avg_revenue = row
                ws_monthly.append([
                    cuisine,
                    month,
                    int(order_count),
                    int(total_revenue),
                    float(avg_revenue)
                ])
                # format numbers
                r = ws_monthly.max_row
                ws_monthly.cell(row=r, column=1).alignment = Alignment(horizontal='left')
                ws_monthly.cell(row=r, column=2).alignment = Alignment(horizontal='center')
                ws_monthly.cell(row=r, column=3).number_format = '#,##0'
                ws_monthly.cell(row=r, column=4).number_format = '₹#,##0'
                ws_monthly.cell(row=r, column=5).number_format = '₹#,##0.00'

    # 2. Sheet: Cuisine Targets
    ws_targets = wb.create_sheet(title='Cuisine Targets')
    targets_data = [
        ["cuisine", "target_revenue_inr"],
        ["North Indian", 180000],
        ["Chinese", 140000],
        ["South Indian", 50000],
        ["Fast Food", 60000],
        ["Desserts", 25000],
        ["Italian", 10000]
    ]
    for r_idx, row in enumerate(targets_data, 1):
        ws_targets.append(row)
        if r_idx == 1:
            for c_idx in range(1, len(row) + 1):
                cell = ws_targets.cell(row=1, column=c_idx)
                cell.font = header_font
                cell.fill = header_fill
                cell.alignment = Alignment(horizontal='center', vertical='center')
        else:
            ws_targets.cell(row=r_idx, column=1).font = regular_font
            ws_targets.cell(row=r_idx, column=2).font = regular_font
            ws_targets.cell(row=r_idx, column=2).number_format = '₹#,##0'

    # 3. Sheet: Pivot Table
    ws_pivot = wb.create_sheet(title='Pivot Table')
    ws_pivot.cell(row=1, column=1, value="Pivot Table: Monthly Data Summary").font = title_font
    
    headers_pivot = ["Cuisine", "Sum of order_count", "Sum of total_revenue"]
    for c_idx, h in enumerate(headers_pivot, 1):
        cell = ws_pivot.cell(row=3, column=c_idx, value=h)
        cell.font = header_font
        cell.fill = header_fill
        cell.alignment = Alignment(horizontal='center', vertical='center')
    
    cuisines_list = ["Chinese", "Desserts", "Fast Food", "Italian", "North Indian", "South Indian"]
    for idx, cname in enumerate(cuisines_list, start=4):
        ws_pivot.cell(row=idx, column=1, value=cname).font = regular_font
        
        # SUMIF order_count
        cell_oc = ws_pivot.cell(row=idx, column=2)
        cell_oc.value = f"=SUMIF('Monthly Data'!$A$2:$A$35, A{idx}, 'Monthly Data'!$C$2:$C$35)"
        cell_oc.font = regular_font
        cell_oc.number_format = '#,##0'
        
        # SUMIF total_revenue
        cell_tr = ws_pivot.cell(row=idx, column=3)
        cell_tr.value = f"=SUMIF('Monthly Data'!$A$2:$A$35, A{idx}, 'Monthly Data'!$D$2:$D$35)"
        cell_tr.font = regular_font
        cell_tr.number_format = '₹#,##0'

    # Grand Total row
    gt_row = 4 + len(cuisines_list)
    ws_pivot.cell(row=gt_row, column=1, value="Grand Total").font = bold_font
    cell_gt_oc = ws_pivot.cell(row=gt_row, column=2, value=f"=SUM(B4:B{gt_row-1})")
    cell_gt_oc.font = bold_font
    cell_gt_oc.number_format = '#,##0'
    cell_gt_tr = ws_pivot.cell(row=gt_row, column=3, value=f"=SUM(C4:C{gt_row-1})")
    cell_gt_tr.font = bold_font
    cell_gt_tr.number_format = '₹#,##0'

    # 4. Sheet: Cuisine Summary
    ws_summary = wb.create_sheet(title='Cuisine Summary')
    ws_summary.cell(row=1, column=1, value="Cuisine Performance Summary & SQL Reconciliation").font = title_font

    headers_summary = [
        "Cuisine",
        "Total Revenue (Pivot)",
        "Target Revenue (VLOOKUP)",
        "Variance (INR)",
        "Percentage Variance (%)",
        "Performance Tag",
        "Part A SQL Total (INR)",
        "Matches Part A SQL total?"
    ]
    for c_idx, h in enumerate(headers_summary, 1):
        cell = ws_summary.cell(row=3, column=c_idx, value=h)
        cell.font = header_font
        cell.fill = header_fill
        cell.alignment = Alignment(horizontal='center', vertical='center')

    # Mapping cuisines to Pivot Table row indices
    pivot_row_map = {
        "Chinese": 4,
        "Desserts": 5,
        "Fast Food": 6,
        "Italian": 7,
        "North Indian": 8,
        "South Indian": 9
    }

    # SQL Totals from Part A Task 5(c)
    sql_totals = {
        "North Indian": 216297,
        "Chinese": 127840,
        "South Indian": 63417,
        "Fast Food": 55123,
        "Desserts": 19694,
        "Italian": 14735
    }

    summary_cuisines = ["North Indian", "Chinese", "South Indian", "Fast Food", "Desserts", "Italian"]
    
    for i, cname in enumerate(summary_cuisines, start=4):
        # A: Cuisine
        ws_summary.cell(row=i, column=1, value=cname).font = regular_font
        
        # B: Pivot Total Revenue reference
        p_row = pivot_row_map[cname]
        cell_b = ws_summary.cell(row=i, column=2, value=f"='Pivot Table'!C{p_row}")
        cell_b.font = regular_font
        cell_b.number_format = '₹#,##0'
        
        # C: Target Revenue VLOOKUP from Cuisine Targets sheet with $ anchored ranges and range_lookup=FALSE
        cell_c = ws_summary.cell(row=i, column=3, value=f"=VLOOKUP(A{i}, 'Cuisine Targets'!$A$2:$B$7, 2, FALSE)")
        cell_c.font = regular_font
        cell_c.number_format = '₹#,##0'
        
        # D: Variance = Target Revenue - Total Revenue
        cell_d = ws_summary.cell(row=i, column=4, value=f"=C{i}-B{i}")
        cell_d.font = regular_font
        cell_d.number_format = '₹#,##0'
        
        # E: Percentage Variance = ((Total Revenue - Target Revenue) / Target Revenue) * 100
        cell_e = ws_summary.cell(row=i, column=5, value=f"=((B{i}-C{i})/C{i})*100")
        cell_e.font = regular_font
        cell_e.number_format = '0.00"%"'
        
        # F: Nested IF Performance Tagging
        # Above Target (revenue >= target)
        # Below Target - Watch (shortfall within 15%, i.e. pct variance >= -15)
        # Below Target - Critical (shortfall beyond 15%, i.e. pct variance < -15)
        cell_f = ws_summary.cell(
            row=i, 
            column=6, 
            value=f'=IF(B{i}>=C{i}, "Above Target", IF(E{i}>=-15, "Below Target - Watch", "Below Target - Critical"))'
        )
        cell_f.font = regular_font
        cell_f.alignment = Alignment(horizontal='center')
        
        # G: Part A SQL Total
        cell_g = ws_summary.cell(row=i, column=7, value=sql_totals[cname])
        cell_g.font = regular_font
        cell_g.number_format = '₹#,##0'

        # H: Matches Part A SQL total?
        cell_h = ws_summary.cell(row=i, column=8, value=f'=IF(B{i}=G{i}, "Yes", "No")')
        cell_h.font = bold_font
        cell_h.alignment = Alignment(horizontal='center')

    # Auto-adjust column widths for all sheets
    for sheet in wb.worksheets:
        for col in sheet.columns:
            max_len = 0
            col_letter = get_column_letter(col[0].column)
            for cell in col:
                val = str(cell.value or '')
                if cell.number_format and ('₹' in cell.number_format or '%' in cell.number_format):
                    max_len = max(max_len, len(val) + 6)
                else:
                    max_len = max(max_len, len(val))
            sheet.column_dimensions[col_letter].width = max(max_len + 4, 12)

    output_filename = "Swiggy_Cuisine_Performance_Diagnostic.xlsx"
    wb.save(output_filename)
    print(f"Successfully generated {output_filename}")

if __name__ == '__main__':
    build_workbook()
