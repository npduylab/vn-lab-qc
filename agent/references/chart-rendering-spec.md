# 🎨 Đặc Tả Kỹ Thuật & Khung Code Mẫu Dựng Hình Biểu Đồ Levey-Jennings (`chart-rendering-spec.md`)

Tài liệu tham chiếu thuộc `vn-lab-qc/agent/references/` cung cấp khung code mẫu chuẩn hóa cho AI Agent khi dựng biểu đồ Levey-Jennings bằng **Pure Inline SVG (HTML5/React)** hoặc **Python `matplotlib` (300 DPI)**.

---

## 1. Hệ Tọa Độ & Bảng Màu Y Khoa Chuẩn (`NPDuyLab Clinical Palette`)

| Thành phần | Mã màu Hex | Kiểu nét / Ký hiệu | Ý nghĩa lâm sàng |
| :--- | :---: | :---: | :--- |
| **Dải nền `[-1SD, +1SD]`** | `#DCFCE7` | Opacity `0.55` | Vùng vận hành an toàn (`68.27%` phân phối chuẩn) |
| **Dải nền `±1SD → ±2SD`** | `#FEF9C3` | Opacity `0.55` | Vùng giám sát sớm (`95.45%` phân phối chuẩn) |
| **Dải nền `±2SD → ±3SD`** | `#FEE2E2` | Opacity `0.55` | Vùng cảnh báo cao / tiệm cận bác bỏ (`99.73%`) |
| **Đường `Mean (0 SD)`** | `#15803D` | Nét liền (`1.8px`) | Giá trị đích trung tâm |
| **Đường `±1SD`** | `#64748B` | Nét chấm (`4,4`, `1.0px`) | Giới hạn `±1SD` |
| **Đường `±2SD`** | `#D97706` | Nét đứt (`6,4`, `1.4px`) | Ngưỡng cảnh báo `1-2s` |
| **Đường `±3SD`** | `#DC2626` | Nét liền/đứt đậm (`1.8px`) | Ngưỡng bác bỏ `1-3s` |
| **Điểm Đạt (`PASS` - L1 / L2 / L3)** | `#004AAD` / `#0D9488` / `#7C3AED` | Tròn đặc `●` (`r = 5px`) | Trong kiểm soát |
| **Điểm Cảnh báo (`1-2s`)** | `#F59E0B` (viền `#B45309`) | Tam giác `▲` | Kích hoạt kiểm tra quy tắc phụ |
| **Điểm Bác bỏ (`REJECT`)** | `#DC2626` (viền `#FFFFFF`) | Vuông lớn `■` + Nhãn đỏ | Bác bỏ lần chạy, bắt buộc thực hiện CAPA |

---

## 2. Công Thức Ánh Xạ Tọa Độ Pure SVG (Cho Claude Artifacts & Gemini Canvas)

Sử dụng SVG thuần (`viewBox="0 0 920 400"`) không cần thư viện ngoài để đảm bảo hiển thị tức thì 100%:

```javascript
// Kích thước khung vẽ chuẩn
const W = 920, H = 400;
const PAD = { left: 72, right: 64, top: 36, bottom: 46 };
const plotW = W - PAD.left - PAD.right;
const plotH = H - PAD.top - PAD.bottom;

// Tự động mở rộng giới hạn trục Y nếu có điểm văng > 3.6 SD
const maxAbsZ = Math.max(3.5, ...allPoints.map(p => Math.abs(p.z)));
const yLim = Math.max(4.0, Math.ceil(maxAbsZ + 0.5));

// Ánh xạ ngày thứ idx (0..N-1) sang tọa độ X và Z-score sang tọa độ Y
const xOf = (idx, total) => PAD.left + (total <= 1 ? plotW / 2 : (idx / (total - 1)) * plotW);
const yOfZ = (z) => PAD.top + ((yLim - z) / (2 * yLim)) * plotH;
```

- **Ký hiệu SVG cho 3 trạng thái điểm:**
  - `PASS`: `<circle cx={x} cy={y} r="5" fill={seriesColor} stroke="#fff" stroke-width="1.5" />`
  - `WARN (1-2s)`: `<polygon points="${x},${y-7} ${x-6.5},${y+5.5} ${x+6.5},${y+5.5}" fill="#F59E0B" stroke="#B45309" stroke-width="1.5" />`
  - `REJECT`: `<rect x={x-6.5} y={y-6.5} width="13" height="13" rx="2" fill="#DC2626" stroke="#fff" stroke-width="2" />` kèm `<text x={x} y={z >= 0 ? y - 12 : y + 20} text-anchor="middle" fill="#B91C1C" font-size="11" font-weight="700">{ruleCode}</text>`

---

## 3. Khung Hàm Python `matplotlib` 300 DPI Chuẩn Tiếng Việt (Cho ChatGPT & CLI)

```python
import math
import matplotlib.pyplot as plt

plt.rcParams["font.sans-serif"] = ["DejaVu Sans", "Arial", "Segoe UI"]
plt.rcParams["axes.unicode_minus"] = False

def draw_lj_panel(ax, days, values, mean, sd, title, unit, color="#004AAD", statuses=None, labels=None):
    z_scores = [(v - mean) / sd for v in values]
    y_lim = max(4.0, math.ceil(max([abs(z) for z in z_scores] + [3.5]) + 0.5))

    # Tô 3 dải màu phân vị nền
    ax.axhspan(-3, -2, color="#FEE2E2", alpha=0.6, zorder=0)
    ax.axhspan(2, 3, color="#FEE2E2", alpha=0.6, zorder=0)
    ax.axhspan(-2, -1, color="#FEF9C3", alpha=0.6, zorder=0)
    ax.axhspan(1, 2, color="#FEF9C3", alpha=0.6, zorder=0)
    ax.axhspan(-1, 1, color="#DCFCE7", alpha=0.6, zorder=0)

    # 7 đường giới hạn kiểm soát
    ax.axhline(0, color="#15803D", lw=1.8, ls="-", zorder=1)
    for k, col, ls, lw in [(1, "#64748B", ":", 1.0), (2, "#D97706", "--", 1.4), (3, "#DC2626", "-", 1.7)]:
        ax.axhline(k, color=col, ls=ls, lw=lw, zorder=1)
        ax.axhline(-k, color=col, ls=ls, lw=lw, zorder=1)

    # Đường nối chuỗi ngày
    ax.plot(days, z_scores, color=color, lw=1.8, zorder=2, alpha=0.85)

    # Vẽ từng điểm theo trạng thái PASS / WARN / REJECT
    for i, (d, z) in enumerate(zip(days, z_scores)):
        st = statuses[i] if statuses else ("REJECT" if abs(z) > 3 else ("WARN" if abs(z) > 2 else "PASS"))
        lbl = labels[i] if labels else ""
        if st == "REJECT":
            ax.scatter(d, z, marker="s", s=85, color="#DC2626", edgecolors="white", lw=1.5, zorder=4)
            if lbl:
                offset = 0.35 if z >= 0 else -0.45
                ax.text(d, z + offset, lbl, ha="center", va="center", fontsize=8.5, fontweight="bold", color="#B91C1C")
        elif st == "WARN":
            ax.scatter(d, z, marker="^", s=80, color="#F59E0B", edgecolors="#B45309", lw=1.2, zorder=4)
        else:
            ax.scatter(d, z, marker="o", s=50, color=color, edgecolors="white", lw=1.2, zorder=3)

    # Trục tung trái: Nồng độ thực | Trục tung phải: Z-score (±SD)
    ticks = [-3, -2, -1, 0, 1, 2, 3]
    ax.set_ylim(-y_lim, y_lim)
    ax.set_yticks(ticks)
    ax.set_yticklabels([f"{mean + k * sd:.2f}" for k in ticks], fontsize=9)
    ax.set_ylabel(f"Nồng độ ({unit})", fontweight="bold")

    ax_r = ax.twinx()
    ax_r.set_ylim(-y_lim, y_lim)
    ax_r.set_yticks(ticks)
    ax_r.set_yticklabels(["-3SD", "-2SD", "-1SD", "Mean", "+1SD", "+2SD", "+3SD"], fontsize=9, fontweight="bold")

    ax.set_title(title, fontsize=11, fontweight="bold", color="#0A2540", pad=8)
    ax.grid(axis="x", ls=":", alpha=0.4)
```
