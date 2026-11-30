/**
 * Core Engine tính toán tọa độ và phần tử SVG cho Biểu đồ Levey-Jennings (VN-Lab-QC).
 * Không phụ thuộc thư viện thứ 3 (Zero-Dependency) — Dùng chung cho React, Vue, Angular.
 *
 * Tác giả: CN. Nguyễn Phúc Duy (https://npduylab.com)
 * Dự án: https://github.com/npduylab/vn-lab-qc
 */

export interface QCDataPoint {
  day: number;
  date?: string;
  result: number;
  note?: string;
}

export interface QCSeries {
  id: string;
  name: string;
  targetMean: number;
  targetSd: number;
  color?: string;
  data: QCDataPoint[];
}

export interface EvaluatedPoint {
  day: number;
  date: string;
  result: number;
  zScore: number;
  cx: number;
  cy: number;
  status: "PASS" | "WARN" | "REJECT";
  violatedRules: string[];
  color: string;
  tooltipText: string;
}

export interface EvaluatedSeries {
  id: string;
  name: string;
  targetMean: number;
  targetSd: number;
  color: string;
  points: EvaluatedPoint[];
  polylinePoints: string;
}

export interface ChartDimensions {
  width: number;
  height: number;
  padLeft: number;
  padRight: number;
  padTop: number;
  padBottom: number;
}

export const DEFAULT_DIMENSIONS: ChartDimensions = {
  width: 900,
  height: 380,
  padLeft: 55,
  padRight: 25,
  padTop: 30,
  padBottom: 40,
};

export class LeveyJenningsCore {
  /**
   * Tính toán vị trí Y trên SVG từ giá trị Z-score (khoảng -4SD đến +4SD)
   */
  public static yForZ(z: number, dims: ChartDimensions): number {
    const clampedZ = Math.max(-4.0, Math.min(4.0, z));
    const plotH = dims.height - dims.padTop - dims.padBottom;
    // Z = +4 ở trên cùng (padTop), Z = -4 ở đáy (padTop + plotH)
    return dims.padTop + ((4.0 - clampedZ) / 8.0) * plotH;
  }

  /**
   * Tính toán vị trí X trên SVG từ số thứ tự ngày (1 đến maxDays)
   */
  public static xForDay(day: number, minDay: number, maxDay: number, dims: ChartDimensions): number {
    const plotW = dims.width - dims.padLeft - dims.padRight;
    if (maxDay === minDay) return dims.padLeft + plotW / 2;
    return dims.padLeft + ((day - minDay) / (maxDay - minDay)) * plotW;
  }

  /**
   * Đánh giá chuỗi dữ liệu QC và tính toán toàn bộ tọa độ hình học
   */
  public static evaluateSeriesList(
    seriesList: QCSeries[],
    dims: ChartDimensions = DEFAULT_DIMENSIONS,
    unit: string = ""
  ): EvaluatedSeries[] {
    if (!seriesList || seriesList.length === 0) return [];

    let allDays: number[] = [];
    seriesList.forEach((s) => {
      s.data.forEach((d) => allDays.push(d.day));
    });
    const minDay = allDays.length > 0 ? Math.min(...allDays) : 1;
    const maxDay = allDays.length > 0 ? Math.max(...allDays) : 30;

    const defaultColors = ["#7C3AED", "#004AAD", "#0D9488", "#EA580C"];

    return seriesList.map((series, sIdx) => {
      const color = series.color || defaultColors[sIdx % defaultColors.length];
      const mean = series.targetMean;
      const sd = series.targetSd;

      const evalPoints: EvaluatedPoint[] = series.data.map((pt, pIdx) => {
        const z = sd > 0 ? (pt.result - mean) / sd : 0;
        const cx = this.xForDay(pt.day, minDay, maxDay, dims);
        const cy = this.yForZ(z, dims);

        const rules: string[] = [];
        let status: "PASS" | "WARN" | "REJECT" = "PASS";
        let ptColor = color;

        // Kiểm tra 1-3s
        if (Math.abs(z) > 3.0) {
          rules.push("1-3s");
          status = "REJECT";
          ptColor = "#EF4444";
        }
        // Kiểm tra 1-2s (Cảnh báo)
        else if (Math.abs(z) > 2.0) {
          rules.push("1-2s");
          status = "WARN";
          ptColor = "#F59E0B";
        }

        // Kiểm tra 2-2s trên cùng mức
        if (pIdx > 0) {
          const prevZ = sd > 0 ? (series.data[pIdx - 1].result - mean) / sd : 0;
          if ((z > 2.0 && prevZ > 2.0) || (z < -2.0 && prevZ < -2.0)) {
            rules.push("2-2s");
            status = "REJECT";
            ptColor = "#EF4444";
          }
          if (Math.abs(z - prevZ) >= 4.0) {
            rules.push("R-4s");
            status = "REJECT";
            ptColor = "#EF4444";
          }
        }

        const dateStr = pt.date || `Ngày ${pt.day}`;
        const tooltip = `[${series.name}] ${dateStr}\nKQ: ${pt.result} ${unit}\nZ-score: ${z >= 0 ? "+" : ""}${z.toFixed(2)} SD\nTrạng thái: ${
          status === "REJECT" ? `BÁC BỎ (${rules.join(", ")})` : status === "WARN" ? "CẢNH BÁO (1-2s)" : "Đạt chuẩn"
        }`;

        return {
          day: pt.day,
          date: dateStr,
          result: pt.result,
          zScore: z,
          cx,
          cy,
          status,
          violatedRules: rules,
          color: ptColor,
          tooltipText: tooltip,
        };
      });

      const polylinePoints = evalPoints.map((p) => `${p.cx},${p.cy}`).join(" ");

      return {
        id: series.id,
        name: series.name,
        targetMean: mean,
        targetSd: sd,
        color,
        points: evalPoints,
        polylinePoints,
      };
    });
  }
}
