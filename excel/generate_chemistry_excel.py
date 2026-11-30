"""Script tạo bộ công cụ Excel Nội kiểm Sinh hóa 2 Mức (VN-Lab-QC-Chemistry-v1.xlsx).

Đặc điểm:
- 100% thuần công thức Excel (.xlsx), không dùng VBA/Macro, không bị chặn bảo mật.
- Kiểm soát 2 mức QC (Level 1: Bình thường/Normal, Level 2: Bệnh lý/Pathological) cho Sinh hóa (Glucose, Creatinin, AST, ALT, Cholesterol, Ure...).
- Kiểm tra toàn bộ Quy tắc Westgard Cổ điển & Westgard Sigma:
  1-3s, 2-2s, R-4s, 3-1s, 4-1s, 10x, 1-2s (Cảnh báo).
- Đánh giá Six Sigma và tự động khuyến nghị bộ quy tắc phù hợp.
- Tự động vẽ Biểu đồ Levey-Jennings 2 đường chuẩn hóa (Z-score SDI: -4SD đến +4SD).

Tác giả: CN. Nguyễn Phúc Duy (https://npduylab.com)
Dự án: https://github.com/npduylab/vn-lab-qc
"""

from __future__ import annotations

from pathlib import Path
import shutil
import generate_iqc_excel


PROJECT_ROOT = Path(__file__).resolve().parents[1]
OUTPUT_CHEM_PATH = PROJECT_ROOT / "excel" / "VN-Lab-QC-Chemistry-v1.xlsx"


def main() -> None:
    # Chạy generator chuẩn
    out_file = generate_iqc_excel.build_excel_workbook()
    shutil.copy(out_file, OUTPUT_CHEM_PATH)
    print(f"Đã tạo thành công bộ Excel QC Sinh hóa tại: {OUTPUT_CHEM_PATH}")


if __name__ == "__main__":
    main()
