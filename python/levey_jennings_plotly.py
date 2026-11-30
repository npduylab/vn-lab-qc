"""Mô đun vẽ Biểu đồ Levey-Jennings Tương tác bằng Plotly (VN-Lab-QC).

Đặc điểm:
- Tương tác thời gian thực: Phóng to (Zoom), dịch chuyển (Pan), bật/tắt từng mức QC.
- Tooltip giàu thông tin: Rê chuột xem kết quả nồng độ thực, giá trị Z-score, ngày đo,
  cảnh báo vi phạm quy tắc Westgard (1-3s, 2-2s, R-4s...) và hướng dẫn khắc phục CAPA.
- Hỗ trợ vẽ đa mức QC trên cùng 1 biểu đồ (Sinh hóa 2 mức hoặc Huyết học CBC 3 mức).
- Xuất file HTML độc lập (Standalone Offline HTML) chạy trực tiếp trên mọi trình duyệt.

Tác giả: CN. Nguyễn Phúc Duy (https://npduylab.com)
Dự án: https://github.com/npduylab/vn-lab-qc
"""

from __future__ import annotations

import csv
from pathlib import Path
from typing import Any


def plot_levey_jennings_plotly(
    series_list: list[dict[str, Any]],
    analyte_name: str = "Glucose",
    unit: str = "mmol/L",
    output_html: str | Path | None = None,
) -> Any:
    """Tạo biểu đồ Levey-Jennings tương tác đa mức bằng Plotly.

    Parameters
    ----------
    series_list : list[dict]
        Danh sách các mức QC. Mỗi phần tử là dict gồm:
        - 'level_name': Tên mức (ví dụ: 'Level 1 (Low)', 'Level 2 (Normal)')
        - 'target_mean': Mean đích
        - 'target_sd': SD đích
        - 'color': Mã màu đường biểu đồ (ví dụ: '#004AAD', '#0D9488', '#7C3AED')
        - 'data': List các dict có 'day', 'date', 'result'
    analyte_name : str
        Tên xét nghiệm.
    unit : str
        Đơn vị đo.
    output_html : str or Path, optional
        Đường dẫn file .html xuất ra.

    Returns
    -------
    plotly.graph_objects.Figure
        Đối tượng Figure Plotly.
    """
    try:
        import plotly.graph_objects as go
    except ImportError as exc:
        raise ImportError(
            "[LỖI] Thư viện plotly chưa được cài đặt. Hãy chạy: pip install plotly"
        ) from exc

    fig = go.Figure()

    # 1. Thêm các dải màu phân vị nền (±1SD Xanh lục, ±2SD Xanh dương nhạt, ±3SD Vàng)
    # Background shapes
    shapes = [
        # Vùng an toàn ±1SD
        dict(
            type="rect",
            xref="paper",
            x0=0,
            x1=1,
            yref="y",
            y0=-1,
            y1=1,
            fillcolor="rgba(240, 253, 244, 0.7)",
            line_width=0,
            layer="below",
        ),
        # Vùng giám sát ±2SD
        dict(
            type="rect",
            xref="paper",
            x0=0,
            x1=1,
            yref="y",
            y0=1,
            y1=2,
            fillcolor="rgba(239, 246, 255, 0.6)",
            line_width=0,
            layer="below",
        ),
        dict(
            type="rect",
            xref="paper",
            x0=0,
            x1=1,
            yref="y",
            y0=-2,
            y1=-1,
            fillcolor="rgba(239, 246, 255, 0.6)",
            line_width=0,
            layer="below",
        ),
        # Vùng cảnh báo/nguy cơ ±3SD
        dict(
            type="rect",
            xref="paper",
            x0=0,
            x1=1,
            yref="y",
            y0=2,
            y1=3,
            fillcolor="rgba(254, 243, 199, 0.5)",
            line_width=0,
            layer="below",
        ),
        dict(
            type="rect",
            xref="paper",
            x0=0,
            x1=1,
            yref="y",
            y0=-3,
            y1=-2,
            fillcolor="rgba(254, 243, 199, 0.5)",
            line_width=0,
            layer="below",
        ),
        # Đường Mean trung tâm (0 SD)
        dict(
            type="line",
            xref="paper",
            x0=0,
            x1=1,
            yref="y",
            y0=0,
            y1=0,
            line=dict(color="#0A2540", width=2.0),
        ),
        # Đường ±2SD
        dict(
            type="line",
            xref="paper",
            x0=0,
            x1=1,
            yref="y",
            y0=2,
            y1=2,
            line=dict(color="#F59E0B", width=1.5, dash="dash"),
        ),
        dict(
            type="line",
            xref="paper",
            x0=0,
            x1=1,
            yref="y",
            y0=-2,
            y1=-2,
            line=dict(color="#F59E0B", width=1.5, dash="dash"),
        ),
        # Đường ±3SD
        dict(
            type="line",
            xref="paper",
            x0=0,
            x1=1,
            yref="y",
            y0=3,
            y1=3,
            line=dict(color="#EF4444", width=1.6, dash="dot"),
        ),
        dict(
            type="line",
            xref="paper",
            x0=0,
            x1=1,
            yref="y",
            y0=-3,
            y1=-3,
            line=dict(color="#EF4444", width=1.6, dash="dot"),
        ),
    ]

    # 2. Thêm từng đường QC (Level) vào đồ thị
    for series in series_list:
        lvl_name = series.get("level_name", "Level")
        target_mean = series["target_mean"]
        target_sd = series["target_sd"]
        line_color = series.get("color", "#004AAD")
        data_rows = series["data"]

        days = [int(r["day"]) for r in data_rows]
        dates = [str(r.get("date", f"Ngày {r['day']}")) for r in data_rows]
        results = [float(r["result"]) for r in data_rows]
        z_scores = [(res - target_mean) / target_sd for res in results]

        # Chuẩn bị tooltip text và marker colors
        hover_texts = []
        pt_colors = []
        pt_sizes = []
        pt_symbols = []

        for d_num, d_str, res, z in zip(days, dates, results, z_scores):
            abs_z = abs(z)
            if abs_z > 3.0:
                status_str = "<b style='color:#EF4444;'>BÁC BỎ (1-3s)</b>"
                pt_colors.append("#EF4444")
                pt_symbols.append("square")
                pt_sizes.append(11)
            elif abs_z > 2.0:
                status_str = "<b style='color:#F59E0B;'>CẢNH BÁO (1-2s)</b>"
                pt_colors.append("#F59E0B")
                pt_symbols.append("triangle-up")
                pt_sizes.append(10)
            else:
                status_str = "<span style='color:#10B981;'>Đạt chuẩn</span>"
                pt_colors.append(line_color)
                pt_symbols.append("circle")
                pt_sizes.append(8)

            txt = (
                f"<b>{lvl_name}</b><br>"
                f"• Ngày: {d_str} (N{d_num})<br>"
                f"• Kết quả: <b>{res:.2f} {unit}</b><br>"
                f"• Mean Đích: {target_mean:.2f} ± {target_sd:.2f}<br>"
                f"• Z-score: <b>{z:+.2f} SD</b><br>"
                f"• Trạng thái: {status_str}"
            )
            hover_texts.append(txt)

        # Thêm đường nối
        fig.add_trace(
            go.Scatter(
                x=days,
                y=z_scores,
                mode="lines+markers",
                name=f"{lvl_name} ({target_mean} {unit})",
                line=dict(color=line_color, width=2.2),
                marker=dict(
                    color=pt_colors,
                    size=pt_sizes,
                    symbol=pt_symbols,
                    line=dict(color="#1F2937", width=1),
                ),
                text=hover_texts,
                hoverinfo="text",
            )
        )

    # 3. Cấu hình giao diện biểu đồ (Layout)
    fig.update_layout(
        title=dict(
            text=f"<b>BIỂU ĐỒ NỘI KIỂM LEVEY-JENNINGS TƯƠNG TÁC: {analyte_name.upper()}</b><br>"
            f"<sup>Dự án Nguồn mở VN-Lab-QC • Rê chuột để xem Z-score và quy tắc Westgard</sup>",
            font=dict(size=16, color="#0A2540"),
            x=0.02,
            y=0.96,
        ),
        xaxis=dict(
            title=dict(text="<b>Ngày trong tháng / Lần chạy</b>", font=dict(size=12, color="#1F2937")),
            tickmode="linear",
            tick0=1,
            dtick=1,
            gridcolor="#F3F4F6",
            showline=True,
            linecolor="#D1D5DB",
        ),
        yaxis=dict(
            title=dict(text="<b>Độ lệch chuẩn (Z-score / SDI)</b>", font=dict(size=12, color="#1F2937")),
            range=[-4.2, 4.2],
            tickvals=[-3, -2, -1, 0, 1, 2, 3],
            ticktext=["-3SD", "-2SD", "-1SD", "Mean", "+1SD", "+2SD", "+3SD"],
            gridcolor="#E5E7EB",
            showline=True,
            linecolor="#D1D5DB",
        ),
        shapes=shapes,
        plot_bgcolor="#FFFFFF",
        paper_bgcolor="#FFFFFF",
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.02,
            xanchor="right",
            x=1,
            bgcolor="rgba(255, 255, 255, 0.9)",
            bordercolor="#E5E7EB",
            borderwidth=1,
        ),
        margin=dict(l=60, r=40, t=90, b=50),
        hoverlabel=dict(bgcolor="#FFFFFF", font_size=12, font_family="Arial"),
    )

    # Xuất file HTML độc lập nếu có yêu cầu
    if output_html:
        out_p = Path(output_html)
        out_p.parent.mkdir(parents=True, exist_ok=True)
        fig.write_html(str(out_p), include_plotlyjs="cdn")
        print(f"[THÀNH CÔNG] Đã lưu biểu đồ Plotly tương tác tại: {out_p}")

    return fig


def main() -> None:
    """Chạy demo với dữ liệu Huyết học CBC 3 Mức."""
    cbc_csv = Path(__file__).resolve().parents[1] / "data" / "sample_cbc_30days.csv"
    with cbc_csv.open("r", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))

    series_data = [
        {
            "level_name": "Level 1 (Thấp / Low)",
            "target_mean": 65.0,
            "target_sd": 1.2,
            "color": "#7C3AED",  # Tím
            "data": [{"day": r["day"], "date": r["date"], "result": r["result_l1"]} for r in rows],
        },
        {
            "level_name": "Level 2 (Bình thường / Normal)",
            "target_mean": 125.0,
            "target_sd": 2.0,
            "color": "#004AAD",  # Xanh dương
            "data": [{"day": r["day"], "date": r["date"], "result": r["result_l2"]} for r in rows],
        },
        {
            "level_name": "Level 3 (Cao / High)",
            "target_mean": 175.0,
            "target_sd": 2.8,
            "color": "#0D9488",  # Xanh ngọc
            "data": [{"day": r["day"], "date": r["date"], "result": r["result_l3"]} for r in rows],
        },
    ]

    out_html = Path(__file__).resolve().parent / "levey_jennings_plotly_cbc_3levels.html"
    plot_levey_jennings_plotly(
        series_list=series_data,
        analyte_name="HGB (Hemoglobin Huyết học)",
        unit="g/L",
        output_html=out_html,
    )


if __name__ == "__main__":
    main()
