/**
 * Angular Standalone Component Vẽ Biểu Đồ Levey-Jennings (Pure SVG - Zero Dependency).
 * Tác giả: CN. Nguyễn Phúc Duy (https://npduylab.com)
 * Dự án: https://github.com/npduylab/vn-lab-qc
 */

import { Component, Input, Output, EventEmitter, OnChanges, SimpleChanges } from '@angular/core';
import { CommonModule } from '@angular/common';
import {
  QCSeries,
  LeveyJenningsCore,
  DEFAULT_DIMENSIONS,
  ChartDimensions,
  EvaluatedSeries,
  EvaluatedPoint,
} from '../core/leveyJenningsCore';

@Component({
  selector: 'app-levey-jennings-chart',
  standalone: true,
  imports: [CommonModule],
  template: `
    <div class="lj-chart-wrapper">
      <div class="lj-header">
        <h4 class="lj-title">BIỂU ĐỒ NỘI KIỂM LEVEY-JENNINGS: {{ analyte.toUpperCase() }}</h4>
        <span class="lj-subtitle">Chuẩn hóa Z-Score (SDI: -4SD đến +4SD) • Đơn vị: {{ unit }}</span>
      </div>

      <div class="lj-svg-container">
        <svg [attr.viewBox]="'0 0 ' + dims.width + ' ' + dims.height" class="lj-svg">
          <!-- Vùng phân vị màu nền -->
          <rect [attr.x]="dims.padLeft" [attr.y]="yP1" [attr.width]="plotW" [attr.height]="yM1 - yP1" fill="#F0FDF4" opacity="0.7" />
          <rect [attr.x]="dims.padLeft" [attr.y]="yP2" [attr.width]="plotW" [attr.height]="yP1 - yP2" fill="#EFF6FF" opacity="0.6" />
          <rect [attr.x]="dims.padLeft" [attr.y]="yM1" [attr.width]="plotW" [attr.height]="yM2 - yM1" fill="#EFF6FF" opacity="0.6" />
          <rect [attr.x]="dims.padLeft" [attr.y]="yP3" [attr.width]="plotW" [attr.height]="yP2 - yP3" fill="#FEF3C7" opacity="0.5" />
          <rect [attr.x]="dims.padLeft" [attr.y]="yM2" [attr.width]="plotW" [attr.height]="yM3 - yM2" fill="#FEF3C7" opacity="0.5" />

          <!-- Các đường phân vị SD -->
          <g *ngFor="let line of sdLines">
            <line
              [attr.x1]="dims.padLeft"
              [attr.y1]="line.y"
              [attr.x2]="dims.width - dims.padRight"
              [attr.y2]="line.y"
              [attr.stroke]="line.color"
              [attr.stroke-width]="line.z === 0 ? 2 : 1.2"
              [attr.stroke-dasharray]="line.dash"
            />
            <text
              [attr.x]="dims.padLeft - 8"
              [attr.y]="line.y + 4"
              text-anchor="end"
              font-size="11"
              font-weight="700"
              [attr.fill]="line.color"
            >
              {{ line.label }}
            </text>
          </g>

          <!-- Đường nối chuỗi QC -->
          <polyline
            *ngFor="let s of evaluatedSeries"
            fill="none"
            [attr.stroke]="s.color"
            stroke-width="2.2"
            [attr.points]="s.polylinePoints"
            opacity="0.85"
          />

          <!-- Các điểm đo -->
          <ng-container *ngFor="let s of evaluatedSeries">
            <circle
              *ngFor="let pt of s.points"
              [attr.cx]="pt.cx"
              [attr.cy]="pt.cy"
              [attr.r]="pt.status === 'REJECT' ? 6.5 : (pt.status === 'WARN' ? 5.5 : 4.5)"
              [attr.fill]="pt.color"
              stroke="#1F2937"
              [attr.stroke-width]="pt.status === 'PASS' ? 0.8 : 1.5"
              class="lj-point"
              (click)="onPointClick(pt, s.id)"
            >
              <title>{{ pt.tooltipText }}</title>
            </circle>
          </ng-container>
        </svg>
      </div>

      <!-- Chú giải (Legend) -->
      <div class="lj-legend">
        <div *ngFor="let s of evaluatedSeries" class="lj-legend-item">
          <span class="lj-dot" [style.background]="s.color"></span>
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
  `,
  styles: [`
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
  `]
})
export class LeveyJenningsChartComponent implements OnChanges {
  @Input() seriesList: QCSeries[] = [];
  @Input() analyte: string = 'Xét nghiệm';
  @Input() unit: string = '';
  @Input() dimensions: Partial<ChartDimensions> = {};

  @Output() pointClick = new EventEmitter<{ point: EvaluatedPoint; seriesId: string }>();

  public dims: ChartDimensions = DEFAULT_DIMENSIONS;
  public evaluatedSeries: EvaluatedSeries[] = [];
  public plotW: number = 0;
  public plotH: number = 0;

  public yP3 = 0;
  public yP2 = 0;
  public yP1 = 0;
  public yMean = 0;
  public yM1 = 0;
  public yM2 = 0;
  public yM3 = 0;

  public sdLines: Array<{ z: number; y: number; color: string; dash: string; label: string }> = [];

  ngOnChanges(changes: SimpleChanges): void {
    this.dims = { ...DEFAULT_DIMENSIONS, ...this.dimensions };
    this.plotW = this.dims.width - this.dims.padLeft - this.dims.padRight;
    this.plotH = this.dims.height - this.dims.padTop - this.dims.padBottom;

    this.yP3 = LeveyJenningsCore.yForZ(3, this.dims);
    this.yP2 = LeveyJenningsCore.yForZ(2, this.dims);
    this.yP1 = LeveyJenningsCore.yForZ(1, this.dims);
    this.yMean = LeveyJenningsCore.yForZ(0, this.dims);
    this.yM1 = LeveyJenningsCore.yForZ(-1, this.dims);
    this.yM2 = LeveyJenningsCore.yForZ(-2, this.dims);
    this.yM3 = LeveyJenningsCore.yForZ(-3, this.dims);

    this.sdLines = [
      { z: 3, y: this.yP3, color: '#EF4444', dash: '4,4', label: '+3SD' },
      { z: 2, y: this.yP2, color: '#F59E0B', dash: '6,4', label: '+2SD' },
      { z: 1, y: this.yP1, color: '#9CA3AF', dash: '2,4', label: '+1SD' },
      { z: 0, y: this.yMean, color: '#0A2540', dash: '', label: 'Mean' },
      { z: -1, y: this.yM1, color: '#9CA3AF', dash: '2,4', label: '-1SD' },
      { z: -2, y: this.yM2, color: '#F59E0B', dash: '6,4', label: '-2SD' },
      { z: -3, y: this.yM3, color: '#EF4444', dash: '4,4', label: '-3SD' },
    ];

    this.evaluatedSeries = LeveyJenningsCore.evaluateSeriesList(this.seriesList, this.dims, this.unit);
  }

  onPointClick(point: EvaluatedPoint, seriesId: string): void {
    this.pointClick.emit({ point, seriesId });
  }
}
