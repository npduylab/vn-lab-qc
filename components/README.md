# VN-Lab-QC — Web Components (Pure SVG, Zero-Dependency)

Thư mục này chứa bộ thư viện UI Component vẽ biểu đồ **Levey-Jennings** chuẩn Y khoa quốc tế (CLSI C24-Ed4, Westgard Multi-rules, Six Sigma) dành cho 3 framework phổ biến nhất hiện nay:
- ⚛️ **React** (`LeveyJenningsChart.tsx`)
- 🟢 **Vue 3** (`LeveyJenningsChart.vue`)
- 🔴 **Angular 16+** (`levey-jennings-chart.component.ts`)

---

## 🌟 Đặc điểm kỹ thuật nổi bật

1. **Pure SVG — Zero External Dependencies:**
   - Không phụ thuộc vào bất kỳ thư viện vẽ biểu đồ nặng nề nào (như Chart.js, D3.js, Highcharts, ApexCharts).
   - Nhẹ chỉ vài kilobyte, render tức thì với hiệu năng tối đa 60 FPS.
   - Vector sắc nét 100% trên mọi độ phân giải màn hình (Retina, 4K, Mobile, Tablet).
2. **Chuẩn hóa Z-Score & Phân loại Westgard tự động:**
   - Hỗ trợ linh hoạt từ **1 đến 3 mức nồng độ QC** (Sinh hóa thường dùng 2 mức, Huyết học CBC dùng 3 mức).
   - Tự động chia các dải kiểm soát: **Mean (xanh lá)**, **±1SD (vàng nhạt)**, **±2SD (cam cảnh báo)**, **±3SD (đỏ vi phạm)**.
   - Điểm vi phạm quy tắc Westgard được đánh dấu nổi bật (viền đỏ, tâm chấm) kèm tooltip hiển thị mã quy tắc (`1-3s`, `2-2s`, `R-4s`, `4-1s`, `10x`, `2of3-2s`, `3-1s`, `9x`).
3. **Tương tác trực quan:**
   - Hover chuột hoặc chạm tay hiển thị chi tiết: Ngày, Kết quả thực tế, Z-score, Quy tắc vi phạm, Hành động CAPA khắc phục.
   - Hỗ trợ click vào điểm để phát sự kiện ra component cha (`onPointClick`).

---

## 📁 Cấu trúc thư mục

```
components/
├── core/
│   └── leveyJenningsCore.ts            # Lõi thuật toán tính toán hình học SVG, chia dải SD, định dạng Z-score
├── react/
│   └── LeveyJenningsChart.tsx          # Component React (TypeScript / TSX)
├── vue/
│   └── LeveyJenningsChart.vue          # Component Vue 3 Single File Component (<script setup lang="ts">)
├── angular/
│   └── levey-jennings-chart.component.ts # Standalone Component Angular 16+ (TypeScript)
└── README.md                           # Tài liệu hướng dẫn sử dụng này
```

---

## ⚛️ 1. Hướng dẫn tích hợp React

### Cài đặt / Sao chép
Copy 2 file:
- `components/core/leveyJenningsCore.ts`
- `components/react/LeveyJenningsChart.tsx`
vào thư mục dự án của bạn (ví dụ: `src/components/qc/`).

### Ví dụ sử dụng:

```tsx
import React from 'react';
import { LeveyJenningsChart, QCDataPoint, QCLevelConfig } from './components/qc/LeveyJenningsChart';

export default function QCPage() {
  // Cấu hình mức QC (Sinh hóa 2 mức hoặc CBC 3 mức)
  const levels: QCLevelConfig[] = [
    { key: 'l1', name: 'Mức 1 - Bình thường', mean: 5.50, sd: 0.12, color: '#004AAD' },
    { key: 'l2', name: 'Mức 2 - Bệnh lý', mean: 14.20, sd: 0.30, color: '#D97706' },
  ];

  // Dữ liệu 30 ngày nội kiểm
  const data: QCDataPoint[] = [
    { day: 1, date: '2026-11-01', l1: 5.54, l2: 14.15 },
    { day: 2, date: '2026-11-02', l1: 5.46, l2: 14.32 },
    { day: 6, date: '2026-11-06', l1: 5.78, l2: 14.42, violation: '1-2s (Cảnh báo)' },
    { day: 10, date: '2026-11-10', l1: 5.92, l2: 14.35, violation: '1-3s (Vi phạm từ chối)' },
    // ... các ngày tiếp theo
  ];

  return (
    <div style={{ maxWidth: '1000px', margin: '0 auto', padding: '20px' }}>
      <h2>Biểu đồ Levey-Jennings Glucose (2 Mức)</h2>
      <LeveyJenningsChart
        title="Nội kiểm Glucose Sinh hóa Tháng 11/2026"
        data={data}
        levels={levels}
        unit="mmol/L"
        onPointClick={(point, level) => {
          console.log(`Đã chọn ngày ${point.day}, mức ${level.name}:`, point);
        }}
      />
    </div>
  );
}
```

---

## 🟢 2. Hướng dẫn tích hợp Vue 3

### Cài đặt / Sao chép
Copy 2 file:
- `components/core/leveyJenningsCore.ts`
- `components/vue/LeveyJenningsChart.vue`
vào thư mục dự án Vue (ví dụ: `src/components/qc/`).

### Ví dụ sử dụng:

```vue
<template>
  <div class="qc-container">
    <h2>Nội kiểm Huyết học CBC HGB (3 Mức)</h2>
    <LeveyJenningsChart
      title="Biểu đồ Levey-Jennings HGB (Sysmex XN)"
      :data="qcData"
      :levels="qcLevels"
      unit="g/dL"
      @point-click="handlePointClick"
    />
  </div>
</template>

<script setup lang="ts">
import { ref } from 'vue';
import LeveyJenningsChart from './components/qc/LeveyJenningsChart.vue';
import type { QCDataPoint, QCLevelConfig } from './components/qc/LeveyJenningsChart.vue';

const qcLevels = ref<QCLevelConfig[]>([
  { key: 'l1', name: 'Mức 1 (Low)', mean: 8.2, sd: 0.18, color: '#004AAD' },
  { key: 'l2', name: 'Mức 2 (Normal)', mean: 13.5, sd: 0.25, color: '#0D9488' },
  { key: 'l3', name: 'Mức 3 (High)', mean: 18.0, sd: 0.35, color: '#D97706' },
]);

const qcData = ref<QCDataPoint[]>([
  { day: 1, date: '2026-11-01', l1: 8.22, l2: 13.48, l3: 17.95 },
  { day: 2, date: '2026-11-02', l1: 8.18, l2: 13.55, l3: 18.05 },
  // ...
]);

function handlePointClick(payload: { point: QCDataPoint; level: QCLevelConfig }) {
  alert(`Ngày ${payload.point.day}: ${payload.level.name} = ${payload.point[payload.level.key]}`);
}
</script>
```

---

## 🔴 3. Hướng dẫn tích hợp Angular (16+)

### Cài đặt / Sao chép
Copy 2 file:
- `components/core/leveyJenningsCore.ts`
- `components/angular/levey-jennings-chart.component.ts`
vào dự án Angular của bạn (ví dụ: `src/app/components/levey-jennings-chart/`).

### Ví dụ sử dụng:

Trong Component cha (Standalone):

```typescript
import { Component } from '@angular/core';
import { CommonModule } from '@angular/common';
import { 
  LeveyJenningsChartComponent, 
  QCDataPoint, 
  QCLevelConfig 
} from './components/levey-jennings-chart/levey-jennings-chart.component';

@Component({
  selector: 'app-qc-dashboard',
  standalone: true,
  imports: [CommonModule, LeveyJenningsChartComponent],
  template: `
    <div style="padding: 24px;">
      <app-levey-jennings-chart
        [title]="'Nội kiểm Cholesterol Sinh hóa'"
        [data]="qcData"
        [levels]="qcLevels"
        [unit]="'mmol/L'"
        (pointClick)="onSelectPoint($event)"
      ></app-levey-jennings-chart>
    </div>
  `
})
export class QCDashboardComponent {
  qcLevels: QCLevelConfig[] = [
    { key: 'l1', name: 'Level 1 (Bình thường)', mean: 4.80, sd: 0.10, color: '#004AAD' },
    { key: 'l2', name: 'Level 2 (Bệnh lý)', mean: 7.20, sd: 0.16, color: '#D97706' },
  ];

  qcData: QCDataPoint[] = [
    { day: 1, date: '2026-11-01', l1: 4.82, l2: 7.15 },
    { day: 2, date: '2026-11-02', l1: 4.79, l2: 7.25 },
  ];

  onSelectPoint(event: { point: QCDataPoint; level: QCLevelConfig }) {
    console.log('Selected Point:', event);
  }
}
```

---

## 📊 Bảng đối chiếu Props / Inputs

| Thuộc tính (Prop/Input) | Kiểu dữ liệu | Mặc định | Ý nghĩa |
| :--- | :--- | :--- | :--- |
| `title` | `string` | `""` | Tiêu đề hiển thị phía trên biểu đồ |
| `data` | `QCDataPoint[]` | `[]` | Mảng dữ liệu kết quả QC (gồm `day`, `date`, `l1`, `l2`, `l3`, `violation`, `capa`) |
| `levels` | `QCLevelConfig[]` | *(Bắt buộc)* | Mảng cấu hình mức QC (gồm `key`, `name`, `mean`, `sd`, `color`) |
| `unit` | `string` | `""` | Đơn vị đo lường xét nghiệm (ví dụ: `mmol/L`, `g/dL`, `U/L`) |
| `width` | `number` | `900` | Chiều rộng chuẩn của khung vẽ SVG viewBox |
| `height` | `number` | `420` | Chiều cao chuẩn của khung vẽ SVG viewBox |
| `pointClick` | `Event / Callback` | `undefined` | Sự kiện phát ra khi người dùng click vào một điểm trên đồ thị |

---

## 📄 Bản quyền & Đóng góp
- **Giấy phép:** MIT License (Tự do tích hợp vào hệ thống LIS thương mại hoặc nội bộ).
- **Tác giả khởi xướng:** CN. Nguyễn Phúc Duy ([NPDuyLab](https://npduylab.com)).
- Chào đón mọi đóng góp pull request tại [https://github.com/npduylab/vn-lab-qc](https://github.com/npduylab/vn-lab-qc).
