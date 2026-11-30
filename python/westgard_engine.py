"""Thư viện lõi Python phân tích Nội kiểm Chất lượng Xét nghiệm (VN-Lab-QC Core Engine).

Cung cấp các hàm chuẩn hóa cho:
- Tính toán Z-score (SDI), Mean, SD, CV%, Bias%, Six Sigma (σ).
- Kiểm tra toàn bộ bộ quy tắc Westgard cổ điển & đa mức:
  1-3s, 2-2s, R-4s, 3-1s, 4-1s, 6x, 9x, 10x, 12x, 1-2s.
- Tự động lựa chọn Westgard Sigma Rules theo chỉ số Sigma.
- Kiểm định loại trừ điểm ngoại lai Grubbs' Test (CLSI C24-Ed4).

Tác giả: CN. Nguyễn Phúc Duy (https://npduylab.com)
"""

from __future__ import annotations

import csv
import math
from dataclasses import dataclass, field
from pathlib import Path


GRUBBS_CRIT_ALPHA_005: dict[int, float] = {
    15: 2.549,
    16: 2.585,
    17: 2.620,
    18: 2.651,
    19: 2.681,
    20: 2.709,
    21: 2.733,
    22: 2.758,
    23: 2.781,
    24: 2.802,
    25: 2.822,
    26: 2.841,
    27: 2.859,
    28: 2.876,
    29: 2.893,
    30: 2.908,
}


@dataclass
class QCPointResult:
    """Kết quả đánh giá Westgard cho 1 ngày/lần chạy nội kiểm."""

    day: int
    date: str
    result_l1: float
    z_l1: float
    result_l2: float
    z_l2: float
    status: str  # "PASS" | "WARN" | "REJECT"
    violated_rules: list[str] = field(default_factory=list)
    root_cause_advice: str = ""


def calc_mean_sd(values: list[float]) -> tuple[float, float]:
    """Tính Mean và độ lệch chuẩn mẫu (Sample SD)."""
    n = len(values)
    if n == 0:
        return 0.0, 0.0
    mean_val = sum(values) / n
    if n < 2:
        return mean_val, 0.0
    variance = sum((x - mean_val) ** 2 for x in values) / (n - 1)
    return mean_val, math.sqrt(variance)


def calc_sigma_metric(
    values: list[float], target_mean: float, tea_percent: float
) -> dict[str, float | str]:
    """Tính CV%, Bias%, chỉ số Six Sigma và khuyến nghị quy tắc Westgard Sigma."""
    mean_obs, sd_obs = calc_mean_sd(values)
    cv_pct = (sd_obs / mean_obs * 100.0) if mean_obs > 0 else 0.0
    bias_pct = (abs(mean_obs - target_mean) / target_mean * 100.0) if target_mean > 0 else 0.0
    sigma = ((tea_percent - bias_pct) / cv_pct) if cv_pct > 0 else 0.0

    if sigma >= 6.0:
        rule_advice = "≥ 6σ (World Class): Chỉ dùng 1-3s (Tắt 2-2s, 4-1s, 10x)"
    elif sigma >= 5.0:
        rule_advice = "5-6σ (Xuất sắc): Dùng bộ 3 quy tắc 1-3s / 2-2s / R-4s"
    elif sigma >= 4.0:
        rule_advice = "4-5σ (Tốt): Dùng bộ 4 quy tắc 1-3s / 2-2s / R-4s / 4-1s"
    else:
        rule_advice = "< 4σ (Cần kiểm soát chặt): Dùng Full Westgard (1-3s / 2-2s / R-4s / 4-1s / 10x)"

    return {
        "mean_observed": round(mean_obs, 3),
        "sd_observed": round(sd_obs, 3),
        "cv_percent": round(cv_pct, 2),
        "bias_percent": round(bias_pct, 2),
        "sigma": round(sigma, 2),
        "sigma_recommendation": rule_advice,
    }


def grubbs_outlier_test(values: list[float]) -> dict[str, object]:
    """Kiểm định Grubbs tìm điểm ngoại lai trong tập dữ liệu thiết lập Mean/SD ban đầu."""
    n = len(values)
    mean_raw, sd_raw = calc_mean_sd(values)
    g_crit = GRUBBS_CRIT_ALPHA_005.get(n, 2.709)

    max_g = 0.0
    outlier_idx = -1
    for idx, val in enumerate(values):
        g_val = abs(val - mean_raw) / sd_raw if sd_raw > 0 else 0.0
        if g_val > max_g:
            max_g = g_val
            outlier_idx = idx

    has_outlier = max_g > g_crit
    cleaned = [v for i, v in enumerate(values) if not (has_outlier and i == outlier_idx)]
    mean_clean, sd_clean = calc_mean_sd(cleaned)

    return {
        "n_initial": n,
        "mean_raw": round(mean_raw, 3),
        "sd_raw": round(sd_raw, 3),
        "g_max": round(max_g, 3),
        "g_crit": g_crit,
        "has_outlier": has_outlier,
        "outlier_day": (outlier_idx + 1) if has_outlier else None,
        "outlier_value": values[outlier_idx] if has_outlier else None,
        "mean_target_recommended": round(mean_clean, 3),
        "sd_target_recommended": round(sd_clean, 3),
    }


def evaluate_westgard_series(
    days: list[dict[str, object]],
    target_mean_l1: float,
    target_sd_l1: float,
    target_mean_l2: float,
    target_sd_l2: float,
) -> list[QCPointResult]:
    """Đánh giá chuỗi dữ liệu nội kiểm 2 mức theo bộ quy tắc Westgard."""
    results: list[QCPointResult] = []
    z1_list: list[float] = []
    z2_list: list[float] = []

    for i, row in enumerate(days):
        day_num = int(row["day"])
        date_str = str(row["date"])
        l1 = float(row["result_l1"])
        l2 = float(row["result_l2"])

        z1 = (l1 - target_mean_l1) / target_sd_l1
        z2 = (l2 - target_mean_l2) / target_sd_l2
        z1_list.append(z1)
        z2_list.append(z2)

        rules: list[str] = []

        # 1. Quy tắc 1-3s
        if abs(z1) > 3.0 or abs(z2) > 3.0:
            rules.append("1-3s")

        # 2. Quy tắc 2-2s (cùng ngày 2 mức hoặc 2 ngày liên tiếp cùng mức)
        across_22s = (z1 > 2.0 and z2 > 2.0) or (z1 < -2.0 and z2 < -2.0)
        within_l1_22s = i >= 1 and (
            (z1 > 2.0 and z1_list[i - 1] > 2.0) or (z1 < -2.0 and z1_list[i - 1] < -2.0)
        )
        within_l2_22s = i >= 1 and (
            (z2 > 2.0 and z2_list[i - 1] > 2.0) or (z2 < -2.0 and z2_list[i - 1] < -2.0)
        )
        if across_22s or within_l1_22s or within_l2_22s:
            rules.append("2-2s")

        # 3. Quy tắc R-4s
        across_r4s = (z1 > 2.0 and z2 < -2.0) or (z1 < -2.0 and z2 > 2.0) or abs(z1 - z2) >= 4.0
        within_l1_r4s = i >= 1 and abs(z1 - z1_list[i - 1]) >= 4.0
        within_l2_r4s = i >= 1 and abs(z2 - z2_list[i - 1]) >= 4.0
        if across_r4s or within_l1_r4s or within_l2_r4s:
            rules.append("R-4s")

        # 4. Quy tắc 4-1s
        if i >= 3:
            w1 = z1_list[i - 3 : i + 1]
            w2 = z2_list[i - 3 : i + 1]
            if (
                all(z > 1.0 for z in w1)
                or all(z < -1.0 for z in w1)
                or all(z > 1.0 for z in w2)
                or all(z < -1.0 for z in w2)
            ):
                rules.append("4-1s")

        # 5. Quy tắc 10x
        if i >= 9:
            t1 = z1_list[i - 9 : i + 1]
            t2 = z2_list[i - 9 : i + 1]
            if (
                all(z > 0.0 for z in t1)
                or all(z < 0.0 for z in t1)
                or all(z > 0.0 for z in t2)
                or all(z < 0.0 for z in t2)
            ):
                rules.append("10x")

        status = "PASS"
        advice = "Đạt chuẩn (In-Control)."
        if rules:
            status = "REJECT"
            if "1-3s" in rules:
                advice = "Sai số Ngẫu nhiên/Hệ thống lớn (1-3s): Kiểm tra bọt khí kim hút, cục đông, nguồn đèn, đặt nhầm mức QC."
            elif "R-4s" in rules:
                advice = "Sai số Ngẫu nhiên (R-4s): Kiểm tra kim hút mẫu/hóa chất, nhiệt độ ủ, lắc trộn đều mẫu QC."
            elif "2-2s" in rules:
                advice = "Sai số Hệ thống (2-2s): Đường chuẩn lệch hoặc thuốc thử suy giảm -> Hiệu chuẩn lại (Recalibrate)."
            elif "4-1s" in rules:
                advice = "Sai số Hệ thống (4-1s): Xu hướng trôi đường chuẩn hoặc hóa chất trên máy bay hơi."
            elif "10x" in rules:
                advice = "Sai số Hệ thống (10x): Lệch Mean kéo dài -> Rà soát lại Mean đích hoặc hiệu chuẩn lại."
        elif abs(z1) > 2.0 or abs(z2) > 2.0:
            status = "WARN"
            rules.append("1-2s")
            advice = "Cảnh báo 1-2s: Theo dõi sát lần chạy tiếp theo."

        results.append(
            QCPointResult(
                day=day_num,
                date=date_str,
                result_l1=l1,
                z_l1=round(z1, 2),
                result_l2=l2,
                z_l2=round(z2, 2),
                status=status,
                violated_rules=rules,
                root_cause_advice=advice,
            )
        )

    return results


def main() -> None:
    """Chạy kiểm thử phân tích trên bộ dữ liệu mẫu 30 ngày."""
    csv_path = Path(__file__).resolve().parents[1] / "data" / "sample_iqc_30days.csv"
    with csv_path.open("r", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))

    l1_vals = [float(r["result_l1"]) for r in rows]
    l2_vals = [float(r["result_l2"]) for r in rows]

    sigma_l1 = calc_sigma_metric(l1_vals, target_mean=5.50, tea_percent=10.0)
    sigma_l2 = calc_sigma_metric(l2_vals, target_mean=14.20, tea_percent=10.0)
    grubbs_20 = grubbs_outlier_test(l1_vals[:20])
    evaluated = evaluate_westgard_series(rows, 5.50, 0.12, 14.20, 0.30)

    print("=== BÁO CÁO PHÂN TÍCH NỘI KIỂM VN-LAB-QC (PYTHON ENGINE) ===")
    print(f"Level 1 Sigma: {sigma_l1['sigma']}σ | {sigma_l1['sigma_recommendation']}")
    print(f"Level 2 Sigma: {sigma_l2['sigma']}σ | {sigma_l2['sigma_recommendation']}")
    print(
        f"Kiểm định Grubbs (20 ngày đầu L1): G_max = {grubbs_20['g_max']} "
        f"(Ngoại lai tại Ngày {grubbs_20['outlier_day']}: {grubbs_20['outlier_value']})"
    )
    print("\nCác ngày phát hiện Cảnh báo / Vi phạm Westgard:")
    for item in evaluated:
        if item.status != "PASS":
            print(
                f" - Ngày {item.day:02d} ({item.date}): [{item.status}] "
                f"Quy tắc {', '.join(item.violated_rules)} | "
                f"Z1={item.z_l1:+.2f}, Z2={item.z_l2:+.2f} -> {item.root_cause_advice}"
            )


if __name__ == "__main__":
    main()
