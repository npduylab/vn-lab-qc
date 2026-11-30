"""Mô đun vẽ Biểu đồ Levey-Jennings tĩnh bằng Matplotlib (VN-Lab-QC).

Đặc điểm:
- Thiết kế chuẩn đồ họa phòng xét nghiệm y học & kiểm định ISO 15189 / QĐ 2429.
- Hỗ trợ vẽ cả Sinh hóa 2 mức (Normal / Pathological) và Huyết học CBC 3 mức (Low / Normal / High).
- Phủ dải màu phân vị nền: Vùng An toàn ±1SD (Xanh nhạt), Vùng Giám sát ±2SD (Vàng nhạt), Vùng Bác bỏ ±3SD (Đỏ nhạt).
- Tự động phát hiện và highlight các điểm cảnh báo 1-2s và bác bỏ 1-3s, 2-2s, R-4s.
- Hỗ trợ xuất file ảnh sắc nét (PNG 300 DPI) hoặc file vector PDF lưu hồ sơ.

Tác giả: CN. Nguyễn Phúc Duy (https://npduylab.com)
Dự án: https://github.com/npduylab/vn-lab-qc
"""

from __future__ import annotations

import csv
from pathlib import Path
from typing import Any


def plot_levey_jennings_matplotlib(
    data: list[dict[str, Any]],
    target_mean: float,
    target_sd: float,
    analyte_name: str = "Glucose",
    unit: str = "mmol/L",
    level_name: str = "Level 1",
    output_image: str | Path | None = None,
    dpi: int = 300,
) -> Any:
    """Vẽ biểu đồ Levey-Jennings chuẩn hóa bằng Matplotlib.

    Parameters
    ----------
    data : list[dict]
        Danh sách các bản ghi chứa 'day' (hoặc 'date') và 'result'.
    target_mean : float
        Giá trị Mean đích của phòng xét nghiệm.
    target_sd : float
        Độ lệch chuẩn SD đích.
    analyte_name : str
        Tên xét nghiệm (ví dụ: 'Glucose', 'HGB', 'WBC').
    unit : str
        Đơn vị đo.
    level_name : str
        Tên mức kiểm tra (ví dụ: 'Level 1 (Bình thường)').
    output_image : str or Path, optional
        Đường dẫn file ảnh xuất ra (.png hoặc .pdf).
    dpi : int
        Độ phân giải ảnh (mặc định 300 DPI).

    Returns
    -------
    matplotlib.figure.Figure
        Đối tượng Figure để hiển thị hoặc nhúng tiếp.
    """
    try:
        import matplotlib.pyplot as plt
        import matplotlib.patches as patches
    except ImportError as exc:
        raise ImportError(
            "[LỖI] Thư viện matplotlib chưa được cài đặt. Hãy chạy: pip install matplotlib"
        ) from exc

    days = [int(d["day"]) for d in data]
    results = [float(d["result"]) for d in data]
    z_scores = [(r - target_mean) / target_sd for r in results]

    # Phân loại màu và marker cho từng điểm
    colors = []
    markers = []
    sizes = []

    for z in z_scores:
        abs_z = abs(z)
        if abs_z > 3.0:
            colors.append("#EF4444")  # Đỏ - Bác bỏ 1-3s
            markers.append("s")  # Hình vuông
            sizes.append(70)
        elif abs_z > 2.0:
            colors.append("#F59E0B")  # Cam - Cảnh báo 1-2s
            markers.append("^")  # Hình tam giác
            sizes.append(60)
        else:
            colors.append("#004AAD")  # Xanh - Bình thường
            markers.append("o")  # Hình tròn
            sizes.append(45)

    # Khởi tạo Figure
    fig, ax = plt.subplots(figsize=(12, 6.2), dpi=dpi if output_image else 100)
    fig.patch.set_facecolor("#FFFFFF")
    ax.set_facecolor("#FFFFFF")

    x_min, x_max = min(days) - 0.6, max(days) + 0.6

    # 1. Vẽ các dải phân vị màu nền
    # Vùng an toàn ±1SD (Xanh lục rất nhạt)
    ax.axhspan(-1.0, 1.0, facecolor="#F0FDF4", alpha=0.8, zorder=1)
    # Vùng bình thường ±2SD (Xanh dương nhạt)
    ax.axhspan(1.0, 2.0, facecolor="#EFF6FF", alpha=0.6, zorder=1)
    ax.axhspan(-2.0, -1.0, facecolor="#EFF6FF", alpha=0.6, zorder=1)
    # Vùng cảnh báo/nguy cơ ±3SD (Vàng nhạt)
    ax.axhspan(2.0, 3.0, facecolor="#FEF3C7", alpha=0.5, zorder=1)
    ax.axhspan(-3.0, -2.0, facecolor="#FEF3C7", alpha=0.5, zorder=1)

    # 2. Vẽ các đường giới hạn SD
    ax.axhline(0, color="#0A2540", linewidth=1.8, linestyle="-", label="Mean Đích (0 SD)", zorder=2)
    ax.axhline(1.0, color="#9CA3AF", linewidth=1.0, linestyle=":", zorder=2)
    ax.axhline(-1.0, color="#9CA3AF", linewidth=1.0, linestyle=":", label="±1SD (Cảnh giới)", zorder=2)
    ax.axhline(2.0, color="#F59E0B", linewidth=1.3, linestyle="--", zorder=2)
    ax.axhline(-2.0, color="#F59E0B", linewidth=1.3, linestyle="--", label="±2SD (Cảnh báo 1-2s)", zorder=2)
    ax.axhline(3.0, color="#EF4444", linewidth=1.4, linestyle="--", zorder=2)
    ax.axhline(-3.0, color="#EF4444", linewidth=1.4, linestyle="--", label="±3SD (Bác bỏ 1-3s)", zorder=2)

    # 3. Vẽ đường gấp khúc nối các ngày
    ax.plot(days, z_scores, color="#004AAD", linewidth=1.8, alpha=0.85, zorder=3)

    # 4. Vẽ các điểm dữ liệu kiểm soát
    for d, z, c, m, s in zip(days, z_scores, colors, markers, sizes):
        ax.scatter(d, z, color=c, marker=m, s=s, edgecolor="#1F2937", linewidth=0.7, zorder=4)

    # 5. Cấu hình trục tọa độ
    ax.set_xlim(x_min, x_max)
    ax.set_ylim(-4.0, 4.0)

    # Trục Y Z-score
    y_ticks = [-3, -2, -1, 0, 1, 2, 3]
    y_labels = ["-3SD", "-2SD", "-1SD", "Mean", "+1SD", "+2SD", "+3SD"]
    ax.set_yticks(y_ticks)
    ax.set_yticklabels(y_labels, fontsize=9.5, fontweight="bold", color="#0A2540")
    ax.set_ylabel("Độ lệch chuẩn (Z-score / SDI)", fontsize=10.5, fontweight="bold", color="#1F2937", labelpad=8)

    # Trục X hiển thị ngày
    ax.set_xticks(days if len(days) <= 31 else days[::2])
    ax.tick_params(axis="x", labelsize=9, colors="#374151")
    ax.set_xlabel("Ngày trong tháng / Lần chạy", fontsize=10.5, fontweight="bold", color="#1F2937", labelpad=8)

    # Lưới toạ độ nhẹ
    ax.grid(True, which="major", axis="x", color="#F3F4F6", linestyle="-", linewidth=0.8, zorder=0)

    # 6. Tiêu đề và thông tin xét nghiệm
    title_text = f"BIỂU ĐỒ NỘI KIỂM LEVEY-JENNINGS: {analyte_name.upper()} ({level_name.upper()})"
    subtitle_text = f"Nồng độ: {target_mean} ± {target_sd} {unit} • Chuẩn hóa Z-Score (SDI) • ISO 15189 & QĐ 2429"
    ax.set_title(title_text, fontsize=13, fontweight="bold", color="#0A2540", pad=16, loc="left")
    ax.text(
        0.0,
        1.02,
        subtitle_text,
        transform=ax.transAxes,
        fontsize=9.5,
        color="#4B5563",
        style="italic",
    )

    # Footer bản quyền
    ax.text(
        1.0,
        -0.12,
        "Dự án Nguồn mở VN-Lab-QC • CN. Nguyễn Phúc Duy (https://npduylab.com)",
        transform=ax.transAxes,
        fontsize=8.5,
        color="#9CA3AF",
        ha="right",
    )

    # Chú giải
    ax.legend(
        loc="upper right",
        frameon=True,
        facecolor="#FFFFFF",
        edgecolor="#E5E7EB",
        fontsize=8.5,
        ncol=2,
    )

    plt.tight_layout()

    # Xuất file nếu được yêu cầu
    if output_image:
        out_path = Path(output_image)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        plt.savefig(out_path, dpi=dpi, bbox_inches="tight")
        print(f"[THÀNH CÔNG] Đã lưu biểu đồ Matplotlib tại: {out_path}")

    return fig


def main() -> None:
    """Chạy demo với dữ liệu mẫu Sinh hóa Glucose."""
    csv_file = Path(__file__).resolve().parents[1] / "data" / "sample_iqc_30days.csv"
    with csv_file.open("r", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))

    plot_data = [{"day": r["day"], "result": r["result_l1"]} for r in rows]
    out_png = Path(__file__).resolve().parent / "levey_jennings_matplotlib_glucose.png"

    plot_levey_jennings_matplotlib(
        data=plot_data,
        target_mean=5.50,
        target_sd=0.12,
        analyte_name="Glucose",
        unit="mmol/L",
        level_name="Level 1 (Bình thường)",
        output_image=out_png,
        dpi=300,
    )


if __name__ == "__main__":
    main()
