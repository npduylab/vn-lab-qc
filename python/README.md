# 🐍 Hướng Dẫn Vẽ Biểu Đồ Levey-Jennings Bằng Python (VN-Lab-QC)

Thư mục này chứa trọn bộ công cụ Python độc lập để phân tích nội kiểm và vẽ biểu đồ **Levey-Jennings** tĩnh và tương tác.

---

## 📁 Danh Sách Tệp Mã Nguồn

1. **[`levey_jennings_matplotlib.py`](levey_jennings_matplotlib.py):**
   - Biểu đồ **Levey-Jennings tĩnh chất lượng cao (300 DPI)** bằng `matplotlib`.
   - Phủ dải màu phân vị nền: Vùng An toàn ±1SD (Xanh lục nhạt), Vùng Giám sát ±2SD (Xanh dương nhạt), Vùng Cảnh báo/Bác bỏ ±3SD (Vàng/Đỏ nhạt).
   - Tự động highlight điểm cảnh báo 1-2s (Tam giác vàng) và điểm bác bỏ 1-3s (Vuông đỏ).
   - Xuất file `.png` hoặc `.pdf` lưu hồ sơ phòng lab theo tiêu chuẩn ISO 15189 / QĐ 2429.
2. **[`levey_jennings_plotly.py`](levey_jennings_plotly.py):**
   - Biểu đồ **Levey-Jennings tương tác trực quan** bằng `plotly`.
   - Hover tooltip thông minh: Rê chuột xem kết quả nồng độ, Z-score, ngày đo, lỗi Westgard và hướng dẫn khắc phục CAPA.
   - Bật/tắt các mức QC trực tiếp trên chú giải (Legend), zoom cận cảnh chuỗi ngày nghi ngờ sai số hệ thống.
   - Xuất file `.html` độc lập chạy trực tiếp trên mọi trình duyệt mà không cần server.
3. **[`westgard_engine.py`](westgard_engine.py):**
   - Động cơ lõi kiểm tra toàn bộ bộ quy tắc Westgard cổ điển & đa mức và tính Six Sigma.

---

## 🛠️ Cài Đặt Môi Trường

```bash
# Cài đặt các thư viện cần thiết
pip install -r requirements.txt
```

---

## 🚀 Hướng Dẫn Sử Dụng Nhanh

### 1. Xuất ảnh biểu đồ Matplotlib (.png / .pdf)

```python
from levey_jennings_matplotlib import plot_levey_jennings_matplotlib

# Dữ liệu nội kiểm gồm ngày và kết quả đo
qc_data = [
    {"day": 1, "result": 5.54},
    {"day": 2, "result": 5.46},
    {"day": 3, "result": 5.58},
    # ...
]

plot_levey_jennings_matplotlib(
    data=qc_data,
    target_mean=5.50,
    target_sd=0.12,
    analyte_name="Glucose",
    unit="mmol/L",
    level_name="Level 1 (Bình thường)",
    output_image="bieu_do_levey_jennings.png",
    dpi=300
)
```

### 2. Xuất biểu đồ Plotly tương tác (.html)

```python
from levey_jennings_plotly import plot_levey_jennings_plotly

series = [
    {
        "level_name": "Level 1 (Thấp)",
        "target_mean": 65.0,
        "target_sd": 1.2,
        "color": "#7C3AED",
        "data": [{"day": 1, "date": "2026-11-01", "result": 65.4}, ...]
    },
    {
        "level_name": "Level 2 (Bình thường)",
        "target_mean": 125.0,
        "target_sd": 2.0,
        "color": "#004AAD",
        "data": [{"day": 1, "date": "2026-11-01", "result": 124.8}, ...]
    }
]

plot_levey_jennings_plotly(
    series_list=series,
    analyte_name="HGB",
    unit="g/L",
    output_html="bieu_do_tuong_tac.html"
)
```
