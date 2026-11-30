/**
 * React Component Vẽ Biểu Đồ Levey-Jennings (Pure SVG - Zero Dependency).
 *
 * Sử dụng:
 * ```tsx
 * import { LeveyJenningsChart } from './LeveyJenningsChart';
 *
 * <LeveyJenningsChart
 *   seriesList={seriesData}
 *   analyte="Glucose"
 *   unit="mmol/L"
 * />
 * ```
 */

import React, { useMemo, useState } from "react";
import {
  QCSeries,
  LeveyJenningsCore,
  DEFAULT_DIMENSIONS,
  ChartDimensions,
  EvaluatedPoint,
} from "../core/leveyJenningsCore";

export interface LeveyJenningsChartProps {
  seriesList: QCSeries[];
  analyte?: string;
  unit?: string;
  dimensions?: Partial<ChartDimensions>;
  onPointClick?: (point: EvaluatedPoint, seriesId: string) => void;
}

export const LeveyJenningsChart: React.FC<LeveyJenningsChartProps> = ({
  seriesList,
  analyte = "Xét nghiệm",
  unit = "",
  dimensions,
  onPointClick,
}) => {
  const dims = useMemo(() => ({ ...DEFAULT_DIMENSIONS, ...dimensions }), [dimensions]);
  const [activeTooltip, setActiveTooltip] = useState<{ text: string; x: number; y: number } | null>(null);

  const evaluatedSeries = useMemo(() => {
    return LeveyJenningsCore.evaluateSeriesList(seriesList, dims, unit);
  }, [seriesList, dims, unit]);

  const plotW = dims.width - dims.padLeft - dims.padRight;
  const plotH = dims.height - dims.padTop - dims.padBottom;

  const yP3 = LeveyJenningsCore.yForZ(3, dims);
  const yP2 = LeveyJenningsCore.yForZ(2, dims);
  const yP1 = LeveyJenningsCore.yForZ(1, dims);
  const yMean = LeveyJenningsCore.yForZ(0, dims);
  const yM1 = LeveyJenningsCore.yForZ(-1, dims);
  const yM2 = LeveyJenningsCore.yForZ(-2, dims);
  const yM3 = LeveyJenningsCore.yForZ(-3, dims);

  const sdLines = [
    { z: 3, y: yP3, color: "#EF4444", dash: "4,4", label: "+3SD" },
    { z: 2, y: yP2, color: "#F59E0B", dash: "6,4", label: "+2SD" },
    { z: 1, y: yP1, color: "#9CA3AF", dash: "2,4", label: "+1SD" },
    { z: 0, y: yMean, color: "#0A2540", dash: "", label: "Mean" },
    { z: -1, y: yM1, color: "#9CA3AF", dash: "2,4", label: "-1SD" },
    { z: -2, y: yM2, color: "#F59E0B", dash: "6,4", label: "-2SD" },
    { z: -3, y: yM3, color: "#EF4444", dash: "4,4", label: "-3SD" },
  ];

  return (
    <div style={{ position: "relative", width: "100%", background: "#FFFFFF", borderRadius: 12, padding: "16px", border: "1px solid #E5E7EB", boxSizing: "border-box" }}>
      <div style={{ marginBottom: 12, display: "flex", justifyContent: "space-between", alignItems: "center" }}>
        <div>
          <h4 style={{ margin: 0, color: "#0A2540", fontSize: 16, fontWeight: 700 }}>
            BIỂU ĐỒ NỘI KIỂM LEVEY-JENNINGS: {analyte.toUpperCase()}
          </h4>
          <span style="font-size: 12px; color: #6B7280;">Chuẩn hóa Z-Score (SDI: -4SD đến +4SD) • Đơn vị: {unit}</span>
        </div>
      </div>

      <div style={{ width: "100%", overflowX: "auto" }}>
        <svg
          viewBox={`0 0 ${dims.width} ${dims.height}`}
          style={{ width: "100%", minWidth: 700, height: "auto", display: "block" }}
        >
          {/* Vùng nền màu nhẹ */}
          <rect x={dims.padLeft} y={yP1} width={plotW} height={yM1 - yP1} fill="#F0FDF4" opacity={0.7} />
          <rect x={dims.padLeft} y={yP2} width={plotW} height={yP1 - yP2} fill="#EFF6FF" opacity={0.6} />
          <rect x={dims.padLeft} y={yM1} width={plotW} height={yM2 - yM1} fill="#EFF6FF" opacity={0.6} />
          <rect x={dims.padLeft} y={yP3} width={plotW} height={yP2 - yP3} fill="#FEF3C7" opacity={0.5} />
          <rect x={dims.padLeft} y={yM2} width={plotW} height={yM3 - yM2} fill="#FEF3C7" opacity={0.5} />

          {/* Các đường phân vị SD */}
          {sdLines.map((line) => (
            <g key={line.z}>
              <line
                x1={dims.padLeft}
                y1={line.y}
                x2={dims.width - dims.padRight}
                y2={line.y}
                stroke={line.color}
                strokeWidth={line.z === 0 ? 2 : 1.2}
                strokeDasharray={line.dash}
              />
              <text
                x={dims.padLeft - 8}
                y={line.y + 4}
                textAnchor="end"
                fontSize={11}
                fontWeight={700}
                fill={line.color}
              >
                {line.label}
              </text>
            </g>
          ))}

          {/* Đường gấp khúc cho từng Level */}
          {evaluatedSeries.map((s) => (
            <polyline
              key={s.id}
              fill="none"
              stroke={s.color}
              strokeWidth={2.2}
              points={s.polylinePoints}
              opacity={0.85}
            />
          ))}

          {/* Các điểm đo */}
          {evaluatedSeries.map((s) =>
            s.points.map((pt, pIdx) => {
              const isReject = pt.status === "REJECT";
              const isWarn = pt.status === "WARN";
              const radius = isReject ? 6.5 : isWarn ? 5.5 : 4.5;

              return (
                <circle
                  key={`${s.id}-${pIdx}`}
                  cx={pt.cx}
                  cy={pt.cy}
                  r={radius}
                  fill={pt.color}
                  stroke="#1F2937"
                  strokeWidth={isReject || isWarn ? 1.5 : 0.8}
                  style={{ cursor: "pointer", transition: "transform 0.1s" }}
                  onMouseEnter={() => setActiveTooltip({ text: pt.tooltipText, x: pt.cx, y: pt.cy })}
                  onMouseLeave={() => setActiveTooltip(null)}
                  onClick={() => onPointClick && onPointClick(pt, s.id)}
                >
                  <title>{pt.tooltipText}</title>
                </circle>
              );
            })
          )}
        </svg>
      </div>

      {/* Chú giải */}
      <div style={{ display: "flex", gap: 16, flexWrap: "wrap", justifyContent: "center", marginTop: 12, fontSize: 12, fontWeight: 600 }}>
        {evaluatedSeries.map((s) => (
          <div key={s.id} style={{ display: "flex", alignItems: "center", gap: 6 }}>
            <span style={{ width: 12, height: 12, borderRadius: "50%", background: s.color, display: "inline-block" }} />
            <span>{s.name} (Mean: {s.targetMean} {unit})</span>
          </div>
        ))}
        <div style={{ display: "flex", alignItems: "center", gap: 6 }}>
          <span style={{ width: 12, height: 12, borderRadius: "50%", background: "#F59E0B", display: "inline-block" }} />
          <span>Cảnh báo 1-2s</span>
        </div>
        <div style={{ display: "flex", alignItems: "center", gap: 6 }}>
          <span style={{ width: 12, height: 12, borderRadius: 2, background: "#EF4444", display: "inline-block" }} />
          <span>Vi phạm Bác bỏ (Reject)</span>
        </div>
      </div>
    </div>
  );
};
