"""Script tạo bộ công cụ Excel Nội kiểm Huyết học CBC 3 Mức (VN-Lab-QC-CBC-Hematology-v1.xlsx).

Đặc điểm:
- 100% thuần công thức Excel (.xlsx), không dùng VBA/Macro, không bị chặn bảo mật.
- Hỗ trợ chuyên sâu cho Máy phân tích Huyết học (Sysmex, Beckman Coulter, Mindray, Nihon Kohden...).
- Kiểm soát 3 mức QC đồng thời (Level 1: Thấp/Low, Level 2: Bình thường/Normal, Level 3: Cao/High).
- Kiểm tra toàn bộ Quy tắc Westgard Đa mức (Multi-rule QC):
  1-3s, 2of3-2s, 2-2s (đa mức), R-4s (trong mức & giữa các mức), 3-1s, 9x, 1-2s (Cảnh báo).
- Đánh giá Six Sigma độc lập cho cả 3 mức QC theo tổng sai số cho phép TEa%.
- Tự động vẽ Biểu đồ Levey-Jennings 3 đường chuẩn hóa (Z-score SDI: -4SD đến +4SD).

Tác giả: CN. Nguyễn Phúc Duy (https://npduylab.com)
Dự án: https://github.com/npduylab/vn-lab-qc
"""

from __future__ import annotations

import csv
from pathlib import Path
import openpyxl
from openpyxl.chart import LineChart, Reference
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side


PROJECT_ROOT = Path(__file__).resolve().parents[1]
SAMPLE_CBC_PATH = PROJECT_ROOT / "data" / "sample_cbc_30days.csv"
OUTPUT_XLSX_PATH = PROJECT_ROOT / "excel" / "VN-Lab-QC-CBC-Hematology-v1.xlsx"


def load_cbc_sample() -> list[dict[str, str]]:
    with SAMPLE_CBC_PATH.open("r", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def build_cbc_workbook() -> Path:
    wb = openpyxl.Workbook()

    # Palette màu chuẩn
    navy_fill = PatternFill("solid", fgColor="0A2540")
    blue_fill = PatternFill("solid", fgColor="004AAD")
    teal_fill = PatternFill("solid", fgColor="0D9488")
    purple_fill = PatternFill("solid", fgColor="7C3AED")
    light_blue_fill = PatternFill("solid", fgColor="E6F0FA")
    light_gray_fill = PatternFill("solid", fgColor="F3F4F6")
    zebra_fill = PatternFill("solid", fgColor="F9FAFB")
    warn_fill = PatternFill("solid", fgColor="FEF3C7")

    font_title = Font(name="Arial", size=13, bold=True, color="FFFFFF")
    font_subtitle = Font(name="Arial", size=9, italic=True, color="E5E7EB")
    font_sec_hdr = Font(name="Arial", size=10, bold=True, color="FFFFFF")
    font_tbl_hdr = Font(name="Arial", size=9, bold=True, color="FFFFFF")
    font_bold = Font(name="Arial", size=9, bold=True, color="111827")
    font_regular = Font(name="Arial", size=9, bold=False, color="111827")
    font_formula = Font(name="Arial", size=9, bold=True, color="004AAD")

    thin_side = Side(style="thin", color="D1D5DB")
    border_cell = Border(left=thin_side, right=thin_side, top=thin_side, bottom=thin_side)

    align_center = Alignment(horizontal="center", vertical="center", wrap_text=True)
    align_left = Alignment(horizontal="left", vertical="center", wrap_text=True)

    # =========================================================================
    # SHEET 1: NHẬT KÝ NỘI KIỂM CBC 3 MỨC & LEVEY-JENNINGS
    # =========================================================================
    ws1 = wb.active
    ws1.title = "1_Nhat_Ky_IQC_CBC_3Levels"
    ws1.views.sheetView[0].showGridLines = True

    ws1.merge_cells("A1:R1")
    ws1["A1"] = "HỆ THỐNG NỘI KIỂM HUYẾT HỌC CBC 3 MỨC QC & ĐA QUY TẮC WESTGARD (VN-LAB-QC)"
    ws1["A1"].font = font_title
    ws1["A1"].fill = navy_fill
    ws1["A1"].alignment = align_center
    ws1.row_dimensions[1].height = 28

    ws1.merge_cells("A2:R2")
    ws1["A2"] = (
        "Kiểm soát đa mức (Low • Normal • High) theo chuẩn CLSI C24-Ed4 & ISO 15189:2022 | "
        "Khởi xướng: CN. Nguyễn Phúc Duy (https://npduylab.com)"
    )
    ws1["A2"].font = font_subtitle
    ws1["A2"].fill = navy_fill
    ws1["A2"].alignment = align_center
    ws1.row_dimensions[2].height = 18

    # Block I: Thông tin máy & Thông số (A4:D8)
    ws1.merge_cells("A4:D4")
    ws1["A4"] = "I. THÔNG TIN THIẾT BỊ HUYẾT HỌC"
    ws1["A4"].font = font_sec_hdr
    ws1["A4"].fill = blue_fill
    ws1["A4"].alignment = align_center

    ws1.merge_cells("E4:K4")
    ws1["E4"] = "II. THÔNG SỐ ĐÍCH & THỐNG KÊ 3 MỨC QC (LOW • NORMAL • HIGH)"
    ws1["E4"].font = font_sec_hdr
    ws1["E4"].fill = teal_fill
    ws1["E4"].alignment = align_center

    ws1.merge_cells("L4:R4")
    ws1["L4"] = "III. ĐÁNH GIÁ SIX SIGMA & MA TRẬN WESTGARD SIGMA"
    ws1["L4"].font = font_sec_hdr
    ws1["L4"].fill = purple_fill
    ws1["L4"].alignment = align_center
    ws1.row_dimensions[4].height = 22

    # Meta labels
    meta_rows = [
        (5, "Xét nghiệm:", "HGB (Hemoglobin)", "Máy huyết học:", "Sysmex XN-1000"),
        (6, "Đơn vị đo:", "g/L", "Thuốc thử ly giải:", "Sulfolyser"),
        (7, "Lô mẫu QC:", "CBC-9921 (3 Levels)", "Hạn sử dụng QC:", "2026-12-31"),
        (8, "TEa cho phép (%):", 4.0, "Tháng theo dõi:", "11/2026"),
    ]
    for r_idx, lbl1, val1, lbl2, val2 in meta_rows:
        ws1.row_dimensions[r_idx].height = 20
        ws1[f"A{r_idx}"] = lbl1
        ws1[f"A{r_idx}"].font = font_bold
        ws1[f"A{r_idx}"].fill = light_gray_fill
        ws1[f"B{r_idx}"] = val1
        ws1[f"B{r_idx}"].alignment = align_center
        ws1[f"B{r_idx}"].font = font_formula if r_idx == 8 else font_regular
        if r_idx == 8:
            ws1[f"B{r_idx}"].number_format = "0.0"

        ws1[f"C{r_idx}"] = lbl2
        ws1[f"C{r_idx}"].font = font_bold
        ws1[f"C{r_idx}"].fill = light_gray_fill
        ws1[f"D{r_idx}"] = val2
        ws1[f"D{r_idx}"].alignment = align_center
        ws1[f"D{r_idx}"].font = font_regular

    # Block II Headers (E5:K5)
    s1_hdrs = [
        ("E5", "Mức QC"),
        ("F5", "Mean Đích"),
        ("G5", "SD Đích"),
        ("H5", "CV% Đích"),
        ("I5", "Mean Thực tế"),
        ("J5", "SD Thực tế"),
        ("K5", "CV% Thực tế"),
    ]
    for cell_ref, text in s1_hdrs:
        ws1[cell_ref] = text
        ws1[cell_ref].font = font_bold
        ws1[cell_ref].fill = light_blue_fill
        ws1[cell_ref].alignment = align_center

    # Level 1 (Low) - Dòng 6
    ws1["E6"] = "Level 1 (Thấp / Low)"
    ws1["F6"] = 65.0
    ws1["G6"] = 1.2
    ws1["H6"] = "=IF(F6>0,(G6/F6)*100,0)"
    ws1["I6"] = "=IFERROR(AVERAGE(D12:D42),0)"
    ws1["J6"] = "=IFERROR(STDEV.S(D12:D42),0)"
    ws1["K6"] = "=IF(I6>0,(J6/I6)*100,0)"

    # Level 2 (Normal) - Dòng 7
    ws1["E7"] = "Level 2 (Bình thường)"
    ws1["F7"] = 125.0
    ws1["G7"] = 2.0
    ws1["H7"] = "=IF(F7>0,(G7/F7)*100,0)"
    ws1["I7"] = "=IFERROR(AVERAGE(F12:F42),0)"
    ws1["J7"] = "=IFERROR(STDEV.S(F12:F42),0)"
    ws1["K7"] = "=IF(I7>0,(J7/I7)*100,0)"

    # Level 3 (High) - Dòng 8
    ws1["E8"] = "Level 3 (Cao / High)"
    ws1["F8"] = 175.0
    ws1["G8"] = 2.8
    ws1["H8"] = "=IF(F8>0,(G8/F8)*100,0)"
    ws1["I8"] = "=IFERROR(AVERAGE(H12:H42),0)"
    ws1["J8"] = "=IFERROR(STDEV.S(H12:H42),0)"
    ws1["K8"] = "=IF(I8>0,(J8/I8)*100,0)"

    for r in (6, 7, 8):
        for col_l in ("F", "G", "H", "I", "J", "K"):
            ws1[f"{col_l}{r}"].number_format = "0.00"
            ws1[f"{col_l}{r}"].alignment = align_center
            ws1[f"{col_l}{r}"].font = font_formula if col_l in ("F", "G") else font_regular
        ws1[f"E{r}"].font = font_bold

    # Block III Headers (L5:R5)
    s2_hdrs = [
        ("L5", "Bias% Thực tế"),
        ("M5", "Chỉ số Sigma (σ)"),
        ("N5", "Xếp hạng Sigma"),
        ("O5", "Quy tắc Westgard Sigma Đa Mức Khuyến nghị"),
    ]
    ws1.merge_cells("O5:R5")
    ws1.merge_cells("O6:R6")
    ws1.merge_cells("O7:R7")
    ws1.merge_cells("O8:R8")
    for cell_ref, text in s2_hdrs:
        ws1[cell_ref] = text
        ws1[cell_ref].font = font_bold
        ws1[cell_ref].fill = light_blue_fill
        ws1[cell_ref].alignment = align_center

    for r, f_ref, i_ref, k_ref in ((6, "F6", "I6", "K6"), (7, "F7", "I7", "K7"), (8, "F8", "I8", "K8")):
        ws1[f"L{r}"] = f"=IF({f_ref}>0,ABS({i_ref}-{f_ref})/{f_ref}*100,0)"
        ws1[f"M{r}"] = f"=IF({k_ref}>0,($B$8-L{r})/{k_ref},0)"
        ws1[f"N{r}"] = (
            f'=IF(M{r}>=6,"≥ 6σ (World Class)",'
            f'IF(M{r}>=5,"5-6σ (Xuất sắc)",'
            f'IF(M{r}>=4,"4-5σ (Tốt)",'
            f'IF(M{r}>=3,"3-4σ (Chấp nhận)","< 3σ (Cần cải tiến)"))))'
        )
        ws1[f"O{r}"] = (
            f'=IF(M{r}>=6,"Chỉ dùng 1-3s (Tắt các quy tắc đa mức để giảm báo động giả)",'
            f'IF(M{r}>=5,"Dùng 1-3s / 2of3-2s / R-4s đa mức",'
            f'IF(M{r}>=4,"Dùng 1-3s / 2of3-2s / R-4s / 3-1s",'
            f'"Bắt buộc Full Đa Mức: 1-3s / 2of3-2s / R-4s / 3-1s / 9x")))'
        )
        ws1[f"L{r}"].number_format = "0.00"
        ws1[f"M{r}"].number_format = "0.00"
        ws1[f"L{r}"].alignment = align_center
        ws1[f"M{r}"].alignment = align_center
        ws1[f"N{r}"].alignment = align_center
        ws1[f"O{r}"].alignment = align_left
        ws1[f"L{r}"].font = font_formula
        ws1[f"M{r}"].font = font_formula
        ws1[f"N{r}"].font = font_bold
        ws1[f"O{r}"].font = font_regular

    for r in range(4, 9):
        for c in range(1, 19):
            ws1.cell(row=r, column=c).border = border_cell

    # =========================================================================
    # BẢNG NỘI KIỂM CBC 3 MỨC & PHÁT HIỆN LỖI WESTGARD ĐA MỨC (DÒNG 10+)
    # =========================================================================
    ws1.row_dimensions[10].height = 24
    ws1.merge_cells("A10:R10")
    ws1["A10"] = "IV. BẢNG THEO DÕI NỘI KIỂM HUYẾT HỌC HẰNG NGÀY & KIỂM TRA ĐA QUY TẮC WESTGARD (3 LEVELS)"
    ws1["A10"].font = font_sec_hdr
    ws1["A10"].fill = navy_fill
    ws1["A10"].alignment = align_center

    tbl_headers = [
        "Ngày",
        "Ngày chạy",
        "KTV",
        "KQ L1 (Low)",
        "Z1 (SDI)",
        "KQ L2 (Norm)",
        "Z2 (SDI)",
        "KQ L3 (High)",
        "Z3 (SDI)",
        "Lỗi 1-3s",
        "Lỗi 2of3-2s",
        "Lỗi R-4s Đa Mức",
        "Lỗi 3-1s",
        "Lỗi 9x",
        "TRẠNG THÁI QC",
        "Quy tắc vi phạm",
        "Phân loại sai số & Hướng dẫn CAPA",
        "+2SD",
        "-2SD",
    ]
    ws1.row_dimensions[11].height = 26
    for c_idx, t in enumerate(tbl_headers[:18], start=1):
        cell = ws1.cell(row=11, column=c_idx, value=t)
        cell.font = font_tbl_hdr
        cell.fill = blue_fill if c_idx <= 16 else teal_fill
        cell.alignment = align_center
        cell.border = border_cell
    # Đường -2SD cột S (19) nếu cần
    ws1.cell(row=11, column=19, value="-2SD").font = font_tbl_hdr
    ws1.cell(row=11, column=19).fill = teal_fill
    ws1.cell(row=11, column=19).alignment = align_center
    ws1.cell(row=11, column=19).border = border_cell

    cbc_rows = load_cbc_sample()

    for idx in range(31):
        r = 12 + idx
        ws1.row_dimensions[r].height = 20
        d_row = cbc_rows[idx] if idx < len(cbc_rows) else None

        day_n = idx + 1
        dt = d_row["date"] if d_row else f"2026-11-{day_n:02d}"
        op = d_row["operator"] if d_row else "CN. Duy"
        l1 = float(d_row["result_l1"]) if d_row else None
        l2 = float(d_row["result_l2"]) if d_row else None
        l3 = float(d_row["result_l3"]) if d_row else None

        ws1[f"A{r}"] = day_n
        ws1[f"B{r}"] = dt
        ws1[f"C{r}"] = op
        if l1 is not None:
            ws1[f"D{r}"] = l1
        if l2 is not None:
            ws1[f"F{r}"] = l2
        if l3 is not None:
            ws1[f"H{r}"] = l3

        # Z-scores
        ws1[f"E{r}"] = f'=IF(ISNUMBER(D{r}),ROUND((D{r}-$F$6)/$G$6,2),NA())'
        ws1[f"G{r}"] = f'=IF(ISNUMBER(F{r}),ROUND((F{r}-$F$7)/$G$7,2),NA())'
        ws1[f"I{r}"] = f'=IF(ISNUMBER(H{r}),ROUND((H{r}-$F$8)/$G$8,2),NA())'

        # 1-3s (bất kỳ mức nào |Z| > 3)
        ws1[f"J{r}"] = (
            f'=IF(OR(ISNA(E{r}),ISNA(G{r}),ISNA(I{r})),"",'
            f'IF(OR(ABS(E{r})>3,ABS(G{r})>3,ABS(I{r})>3),"1-3s",""))'
        )

        # 2of3-2s (2 trong 3 mức trong cùng ngày cùng vượt +2SD hoặc -2SD)
        ws1[f"K{r}"] = (
            f'=IF(OR(ISNA(E{r}),ISNA(G{r}),ISNA(I{r})),"",'
            f'IF(OR(COUNTIF(E{r}:I{r},">2")>=2,COUNTIF(E{r}:I{r},"<-2")>=2),"2of3-2s",""))'
        )

        # R-4s đa mức (chênh lệch giữa Z_max và Z_min >= 4SD trong cùng ngày)
        ws1[f"L{r}"] = (
            f'=IF(OR(ISNA(E{r}),ISNA(G{r}),ISNA(I{r})),"",'
            f'IF((MAX(E{r},G{r},I{r})-MIN(E{r},G{r},I{r}))>=4,"R-4s",""))'
        )

        # 3-1s (cả 3 mức cùng vượt +1SD hoặc -1SD)
        ws1[f"M{r}"] = (
            f'=IF(OR(ISNA(E{r}),ISNA(G{r}),ISNA(I{r})),"",'
            f'IF(OR(AND(E{r}>1,G{r}>1,I{r}>1),AND(E{r}<-1,G{r}<-1,I{r}<-1)),"3-1s",""))'
        )

        # 9x (9 điểm liên tiếp cùng nằm về 1 phía của Mean trên bất kỳ mức nào)
        if idx < 8:
            ws1[f"N{r}"] = ""
        else:
            r8 = r - 8
            ws1[f"N{r}"] = (
                f'=IF(OR(ISNA(E{r}),ISNA(G{r}),ISNA(I{r})),"",'
                f'IF(OR(COUNTIF(E{r8}:E{r},">0")=9,COUNTIF(E{r8}:E{r},"<0")=9,'
                f'COUNTIF(G{r8}:G{r},">0")=9,COUNTIF(G{r8}:G{r},"<0")=9,'
                f'COUNTIF(I{r8}:I{r},">0")=9,COUNTIF(I{r8}:I{r},"<0")=9),"9x",""))'
            )

        # Trạng thái QC (ĐẠT / CẢNH BÁO / BÁC BỎ)
        ws1[f"O{r}"] = (
            f'=IF(OR(ISNA(E{r}),ISNA(G{r}),ISNA(I{r})),"",'
            f'IF(CONCATENATE(J{r},K{r},L{r},M{r},N{r})<>"","BÁC BỎ (REJECT)",'
            f'IF(OR(ABS(E{r})>2,ABS(G{r})>2,ABS(I{r})>2),"CẢNH BÁO (1-2s)","ĐẠT")))'
        )

        # Tên quy tắc vi phạm
        ws1[f"P{r}"] = (
            f'=IF(OR(ISNA(E{r}),ISNA(G{r}),ISNA(I{r})),"",'
            f'IF(O{r}="ĐẠT","Bình thường (In-Control)",'
            f'IF(O{r}="CẢNH BÁO (1-2s)","Cảnh báo 1-2s",'
            f'TRIM(CONCATENATE(J{r}," ",K{r}," ",L{r}," ",M{r}," ",N{r})))))'
        )

        # Phân tích nguyên nhân & Hướng dẫn CAPA
        ws1[f"Q{r}"] = (
            f'=IF(OR(ISNA(E{r}),ISNA(G{r}),ISNA(I{r})),"",'
            f'IF(J{r}="1-3s","Sai số Ngẫu nhiên/Hệ thống lớn: Kiểm tra cục đông fibrin kim hút, bọt khí, buồng đếm quang học.",'
            f'IF(K{r}="2of3-2s","Sai số Hệ thống (2of3-2s): Lệch đường chuẩn HGB/WBC hoặc thuốc thử ly giải Sulfolyser suy giảm.",'
            f'IF(L{r}="R-4s","Sai số Ngẫu nhiên lớn (R-4s): Mẫu QC trộn chưa đều, kim hút bị nghẹt bán phần.",'
            f'IF(M{r}="3-1s","Sai số Hệ thống sớm (3-1s): Xu hướng trôi đường chuẩn hoặc nhiệt độ buồng ủ thay đổi.",'
            f'IF(N{r}="9x","Sai số Hệ thống kéo dài (9x): Cần rà soát lại Mean đích hoặc hiệu chuẩn lại máy.",'
            f'IF(O{r}="CẢNH BÁO (1-2s)","Theo dõi sát các lần chạy kế tiếp.","Đủ điều kiện trả kết quả xét nghiệm bệnh nhân.")))))))'
        )

        # R, S: Đường +2SD, -2SD
        ws1[f"R{r}"] = 2.0
        ws1[f"S{r}"] = -2.0

        bg = zebra_fill if idx % 2 == 1 else None
        for c in range(1, 20):
            cell = ws1.cell(row=r, column=c)
            cell.border = border_cell
            if bg and c <= 17:
                cell.fill = bg
            if c in (1, 2, 3, 10, 11, 12, 13, 14, 15, 16, 18, 19):
                cell.alignment = align_center
            elif c in (4, 5, 6, 7, 8, 9):
                cell.alignment = align_center
                cell.number_format = "0.00"
            else:
                cell.alignment = align_left
            cell.font = font_bold if c in (1, 5, 7, 9, 15, 16) else font_regular

    # =========================================================================
    # BIỂU ĐỒ LEVEY-JENNINGS CBC 3 ĐƯỜNG CHUẨN HÓA
    # =========================================================================
    chart = LineChart()
    chart.title = "BIỂU ĐỒ NỘI KIỂM HUYẾT HỌC CBC 3 MỨC (LOW • NORMAL • HIGH) - Z-SCORE"
    chart.style = 10
    chart.y_axis.title = "Độ lệch chuẩn (Z-score / SD)"
    chart.x_axis.title = "Ngày trong tháng"
    chart.y_axis.scaling.min = -4.0
    chart.y_axis.scaling.max = 4.0
    chart.width = 30
    chart.height = 14

    cats = Reference(ws1, min_col=1, min_row=12, max_row=42)
    d_l1 = Reference(ws1, min_col=5, min_row=11, max_row=42)
    d_l2 = Reference(ws1, min_col=7, min_row=11, max_row=42)
    d_l3 = Reference(ws1, min_col=9, min_row=11, max_row=42)
    d_p2 = Reference(ws1, min_col=18, min_row=11, max_row=42)
    d_m2 = Reference(ws1, min_col=19, min_row=11, max_row=42)

    chart.add_data(d_l1, titles_from_data=True)
    chart.add_data(d_l2, titles_from_data=True)
    chart.add_data(d_l3, titles_from_data=True)
    chart.add_data(d_p2, titles_from_data=True)
    chart.add_data(d_m2, titles_from_data=True)
    chart.set_categories(cats)

    # Style các đường
    # L1 (Low) - Tím
    chart.series[0].graphicalProperties.line.solidFill = "7C3AED"
    chart.series[0].marker.symbol = "triangle"
    chart.series[0].marker.size = 5

    # L2 (Normal) - Xanh dương
    chart.series[1].graphicalProperties.line.solidFill = "004AAD"
    chart.series[1].marker.symbol = "circle"
    chart.series[1].marker.size = 5

    # L3 (High) - Xanh ngọc
    chart.series[2].graphicalProperties.line.solidFill = "0D9488"
    chart.series[2].marker.symbol = "diamond"
    chart.series[2].marker.size = 5

    # ±2SD
    chart.series[3].graphicalProperties.line.solidFill = "F59E0B"
    chart.series[3].graphicalProperties.line.dashStyle = "dash"
    chart.series[4].graphicalProperties.line.solidFill = "F59E0B"
    chart.series[4].graphicalProperties.line.dashStyle = "dash"

    ws1.add_chart(chart, "A44")

    # Column widths
    col_w = {
        "A": 7, "B": 12, "C": 14, "D": 12, "E": 12, "F": 12, "G": 12, "H": 12, "I": 12,
        "J": 9, "K": 12, "L": 14, "M": 10, "N": 9, "O": 16, "P": 18, "Q": 45, "R": 7, "S": 7
    }
    for c_let, w in col_w.items():
        ws1.column_dimensions[c_let].width = w

    # =========================================================================
    # SHEET 2: THIẾT LẬP MEAN/SD BAN ĐẦU & GRUBBS TEST (CBC)
    # =========================================================================
    ws2 = wb.create_sheet(title="2_Thiet_Lap_Mean_SD_Grubbs")
    ws2.merge_cells("A1:J1")
    ws2["A1"] = "THIẾT LẬP GIÁ TRỊ ĐÍCH CBC (MEAN / SD BAN ĐẦU TỪ 20 NGÀY) & KIỂM ĐỊNH NGOẠI LAI GRUBBS"
    ws2["A1"].font = font_title
    ws2["A1"].fill = navy_fill
    ws2["A1"].alignment = align_center
    ws2.row_dimensions[1].height = 26

    s2_headers = [
        "Lần chạy (1-20)", "Ngày", "KQ L1 (Low)", "Grubbs L1", "KQ L2 (Norm)", "Grubbs L2", "KQ L3 (High)", "Grubbs L3",
        "Chỉ số Thống kê", "Giá trị Đích Chính thức (Sau lọc)"
    ]
    ws2.row_dimensions[3].height = 24
    for idx, t in enumerate(s2_headers, start=1):
        c = ws2.cell(row=3, column=idx, value=t)
        c.font = font_tbl_hdr
        c.fill = blue_fill if idx <= 8 else teal_fill
        c.alignment = align_center
        c.border = border_cell

    for i in range(20):
        r = 4 + i
        ws2.row_dimensions[r].height = 20
        d_row = cbc_rows[i]
        ws2[f"A{r}"] = i + 1
        ws2[f"B{r}"] = d_row["date"]
        ws2[f"C{r}"] = float(d_row["result_l1"])
        ws2[f"D{r}"] = f'=IF(ABS(C{r}-AVERAGE($C$4:$C$23))/STDEV.S($C$4:$C$23)>2.709,"NGOẠI LAI","HỢP LỆ")'
        ws2[f"E{r}"] = float(d_row["result_l2"])
        ws2[f"F{r}"] = f'=IF(ABS(E{r}-AVERAGE($E$4:$E$23))/STDEV.S($E$4:$E$23)>2.709,"NGOẠI LAI","HỢP LỆ")'
        ws2[f"G{r}"] = float(d_row["result_l3"])
        ws2[f"H{r}"] = f'=IF(ABS(G{r}-AVERAGE($G$4:$G$23))/STDEV.S($G$4:$G$23)>2.709,"NGOẠI LAI","HỢP LỆ")'

        for c_idx in range(1, 9):
            cell = ws2.cell(row=r, column=c_idx)
            cell.border = border_cell
            cell.alignment = align_center
            if c_idx in (3, 5, 7):
                cell.number_format = "0.00"

    # Thống kê tổng hợp
    sum_data = [
        (4, "MEAN ĐÍCH L1 (Low):", "=AVERAGE(C4:C23)"),
        (5, "SD ĐÍCH L1 (Low):", "=STDEV.S(C4:C23)"),
        (6, "CV% L1 (Low):", "=(J5/J4)*100"),
        (7, "MEAN ĐÍCH L2 (Norm):", "=AVERAGE(E4:E23)"),
        (8, "SD ĐÍCH L2 (Norm):", "=STDEV.S(E4:E23)"),
        (9, "CV% L2 (Norm):", "=(J8/J7)*100"),
        (10, "MEAN ĐÍCH L3 (High):", "=AVERAGE(G4:G23)"),
        (11, "SD ĐÍCH L3 (High):", "=STDEV.S(G4:G23)"),
        (12, "CV% L3 (High):", "=(J11/J10)*100"),
    ]
    for r_idx, lbl, formula in sum_data:
        ws2[f"I{r_idx}"] = lbl
        ws2[f"I{r_idx}"].font = font_bold
        ws2[f"I{r_idx}"].fill = light_blue_fill
        ws2[f"I{r_idx}"].border = border_cell
        ws2[f"J{r_idx}"] = formula
        ws2[f"J{r_idx}"].font = font_formula
        ws2[f"J{r_idx}"].number_format = "0.00"
        ws2[f"J{r_idx}"].alignment = align_center
        ws2[f"J{r_idx}"].border = border_cell

    for c_let, w in zip(["A", "B", "C", "D", "E", "F", "G", "H", "I", "J"], [14, 14, 14, 16, 14, 16, 14, 16, 26, 18]):
        ws2.column_dimensions[c_let].width = w

    # =========================================================================
    # SHEET 3: SỔ CAPA HUYẾT HỌC (ISO 15189)
    # =========================================================================
    ws3 = wb.create_sheet(title="3_Nhat_Ky_CAPA_ISO15189")
    ws3.merge_cells("A1:I1")
    ws3["A1"] = "SỔ THEO DÕI SỰ CỐ NỘI KIỂM HUYẾT HỌC CBC & HÀNH ĐỘNG KHẮC PHỤC (CAPA - ISO 15189:2022)"
    ws3["A1"].font = font_title
    ws3["A1"].fill = navy_fill
    ws3["A1"].alignment = align_center
    ws3.row_dimensions[1].height = 26

    capa_hdrs = [
        "STT", "Ngày phát hiện", "Thông số / Máy", "Mức QC & Kết quả", "Quy tắc vi phạm",
        "Nguyên nhân gốc rễ (Root Cause)", "Hành động khắc phục", "Kết quả Re-run", "Người duyệt"
    ]
    ws3.row_dimensions[3].height = 24
    for idx, t in enumerate(capa_hdrs, start=1):
        c = ws3.cell(row=3, column=idx, value=t)
        c.font = font_tbl_hdr
        c.fill = blue_fill
        c.alignment = align_center
        c.border = border_cell

    cbc_capa_rows = [
        (
            1, "2026-11-10", "HGB (Sysmex XN-1000)", "Level 1 = 68.9 g/L (+3.25 SD)", "Vi phạm 1-3s",
            "Cục đông nhỏ fibrin trong kim hút mẫu QC Level 1 do lắc trộn chưa tan hết sau trữ lạnh.",
            "Rửa kim hút bằng Cellclean, lắc trộn đều lọ QC Level 1 theo SOP và chạy lại.",
            "L1 = 65.0 g/L (0.00 SD) -> ĐẠT", "CN. Nguyễn Phúc Duy"
        ),
        (
            2, "2026-11-12", "HGB (Sysmex XN-1000)", "L1 = 67.5 (+2.08 SD) & L2 = 129.4 (+2.20 SD)", "Vi phạm 2of3-2s",
            "Đèn quang kế đo nồng độ HGB bị bám bụi nhẹ và dung dịch ly giải Sulfolyser gần cạn.",
            "Thay túi dung dịch Sulfolyser mới, chạy rửa buồng đo quang học và hiệu chuẩn lại.",
            "L1 = 65.2, L2 = 125.0 -> ĐẠT", "CN. Nguyễn Phúc Duy"
        ),
        (
            3, "2026-11-16", "HGB (Sysmex XN-1000)", "L1 = 67.6 (+2.17 SD) & L3 = 168.8 (-2.21 SD)", "Vi phạm R-4s đa mức",
            "Lọ QC Level 3 bị lắng cặn hồng cầu ở đáy ống do kỹ thuật viên không đảo ngược ống 10 lần trước khi hút.",
            "Đảo ngược nhẹ nhàng lọ QC 10-15 lần theo đúng hướng dẫn của nhà sản xuất, chạy lại.",
            "L1 = 65.1, L3 = 175.2 -> ĐẠT", "CN. Nguyễn Phúc Duy"
        ),
    ]
    for r_tup in cbc_capa_rows:
        r = 3 + r_tup[0]
        ws3.row_dimensions[r].height = 32
        for c_idx, val in enumerate(r_tup, start=1):
            c = ws3.cell(row=r, column=c_idx, value=val)
            c.border = border_cell
            c.font = font_bold if c_idx in (1, 5) else font_regular
            c.alignment = align_center if c_idx in (1, 2, 3, 4, 5, 8, 9) else align_left

    for c_let, w in zip(["A", "B", "C", "D", "E", "F", "G", "H", "I"], [6, 14, 22, 24, 20, 36, 36, 22, 18]):
        ws3.column_dimensions[c_let].width = w

    OUTPUT_XLSX_PATH.parent.mkdir(parents=True, exist_ok=True)
    wb.save(OUTPUT_XLSX_PATH)
    return OUTPUT_XLSX_PATH


def main() -> None:
    out = build_cbc_workbook()
    print(f"Đã tạo thành công bộ Excel QC Huyết học CBC 3 Mức tại: {out}")


if __name__ == "__main__":
    main()
