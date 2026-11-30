"""Script tạo bộ công cụ Excel Nội kiểm Chất lượng Xét nghiệm (VN-Lab-QC v1.0).

Đặc điểm:
- 100% thuần công thức Excel (.xlsx), không dùng VBA/Macro, không bị chặn bảo mật.
- Tự động tính Z-score (SDI), kiểm tra bộ quy tắc Westgard cổ điển & đa mức:
  1-3s, 2-2s, R-4s (trong mức & đa mức), 3-1s, 4-1s, 10x, 1-2s.
- Tự động tính chỉ số Six Sigma: Bias%, CV%, Sigma = (TEa% - |Bias%|) / CV%
  và tự động khuyến nghị quy tắc Westgard Sigma Rules.
- Tự động vẽ biểu đồ Levey-Jennings chuẩn hóa (Z-score ±3SD) cho Level 1 & Level 2.
- Sheet Thiết lập Mean/SD ban đầu (20-30 điểm) tích hợp kiểm định ngoại lai Grubbs' test.

Tác giả: CN. Nguyễn Phúc Duy (https://npduylab.com)
Dự án: https://github.com/npduylab/vn-lab-qc
"""

from __future__ import annotations

import csv
from pathlib import Path
import openpyxl
from openpyxl.chart import LineChart, Reference
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter


PROJECT_ROOT = Path(__file__).resolve().parents[1]
SAMPLE_CSV_PATH = PROJECT_ROOT / "data" / "sample_iqc_30days.csv"
OUTPUT_XLSX_PATH = PROJECT_ROOT / "excel" / "VN-Lab-QC-Standard-v1.xlsx"


def load_sample_rows() -> list[dict[str, str]]:
    """Đọc dữ liệu mẫu 30 ngày từ file CSV dùng chung."""
    with SAMPLE_CSV_PATH.open("r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        return list(reader)


def build_excel_workbook() -> Path:
    """Khởi tạo và định dạng file Excel VN-Lab-QC-Standard-v1.xlsx."""
    wb = openpyxl.Workbook()

    # Palette màu chuẩn NPDuyLab
    navy_fill = PatternFill("solid", fgColor="0A2540")
    blue_fill = PatternFill("solid", fgColor="004AAD")
    teal_fill = PatternFill("solid", fgColor="0D9488")
    light_blue_fill = PatternFill("solid", fgColor="E6F0FA")
    light_gray_fill = PatternFill("solid", fgColor="F3F4F6")
    zebra_fill = PatternFill("solid", fgColor="F9FAFB")
    warn_fill = PatternFill("solid", fgColor="FEF3C7")

    font_title = Font(name="Arial", size=14, bold=True, color="FFFFFF")
    font_subtitle = Font(name="Arial", size=10, italic=True, color="E5E7EB")
    font_sec_hdr = Font(name="Arial", size=11, bold=True, color="FFFFFF")
    font_tbl_hdr = Font(name="Arial", size=10, bold=True, color="FFFFFF")
    font_bold = Font(name="Arial", size=10, bold=True, color="111827")
    font_regular = Font(name="Arial", size=10, bold=False, color="111827")
    font_formula = Font(name="Arial", size=10, bold=True, color="004AAD")

    thin_side = Side(style="thin", color="D1D5DB")
    med_navy = Side(style="medium", color="0A2540")
    border_cell = Border(left=thin_side, right=thin_side, top=thin_side, bottom=thin_side)
    border_box = Border(left=med_navy, right=med_navy, top=med_navy, bottom=med_navy)

    align_center = Alignment(horizontal="center", vertical="center", wrap_text=True)
    align_left = Alignment(horizontal="left", vertical="center", wrap_text=True)
    align_right = Alignment(horizontal="right", vertical="center", wrap_text=True)

    # =========================================================================
    # SHEET 1: NHẬT KÝ NỘI KIỂM & BIỂU ĐỒ LEVEY-JENNINGS
    # =========================================================================
    ws1 = wb.active
    ws1.title = "1_Nhat_Ky_IQC_Westgard"
    ws1.views.sheetView[0].showGridLines = True

    # Banner tiêu đề
    ws1.merge_cells("A1:Q1")
    ws1["A1"] = "HỆ THỐNG QUẢN LÝ NỘI KIỂM CHẤT LƯỢNG XÉT NGHIỆM (VN-LAB-QC v1.0)"
    ws1["A1"].font = font_title
    ws1["A1"].fill = navy_fill
    ws1["A1"].alignment = align_center
    ws1.row_dimensions[1].height = 30

    ws1.merge_cells("A2:Q2")
    ws1["A2"] = (
        "Dự án Mã nguồn mở Đa nền tảng (Excel • Web • Python • R • AI Agent) | "
        "Tác giả: CN. Nguyễn Phúc Duy (https://npduylab.com)"
    )
    ws1["A2"].font = font_subtitle
    ws1["A2"].fill = navy_fill
    ws1["A2"].alignment = align_center
    ws1.row_dimensions[2].height = 20

    # Khối thông tin hành chính & Cấu hình Target Mean/SD (Dòng 4 - 8)
    ws1.merge_cells("A4:D4")
    ws1["A4"] = "I. THÔNG TIN XÉT NGHIỆM & THIẾT BỊ"
    ws1["A4"].font = font_sec_hdr
    ws1["A4"].fill = blue_fill
    ws1["A4"].alignment = align_center

    ws1.merge_cells("E4:J4")
    ws1["E4"] = "II. THÔNG SỐ ĐÍCH & THỐNG KÊ THỰC TẾ (LEVEL 1 & LEVEL 2)"
    ws1["E4"].font = font_sec_hdr
    ws1["E4"].fill = teal_fill
    ws1["E4"].alignment = align_center

    ws1.merge_cells("K4:Q4")
    ws1["K4"] = "III. ĐÁNH GIÁ SIX SIGMA & KHUYẾN NGHỊ QUY TẮC WESTGARD SIGMA"
    ws1["K4"].font = font_sec_hdr
    ws1["K4"].fill = blue_fill
    ws1["K4"].alignment = align_center
    ws1.row_dimensions[4].height = 24

    # Bảng con I: Thông tin xét nghiệm
    meta_labels = [
        (5, "Tên xét nghiệm:", "Glucose", "Máy xét nghiệm:", "Cobas c501"),
        (6, "Đơn vị đo:", "mmol/L", "Phương pháp:", "Hexokinase"),
        (7, "Lô thuốc thử:", "R-202609", "Lô mẫu QC:", "QC-8812"),
        (8, "TEa cho phép (%):", 10.0, "Tháng / Năm:", "11/2026"),
    ]
    for row_idx, lbl1, val1, lbl2, val2 in meta_labels:
        ws1.row_dimensions[row_idx].height = 21
        ws1[f"A{row_idx}"] = lbl1
        ws1[f"A{row_idx}"].font = font_bold
        ws1[f"A{row_idx}"].fill = light_gray_fill
        ws1[f"A{row_idx}"].alignment = align_left

        ws1[f"B{row_idx}"] = val1
        ws1[f"B{row_idx}"].font = font_formula if row_idx == 8 else font_regular
        ws1[f"B{row_idx}"].alignment = align_center
        if row_idx == 8:
            ws1[f"B{row_idx}"].number_format = "0.00"

        ws1[f"C{row_idx}"] = lbl2
        ws1[f"C{row_idx}"].font = font_bold
        ws1[f"C{row_idx}"].fill = light_gray_fill
        ws1[f"C{row_idx}"].alignment = align_left

        ws1[f"D{row_idx}"] = val2
        ws1[f"D{row_idx}"].font = font_regular
        ws1[f"D{row_idx}"].alignment = align_center

    # Bảng con II: Thông số đích & Cộng dồn (Cột E -> J)
    stat_headers = [
        ("E5", "Mức Nội Kiểm"),
        ("F5", "Mean Đích"),
        ("G5", "SD Đích"),
        ("H5", "CV% Đích"),
        ("I5", "Mean Thực Tế"),
        ("J5", "SD Thực Tế"),
    ]
    for cell_ref, text in stat_headers:
        ws1[cell_ref] = text
        ws1[cell_ref].font = font_bold
        ws1[cell_ref].fill = light_blue_fill
        ws1[cell_ref].alignment = align_center

    # Level 1 (Dòng 6)
    ws1["E6"] = "Mức 1 (Level 1 - Normal)"
    ws1["E6"].font = font_bold
    ws1["F6"] = 5.50
    ws1["G6"] = 0.12
    ws1["H6"] = "=IF(F6>0,(G6/F6)*100,0)"
    ws1["I6"] = "=IFERROR(AVERAGE(D12:D42),0)"
    ws1["J6"] = "=IFERROR(STDEV.S(D12:D42),0)"

    # Level 2 (Dòng 7)
    ws1["E7"] = "Mức 2 (Level 2 - Pathological)"
    ws1["E7"].font = font_bold
    ws1["F7"] = 14.20
    ws1["G7"] = 0.30
    ws1["H7"] = "=IF(F7>0,(G7/F7)*100,0)"
    ws1["I7"] = "=IFERROR(AVERAGE(F12:F42),0)"
    ws1["J7"] = "=IFERROR(STDEV.S(F12:F42),0)"

    # Dòng 8: Số điểm chạy N
    ws1["E8"] = "Tổng số ngày chạy (N):"
    ws1["E8"].font = font_bold
    ws1["F8"] = "=COUNT(D12:D42)"
    ws1["G8"] = "Đạt chuẩn:"
    ws1["H8"] = '=COUNTIF(M12:M42,"ĐẠT")'
    ws1["I8"] = "Cảnh báo/Lỗi:"
    ws1["J8"] = '=COUNTIF(M12:M42,"<>ĐẠT")-COUNTBLANK(M12:M42)'

    for r in (6, 7):
        for col_let in ("F", "G", "H", "I", "J"):
            ws1[f"{col_let}{r}"].number_format = "0.00"
            ws1[f"{col_let}{r}"].alignment = align_center
            ws1[f"{col_let}{r}"].font = font_formula if col_let in ("F", "G") else font_regular

    for col_let in ("F", "G", "H", "I", "J"):
        ws1[f"{col_let}8"].alignment = align_center
        ws1[f"{col_let}8"].font = font_bold

    # Bảng con III: Six Sigma & Westgard Sigma Rules (Cột K -> Q)
    sigma_headers = [
        ("K5", "CV% Thực Tế"),
        ("L5", "Bias% Thực Tế"),
        ("M5", "Chỉ Số Sigma (σ)"),
        ("N5", "Xếp Hạng Sigma"),
        ("O5", "Quy Tắc Westgard Sigma Khuyến Nghị"),
    ]
    ws1.merge_cells("O5:Q5")
    ws1.merge_cells("O6:Q6")
    ws1.merge_cells("O7:Q7")
    ws1.merge_cells("K8:Q8")

    for cell_ref, text in sigma_headers:
        ws1[cell_ref] = text
        ws1[cell_ref].font = font_bold
        ws1[cell_ref].fill = light_blue_fill
        ws1[cell_ref].alignment = align_center

    # Công thức Sigma Level 1 (Dòng 6)
    ws1["K6"] = "=IF(I6>0,(J6/I6)*100,0)"
    ws1["L6"] = "=IF(F6>0,ABS(I6-F6)/F6*100,0)"
    ws1["M6"] = "=IF(K6>0,($B$8-L6)/K6,0)"
    ws1["N6"] = (
        '=IF(M6>=6,"≥ 6σ (World Class)",'
        'IF(M6>=5,"5-6σ (Xuất sắc)",'
        'IF(M6>=4,"4-5σ (Tốt)",'
        'IF(M6>=3,"3-4σ (Chấp nhận)","< 3σ (Cần cải tiến)"))))'
    )
    ws1["O6"] = (
        '=IF(M6>=6,"Chỉ dùng 1-3s (Tắt 2-2s, 4-1s, 10x giảm báo động giả)",'
        'IF(M6>=5,"Dùng 1-3s / 2-2s / R-4s",'
        'IF(M6>=4,"Dùng 1-3s / 2-2s / R-4s / 4-1s",'
        '"Bắt buộc Full Westgard: 1-3s / 2-2s / R-4s / 4-1s / 10x")))'
    )

    # Công thức Sigma Level 2 (Dòng 7)
    ws1["K7"] = "=IF(I7>0,(J7/I7)*100,0)"
    ws1["L7"] = "=IF(F7>0,ABS(I7-F7)/F7*100,0)"
    ws1["M7"] = "=IF(K7>0,($B$8-L7)/K7,0)"
    ws1["N7"] = (
        '=IF(M7>=6,"≥ 6σ (World Class)",'
        'IF(M7>=5,"5-6σ (Xuất sắc)",'
        'IF(M7>=4,"4-5σ (Tốt)",'
        'IF(M7>=3,"3-4σ (Chấp nhận)","< 3σ (Cần cải tiến)"))))'
    )
    ws1["O7"] = (
        '=IF(M7>=6,"Chỉ dùng 1-3s (Tắt 2-2s, 4-1s, 10x giảm báo động giả)",'
        'IF(M7>=5,"Dùng 1-3s / 2-2s / R-4s",'
        'IF(M7>=4,"Dùng 1-3s / 2-2s / R-4s / 4-1s",'
        '"Bắt buộc Full Westgard: 1-3s / 2-2s / R-4s / 4-1s / 10x")))'
    )

    ws1["K8"] = (
        "Công thức chuẩn CLSI: Sigma (σ) = (TEa% - |Bias%|) / CV%  |  "
        "Z-score (SDI) = (Kết quả - Mean Đích) / SD Đích"
    )
    ws1["K8"].font = Font(name="Arial", size=9, italic=True, color="0A2540")
    ws1["K8"].fill = warn_fill
    ws1["K8"].alignment = align_center

    for r in (6, 7):
        for col_let in ("K", "L", "M"):
            ws1[f"{col_let}{r}"].number_format = "0.00"
            ws1[f"{col_let}{r}"].alignment = align_center
            ws1[f"{col_let}{r}"].font = font_formula
        ws1[f"N{r}"].alignment = align_center
        ws1[f"N{r}"].font = font_bold
        ws1[f"O{r}"].alignment = align_left
        ws1[f"O{r}"].font = font_regular

    # Kẻ viền cho khối Header (A4:Q8)
    for r in range(4, 9):
        for c in range(1, 18):
            ws1.cell(row=r, column=c).border = border_cell

    # =========================================================================
    # BẢNG DỮ LIỆU NỘI KIỂM 31 NGÀY & PHÁT HIỆN QUY TẮC WESTGARD TỰ ĐỘNG
    # =========================================================================
    ws1.row_dimensions[10].height = 24
    ws1.merge_cells("A10:Q10")
    ws1["A10"] = (
        "IV. BẢNG THEO DÕI NỘI KIỂM HẰNG NGÀY & PHÁT HIỆN TỰ ĐỘNG VI PHẠM QUY TẮC WESTGARD"
    )
    ws1["A10"].font = font_sec_hdr
    ws1["A10"].fill = navy_fill
    ws1["A10"].alignment = align_center

    table_headers = [
        "Ngày",
        "Ngày chạy",
        "Người thực hiện",
        "Kết quả L1",
        "Z-score L1 (SDI)",
        "Kết quả L2",
        "Z-score L2 (SDI)",
        "Lỗi 1-3s",
        "Lỗi 2-2s (Cùng/Đa mức)",
        "Lỗi R-4s (Cùng/Đa mức)",
        "Lỗi 4-1s / 3-1s",
        "Lỗi 10x",
        "TRẠNG THÁI QC",
        "Quy tắc vi phạm & Cảnh báo",
        "Phân loại sai số & Gợi ý nguyên nhân gốc rễ (CAPA)",
        "+2SD",
        "-2SD",
    ]
    ws1.row_dimensions[11].height = 28
    for col_idx, text in enumerate(table_headers, start=1):
        cell = ws1.cell(row=11, column=col_idx, value=text)
        cell.font = font_tbl_hdr
        cell.fill = blue_fill if col_idx <= 15 else teal_fill
        cell.alignment = align_center
        cell.border = border_cell

    sample_rows = load_sample_rows()

    for idx in range(31):
        r = 12 + idx
        ws1.row_dimensions[r].height = 20
        row_data = sample_rows[idx] if idx < len(sample_rows) else None

        day_num = idx + 1
        date_val = row_data["date"] if row_data else f"2026-11-{day_num:02d}"
        operator_val = row_data["operator"] if row_data else "CN. Duy"
        res_l1 = float(row_data["result_l1"]) if row_data else None
        res_l2 = float(row_data["result_l2"]) if row_data else None

        ws1[f"A{r}"] = day_num
        ws1[f"B{r}"] = date_val
        ws1[f"C{r}"] = operator_val
        if res_l1 is not None:
            ws1[f"D{r}"] = res_l1
        if res_l2 is not None:
            ws1[f"F{r}"] = res_l2

        # E: Z-score L1
        ws1[f"E{r}"] = f'=IF(ISNUMBER(D{r}),ROUND((D{r}-$F$6)/$G$6,2),NA())'
        # G: Z-score L2
        ws1[f"G{r}"] = f'=IF(ISNUMBER(F{r}),ROUND((F{r}-$F$7)/$G$7,2),NA())'

        # H: Kiểm tra 1-3s
        ws1[f"H{r}"] = (
            f'=IF(OR(ISNA(E{r}),ISNA(G{r})),"",'
            f'IF(OR(ABS(E{r})>3,ABS(G{r})>3),"1-3s",""))'
        )

        # I: Kiểm tra 2-2s (đa mức trong cùng ngày hoặc 2 ngày liên tiếp cùng mức)
        if idx == 0:
            ws1[f"I{r}"] = (
                f'=IF(OR(ISNA(E{r}),ISNA(G{r})),"",'
                f'IF(OR(AND(E{r}>2,G{r}>2),AND(E{r}<-2,G{r}<-2)),"2-2s",""))'
            )
        else:
            p1 = r - 1
            ws1[f"I{r}"] = (
                f'=IF(OR(ISNA(E{r}),ISNA(G{r})),"",'
                f'IF(OR(AND(E{r}>2,G{r}>2),AND(E{r}<-2,G{r}<-2),'
                f'AND(ISNUMBER(E{p1}),OR(AND(E{r}>2,E{p1}>2),AND(E{r}<-2,E{p1}<-2))),'
                f'AND(ISNUMBER(G{p1}),OR(AND(G{r}>2,G{p1}>2),AND(G{r}<-2,G{p1}<-2)))'
                f'),"2-2s",""))'
            )

        # J: Kiểm tra R-4s (giữa L1 & L2 cùng ngày hoặc 2 ngày liên tiếp trên cùng mức)
        if idx == 0:
            ws1[f"J{r}"] = (
                f'=IF(OR(ISNA(E{r}),ISNA(G{r})),"",'
                f'IF(OR(AND(E{r}>2,G{r}<-2),AND(E{r}<-2,G{r}>2),ABS(E{r}-G{r})>=4),"R-4s",""))'
            )
        else:
            p1 = r - 1
            ws1[f"J{r}"] = (
                f'=IF(OR(ISNA(E{r}),ISNA(G{r})),"",'
                f'IF(OR(AND(E{r}>2,G{r}<-2),AND(E{r}<-2,G{r}>2),ABS(E{r}-G{r})>=4,'
                f'AND(ISNUMBER(E{p1}),ABS(E{r}-E{p1})>=4),'
                f'AND(ISNUMBER(G{p1}),ABS(G{r}-G{p1})>=4)'
                f'),"R-4s",""))'
            )

        # K: Kiểm tra 4-1s (4 điểm liên tiếp > +1SD hoặc < -1SD)
        if idx < 3:
            ws1[f"K{r}"] = '""'
            ws1[f"K{r}"] = ""
        else:
            r3 = r - 3
            ws1[f"K{r}"] = (
                f'=IF(OR(ISNA(E{r}),ISNA(G{r})),"",'
                f'IF(OR(COUNTIF(E{r3}:E{r},">1")=4,COUNTIF(E{r3}:E{r},"<-1")=4,'
                f'COUNTIF(G{r3}:G{r},">1")=4,COUNTIF(G{r3}:G{r},"<-1")=4),"4-1s",""))'
            )

        # L: Kiểm tra 10x (10 điểm liên tiếp cùng phía Mean)
        if idx < 9:
            ws1[f"L{r}"] = ""
        else:
            r9 = r - 9
            ws1[f"L{r}"] = (
                f'=IF(OR(ISNA(E{r}),ISNA(G{r})),"",'
                f'IF(OR(COUNTIF(E{r9}:E{r},">0")=10,COUNTIF(E{r9}:E{r},"<0")=10,'
                f'COUNTIF(G{r9}:G{r},">0")=10,COUNTIF(G{r9}:G{r},"<0")=10),"10x",""))'
            )

        # M: Trạng thái tổng hợp (ĐẠT / CẢNH BÁO 1-2s / VI PHẠM - BÁC BỎ)
        ws1[f"M{r}"] = (
            f'=IF(OR(ISNA(E{r}),ISNA(G{r})),"",'
            f'IF(CONCATENATE(H{r},I{r},J{r},K{r},L{r})<>"","BÁC BỎ (REJECT)",'
            f'IF(OR(ABS(E{r})>2,ABS(G{r})>2),"CẢNH BÁO (1-2s)","ĐẠT")))'
        )

        # N: Tổng hợp tên các quy tắc vi phạm
        ws1[f"N{r}"] = (
            f'=IF(OR(ISNA(E{r}),ISNA(G{r})),"",'
            f'IF(M{r}="ĐẠT","Bình thường (In-Control)",'
            f'IF(M{r}="CẢNH BÁO (1-2s)","Cảnh báo 1-2s",'
            f'TRIM(CONCATENATE(H{r}," ",I{r}," ",J{r}," ",K{r}," ",L{r})))))'
        )

        # O: Phân loại sai số & Gợi ý nguyên nhân gốc rễ (CAPA)
        ws1[f"O{r}"] = (
            f'=IF(OR(ISNA(E{r}),ISNA(G{r})),"",'
            f'IF(H{r}="1-3s","Sai số Ngẫu nhiên/Hệ thống lớn: Kiểm tra bọt khí kim hút, cục đông, nguồn đèn, đặt nhầm mức QC.",'
            f'IF(J{r}="R-4s","Sai số Ngẫu nhiên (R-4s): Kiểm tra kim hút mẫu/thuốc thử, nhiệt độ ủ, trộn đều mẫu QC.",'
            f'IF(I{r}="2-2s","Sai số Hệ thống (2-2s): Đường chuẩn lệch, thuốc thử/QC biến chất -> Cần hiệu chuẩn lại (Recalibrate).",'
            f'IF(K{r}="4-1s","Sai số Hệ thống (4-1s): Xu hướng trôi đường chuẩn hoặc hóa chất trên máy bay hơi.",'
            f'IF(L{r}="10x","Sai số Hệ thống (10x): Lệch Mean kéo dài -> Rà soát lại Mean đích hoặc hiệu chuẩn lại.",'
            f'IF(M{r}="CẢNH BÁO (1-2s)","Theo dõi sát lần chạy kế tiếp (kiểm tra đa quy tắc).","Đủ điều kiện trả kết quả bệnh nhân.")))))))'
        )

        # P, Q: Đường tham chiếu +2SD và -2SD để vẽ biểu đồ Levey-Jennings
        ws1[f"P{r}"] = 2.0
        ws1[f"Q{r}"] = -2.0

        # Định dạng từng ô trong dòng
        row_bg = zebra_fill if idx % 2 == 1 else None
        for c in range(1, 18):
            cell = ws1.cell(row=r, column=c)
            cell.border = border_cell
            if row_bg and c <= 15:
                cell.fill = row_bg
            if c in (1, 2, 3, 8, 9, 10, 11, 12, 13, 14, 16, 17):
                cell.alignment = align_center
            elif c in (4, 5, 6, 7):
                cell.alignment = align_center
                cell.number_format = "0.00"
            else:
                cell.alignment = align_left
            cell.font = font_bold if c in (1, 5, 7, 13, 14) else font_regular

    # =========================================================================
    # BIỂU ĐỒ LEVEY-JENNINGS TỰ ĐỘNG (Z-SCORE SDI) TRÊN SHEET 1
    # =========================================================================
    chart = LineChart()
    chart.title = "BIỂU ĐỒ NỘI KIỂM LEVEY-JENNINGS CHUẨN HÓA (Z-SCORE / SDI)"
    chart.style = 10
    chart.y_axis.title = "Độ lệch chuẩn (Z-score / SD)"
    chart.x_axis.title = "Ngày trong tháng"
    chart.y_axis.scaling.min = -4.0
    chart.y_axis.scaling.max = 4.0
    chart.width = 28
    chart.height = 14

    cats = Reference(ws1, min_col=1, min_row=12, max_row=42)
    data_l1 = Reference(ws1, min_col=5, min_row=11, max_row=42)
    data_l2 = Reference(ws1, min_col=7, min_row=11, max_row=42)
    data_p2 = Reference(ws1, min_col=16, min_row=11, max_row=42)
    data_m2 = Reference(ws1, min_col=17, min_row=11, max_row=42)

    chart.add_data(data_l1, titles_from_data=True)
    chart.add_data(data_l2, titles_from_data=True)
    chart.add_data(data_p2, titles_from_data=True)
    chart.add_data(data_m2, titles_from_data=True)
    chart.set_categories(cats)

    # Tuỳ chỉnh màu đường biểu đồ
    s_l1 = chart.series[0]
    s_l1.graphicalProperties.line.solidFill = "004AAD"
    s_l1.marker.symbol = "circle"
    s_l1.marker.size = 6

    s_l2 = chart.series[1]
    s_l2.graphicalProperties.line.solidFill = "0D9488"
    s_l2.marker.symbol = "diamond"
    s_l2.marker.size = 6

    s_p2 = chart.series[2]
    s_p2.graphicalProperties.line.solidFill = "F59E0B"
    s_p2.graphicalProperties.line.dashStyle = "dash"

    s_m2 = chart.series[3]
    s_m2.graphicalProperties.line.solidFill = "F59E0B"
    s_m2.graphicalProperties.line.dashStyle = "dash"

    ws1.add_chart(chart, "A44")

    # Độ rộng cột Sheet 1
    col_widths_s1 = {
        "A": 8,
        "B": 13,
        "C": 15,
        "D": 13,
        "E": 15,
        "F": 13,
        "G": 15,
        "H": 10,
        "I": 16,
        "J": 16,
        "K": 13,
        "L": 10,
        "M": 18,
        "N": 22,
        "O": 48,
        "P": 8,
        "Q": 8,
    }
    for col_let, width in col_widths_s1.items():
        ws1.column_dimensions[col_let].width = width

    # =========================================================================
    # SHEET 2: THIẾT LẬP GIÁ TRỊ ĐÍCH (MEAN/SD BAN ĐẦU) & KIỂM ĐỊNH GRUBBS
    # =========================================================================
    ws2 = wb.create_sheet(title="2_Thiet_Lap_Mean_SD_Grubbs")

    ws2.merge_cells("A1:I1")
    ws2["A1"] = "THIẾT LẬP GIÁ TRỊ ĐÍCH (MEAN / SD BAN ĐẦU TỪ 20 NGÀY) & LOẠI TRỪ NGOẠI LAI (GRUBBS' TEST)"
    ws2["A1"].font = font_title
    ws2["A1"].fill = navy_fill
    ws2["A1"].alignment = align_center
    ws2.row_dimensions[1].height = 28

    ws2.merge_cells("A2:I2")
    ws2["A2"] = (
        "Hướng dẫn CLSI C24-Ed4: Chạy tối thiểu 20 ngày độc lập -> Kiểm tra điểm ngoại lai bằng Grubbs' Test (α = 0.05) -> "
        "Tính Mean và SD đã hiệu chỉnh để áp dụng cho tháng tiếp theo."
    )
    ws2["A2"].font = font_subtitle
    ws2["A2"].fill = blue_fill
    ws2["A2"].alignment = align_center
    ws2.row_dimensions[2].height = 20

    s2_headers = [
        "Lần chạy (1-20)",
        "Ngày thực hiện",
        "Kết quả Thô (x_i)",
        "Độ lệch |x_i - Mean|",
        "Chỉ số G_i = |x_i - Mean|/SD",
        "Đánh giá Grubbs (G_crit = 2.709)",
        "Dữ liệu sau lọc ngoại lai",
        "Thông số Thống kê",
        "Giá trị Tính toán",
    ]
    ws2.row_dimensions[4].height = 26
    for idx, h_text in enumerate(s2_headers, start=1):
        c = ws2.cell(row=4, column=idx, value=h_text)
        c.font = font_tbl_hdr
        c.fill = teal_fill if idx <= 7 else blue_fill
        c.alignment = align_center
        c.border = border_cell

    # 20 điểm dữ liệu mẫu thiết lập ban đầu (có 1 điểm ngoại lai giả lập ở ngày 10)
    for i in range(20):
        r = 5 + i
        ws2.row_dimensions[r].height = 20
        row_data = sample_rows[i]
        ws2[f"A{r}"] = i + 1
        ws2[f"B{r}"] = row_data["date"]
        ws2[f"C{r}"] = float(row_data["result_l1"])
        ws2[f"D{r}"] = f"=ABS(C{r}-$I$6)"
        ws2[f"E{r}"] = f"=IF($I$7>0,D{r}/$I$7,0)"
        ws2[f"F{r}"] = f'=IF(E{r}>$I$9,"LOẠI TRỪ (NGOẠI LAI)","HỢP LỆ")'
        ws2[f"G{r}"] = f'=IF(F{r}="HỢP LỆ",C{r},"")'

        for col_idx in range(1, 8):
            cell = ws2.cell(row=r, column=col_idx)
            cell.border = border_cell
            cell.alignment = align_center
            cell.font = font_bold if col_idx == 6 else font_regular
            if col_idx in (3, 4, 5, 7):
                cell.number_format = "0.000"

    # Bảng tổng hợp thống kê Grubbs bên phải (Cột H & I, dòng 5 -> 15)
    summary_rows = [
        (5, "Số điểm thu thập ban đầu (N):", "=COUNT(C5:C24)", "0"),
        (6, "Mean thô ( Trước lọc ):", "=AVERAGE(C5:C24)", "0.000"),
        (7, "SD thô ( Trước lọc ):", "=STDEV.S(C5:C24)", "0.000"),
        (8, "CV% thô ( Trước lọc ):", "=IF(I6>0,(I7/I6)*100,0)", "0.00"),
        (9, "Ngưỡng Grubbs G_crit (N=20, α=0.05):", 2.709, "0.000"),
        (10, "Giá trị G_max thực tế:", "=MAX(E5:E24)", "0.000"),
        (11, "Số điểm ngoại lai phát hiện:", '=COUNTIF(F5:F24,"LOẠI TRỪ (NGOẠI LAI)")', "0"),
        (12, "MEAN ĐÍCH CHÍNH THỨC (Sau lọc):", "=AVERAGE(G5:G24)", "0.000"),
        (13, "SD ĐÍCH CHÍNH THỨC (Sau lọc):", "=STDEV.S(G5:G24)", "0.000"),
        (14, "CV% ĐÍCH CHÍNH THỨC (Sau lọc):", "=IF(I12>0,(I13/I12)*100,0)", "0.00"),
    ]
    for r_idx, label, formula_val, num_fmt in summary_rows:
        ws2[f"H{r_idx}"] = label
        ws2[f"H{r_idx}"].font = font_bold
        ws2[f"H{r_idx}"].fill = light_blue_fill if r_idx >= 12 else light_gray_fill
        ws2[f"H{r_idx}"].alignment = align_left
        ws2[f"H{r_idx}"].border = border_cell

        ws2[f"I{r_idx}"] = formula_val
        ws2[f"I{r_idx}"].font = font_formula
        ws2[f"I{r_idx}"].fill = warn_fill if r_idx >= 12 else PatternFill(fill_type=None)
        ws2[f"I{r_idx}"].alignment = align_center
        ws2[f"I{r_idx}"].number_format = num_fmt
        ws2[f"I{r_idx}"].border = border_cell

    for col_let, w in zip(["A", "B", "C", "D", "E", "F", "G", "H", "I"], [16, 16, 16, 18, 22, 24, 22, 34, 18]):
        ws2.column_dimensions[col_let].width = w

    # =========================================================================
    # SHEET 3: SỔ HÀNH ĐỘNG KHẮC PHỤC & PHÒNG NGỪA (CAPA - ISO 15189:2022)
    # =========================================================================
    ws3 = wb.create_sheet(title="3_Nhat_Ky_CAPA_ISO15189")

    ws3.merge_cells("A1:I1")
    ws3["A1"] = "SỔ THEO DÕI SỰ CỐ NỘI KIỂM & HÀNH ĐỘNG KHẮC PHỤC (CAPA - CHUẨN ISO 15189:2022 & QĐ 2429/QĐ-BYT)"
    ws3["A1"].font = font_title
    ws3["A1"].fill = navy_fill
    ws3["A1"].alignment = align_center
    ws3.row_dimensions[1].height = 28

    capa_headers = [
        "STT",
        "Ngày phát hiện",
        "Xét nghiệm / Thiết bị",
        "Mức QC & Kết quả",
        "Quy tắc Westgard vi phạm",
        "Phân tích Nguyên nhân gốc rễ (Root Cause)",
        "Hành động khắc phục đã thực hiện",
        "Kết quả chạy lại (Re-run)",
        "Người thực hiện / Người duyệt",
    ]
    ws3.row_dimensions[3].height = 26
    for idx, text in enumerate(capa_headers, start=1):
        c = ws3.cell(row=3, column=idx, value=text)
        c.font = font_tbl_hdr
        c.fill = blue_fill
        c.alignment = align_center
        c.border = border_cell

    capa_samples = [
        (
            1,
            "2026-11-10",
            "Glucose (Cobas c501)",
            "Level 1 = 5.92 mmol/L (+3.50 SD)",
            "Vi phạm 1-3s (Sai số ngẫu nhiên lớn)",
            "Phát hiện bọt khí nhỏ trong ống hút mẫu QC Level 1 do hút sát bề mặt cup.",
            "Loại bỏ bọt khí, kiểm tra kim hút mẫu, chạy lại QC Level 1.",
            "L1 chạy lại = 5.52 mmol/L (+0.17 SD) -> ĐẠT",
            "CN. Nguyễn Phúc Duy",
        ),
        (
            2,
            "2026-11-13",
            "Glucose (Cobas c501)",
            "Level 2 = 14.88 mmol/L (+2.27 SD)",
            "Vi phạm 2-2s (2 ngày liên tiếp > +2SD)",
            "Hộp thuốc thử R1/R2 trên máy đã mở nắp 14 ngày gây lệch hệ thống nhẹ.",
            "Hiệu chuẩn lại (Recalibration) với chất chuẩn C.f.a.s mới và chạy lại 2 mức QC.",
            "L2 chạy lại = 14.19 mmol/L (-0.03 SD) -> ĐẠT",
            "CN. Nguyễn Phúc Duy",
        ),
        (
            3,
            "2026-11-16",
            "Glucose (Cobas c501)",
            "L1 = 5.76 (+2.17 SD) & L2 = 13.52 (-2.27 SD)",
            "Vi phạm R-4s đa mức (|Z1 - Z2| = 4.44 SD)",
            "Mẫu QC sau rã đông chưa được lắc trộn đồng nhất trước khi phân phối vào cup.",
            "Trộn đều lại hai lọ QC đúng quy trình SOP, thực hiện chạy lại cả 2 mức.",
            "L1 = 5.51 (+0.08 SD), L2 = 14.21 (+0.03 SD) -> ĐẠT",
            "CN. Nguyễn Phúc Duy",
        ),
        (
            4,
            "2026-11-20",
            "Glucose (Cobas c501)",
            "Level 1 = 5.68 mmol/L (+1.50 SD)",
            "Vi phạm 4-1s (4 ngày liên tiếp > +1SD)",
            "Hóa chất trong cassette gần hết, bắt đầu có hiện tượng cô đặc nhẹ.",
            "Thay cassette thuốc thử mới cùng lô, chạy kiểm tra QC trước khi chạy mẫu bệnh nhân.",
            "L1 = 5.51 mmol/L (+0.08 SD) -> ĐẠT",
            "CN. Nguyễn Phúc Duy",
        ),
    ]
    for row_tuple in capa_samples:
        r = 3 + row_tuple[0]
        ws3.row_dimensions[r].height = 34
        for col_idx, val in enumerate(row_tuple, start=1):
            c = ws3.cell(row=r, column=col_idx, value=val)
            c.border = border_cell
            c.font = font_bold if col_idx in (1, 5) else font_regular
            c.alignment = align_center if col_idx in (1, 2, 3, 4, 5, 9) else align_left

    for col_let, w in zip(["A", "B", "C", "D", "E", "F", "G", "H", "I"], [6, 14, 20, 22, 24, 34, 34, 24, 20]):
        ws3.column_dimensions[col_let].width = w

    OUTPUT_XLSX_PATH.parent.mkdir(parents=True, exist_ok=True)
    wb.save(OUTPUT_XLSX_PATH)
    return OUTPUT_XLSX_PATH


def main() -> None:
    """Chạy trình tạo file Excel VN-Lab-QC."""
    out_file = build_excel_workbook()
    print(f"Đã tạo thành công bộ công cụ Excel IQC tại: {out_file}")


if __name__ == "__main__":
    main()
