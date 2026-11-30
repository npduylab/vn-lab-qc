<!--
  Vue 3 Single File Component (SFC) Vẽ Biểu Đồ Levey-Jennings (Pure SVG - Zero Dependency).
  Tác giả: CN. Nguyễn Phúc Duy (https://npduylab.com)
  Dự án: https://github.com/npduylab/vn-lab-qc
-->

<template>
  <div class="lj-chart-wrapper">
    <div class="lj-header">
      <h4 class="lj-title">BIỂU ĐỒ NỘI KIỂM LEVEY-JENNINGS: {{ analyte.toUpperCase() }}</h4>
      <span class="lj-subtitle">Chuẩn hóa Z-Score (SDI: -4SD đến +4SD) • Đơn vị: {{ unit }}</span>
    </div>

    <div class="lj-svg-container">
      <svg :viewBox="`0 0 ${dims.width} ${dims.height}`" class="lj-svg">
        <!-- Vùng phân vị màu nền -->
        <rect :x="dims.padLeft" :y="yP1" :width="plotW" :height="yM1 - yP1" fill="#F0FDF4" opacity="0.7" />
        <rect :x="dims.padLeft" :y="yP2" :width="plotW" :height="yP1 - yP2" fill="#EFF6FF" opacity="0.6" />
        <rect :x="dims.padLeft" :y="yM1" :width="plotW" :height="yM2 - yM1" fill="#EFF6FF" opacity="0.6" />
        <rect :x="dims.padLeft" :y="yP3" :width="plotW" :height="yP2 - yP3" fill="#FEF3C7" opacity="0.5" />
        <rect :x="dims.padLeft" :y="yM2" :width="plotW" :height="yM3 - yM2" fill="#FEF3C7" opacity="0.5" />

        <!-- Các đường phân vị SD -->
        <g v-for="line in sdLines" :key="line.z">
          <line
            :x1="dims.padLeft"
            :y1="line.y"
            :x2="dims.width - dims.padRight"
            :y2="line.y"
            :stroke="line.color"
            :stroke-width="line.z === 0 ? 2 : 1.2"
            :stroke-dasharray="line.dash"
          />
          <text
            :x="dims.padLeft - 8"
            :y="line.y + 4"
            text-anchor="end"
            font-size="11"
            font-weight="700"
            :fill="line.color"
          >
            {{ line.label }}
          </text>
        </g>

        <!-- Đường nối chuỗi QC -->
        <polyline
          v-for="s in evaluatedSeries"
          :key="s.id"
          fill="none"
          :stroke="s.color"
          stroke-width="2.2"
          :points="s.polylinePoints"
          opacity="0.85"
        />

        <!-- Các điểm đo -->
        <g v-for="s in evaluatedSeries" :key="`pts-${s.id}`">
          <circle
            v-for="(pt, pIdx) in s.points"
            :key="`${s.id}-${pIdx}`"
            :cx="pt.cx"
            :cy="pt.cy"
            :r="pt.status === 'REJECT' ? 6.5 : (pt.status === 'WARN' ? 5.5 : 4.5)"
            :fill="pt.color"
            stroke="#1F2937"
            :stroke-width="pt.status === 'PASS' ? 0.8 : 1.5"
            class="lj-point"
            @click="$emit('point-click', pt, s.id)"
          >
            <title>{{ pt.tooltipText }}</title>
          </circle>
        </g>
      </svg>
    </div>

    <!-- Chú giải (Legend) -->
    <div class="lj-legend">
      <div v-for="s in evaluatedSeries" :key="`leg-${s.id}`" class="lj-legend-item">
        <span class="lj-dot" :style="{ background: s.color }"></span>
        <span>{{ s.name }} (Mean: {{ s.targetMean }} {{ unit }})</span>
      </div>
      <div class="lj-legend-item">
        <span class="lj-dot" style="background: #F59E0B;"></span>
        <span>Cảnh báo 1-2s</span>
      </div>
      <div class="lj-legend-item">
        <span class="lj-dot" style="background: #EF4444; border-radius: 2px;"></span>
        <span>Vi phạm Bác bỏ (Reject)</span>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { computed } from "vue";
import {
  QCSeries,
  LeveyJenningsCore,
  DEFAULT_DIMENSIONS,
  ChartDimensions,
  EvaluatedPoint,
} from "../core/leveyJenningsCore";

const props = withDefaults(
  defineProps<{
    seriesList: QCSeries[];
    analyte?: string;
    unit?: string;
    dimensions?: Partial<ChartDimensions>;
  }>(),
  {
    analyte: "Xét nghiệm",
    unit: "",
  }
);

defineEmits<{
  (e: "point-click", point: EvaluatedPoint, seriesId: string): void;
}>();

const dims = computed(() => ({ ...DEFAULT_DIMENSIONS, ...props.dimensions }));

const evaluatedSeries = computed(() => {
  return LeveyJenningsCore.evaluateSeriesList(props.seriesList, dims.value, props.unit);
});

const plotW = computed(() => dims.value.width - dims.value.padLeft - dims.value.padRight);
const yP3 = computed(() => LeveyJenningsCore.yForZ(3, dims.value));
const yP2 = computed(() => LeveyJenningsCore.yForZ(2, dims.value));
const yP1 = computed(() => LeveyJenningsCore.yForZ(1, dims.value));
const yMean = computed(() => LeveyJenningsCore.yForZ(0, dims.value));
const yM1 = computed(() => LeveyJenningsCore.yForZ(-1, dims.value));
const yM2 = computed(() => LeveyJenningsCore.yForZ(-2, dims.value));
const yM3 = computed(() => LeveyJenningsCore.yForZ(-3, dims.value));

const sdLines = computed(() => [
  { z: 3, y: yP3.value, color: "#EF4444", dash: "4,4", label: "+3SD" },
  { z: 2, y: yP2.value, color: "#F59E0B", dash: "6,4", label: "+2SD" },
  { z: 1, y: yP1.value, color: "#9CA3AF", dash: "2,4", label: "+1SD" },
  { z: 0, y: yMean.value, color: "#0A2540", dash: "", label: "Mean" },
  { z: -1, y: yM1.value, color: "#9CA3AF", dash: "2,4", label: "-1SD" },
  { z: -2, y: yM2.value, color: "#F59E0B", dash: "6,4", label: "-2SD" },
  { z: -3, y: yM3.value, color: "#EF4444", dash: "4,4", label: "-3SD" },
]);
</script>

<style scoped>
.lj-chart-wrapper {
  background: #ffffff;
  border-radius: 12px;
  padding: 16px;
  border: 1px solid #e5e7eb;
  width: 100%;
  box-sizing: border-box;
}
.lj-header { margin-bottom: 12px; }
.lj-title { margin: 0; color: #0a2540; font-size: 16px; font-weight: 700; }
.lj-subtitle { font-size: 12px; color: #6b7280; }
.lj-svg-container { width: 100%; overflow-x: auto; }
.lj-svg { width: 100%; min-width: 700px; height: auto; display: block; }
.lj-point { cursor: pointer; transition: transform 0.1s ease; }
.lj-legend {
  display: flex;
  gap: 16px;
  flex-wrap: wrap;
  justify-content: center;
  margin-top: 12px;
  font-size: 12px;
  font-weight: 600;
}
.lj-legend-item { display: flex; align-items: center; gap: 6px; }
.lj-dot { width: 12px; height: 12px; border-radius: 50%; display: inline-block; }
</style>
