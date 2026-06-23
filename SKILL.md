---
name: biomechanics-report
description: "Generate comprehensive, image-rich biomechanics assessment reports for athletes combining force plate data and video joint kinematics. Produces self-contained HTML+PDF with SSP-branded styling, 100+ embedded charts, and 16-week periodized training programs."
version: 1.0.0
author: Hermes Agent
license: MIT
platforms: [windows, linux, macos]
metadata:
  hermes:
    tags: [biomechanics, force-plate, video-analysis, pose-estimation, report, pdf, performance]
    related_skills: [biomechanics-yolo, claude-design]
---

# Biomechanics Performance Report Generator

Generate comprehensive, publication-quality biomechanics assessment reports for athletes. Combines force plate test data and video joint kinematics into a single, image-rich, self-contained HTML+PDF report with SSP brand styling.

## When to Use

Use this skill when:
- An athlete has force plate test PDFs (CMJ, SJ, DJ, Drop Landing, ISO) and/or video recordings
- You need a complete performance assessment with actionable training recommendations
- The report must be professional, image-rich, and ready for distribution
- You want 100+ annotated charts embedded in a single self-contained file

## Prerequisites

```bash
pip install pymupdf ultralytics mediapipe opencv-python numpy pillow scipy matplotlib markdown
```

Also required:
- ffmpeg (in PATH)
- Microsoft Edge (for PDF export) or Chrome
- C:\Windows\Fonts\msyh.ttc (or simhei.ttf) for Chinese text rendering

## Standard Report Structure (8 Chapters)

Every report must follow this exact structure:

1. **运动员档案** (~300 words) — athlete profile, training status, injury history context
2. **力板测试深度分析** (~3000 words) — CMJ/SJ/DJ/DL/ISO per-test analysis with annotated charts
3. **视频动作序列关键观察** (~6000 words) — per-video frame-by-frame analysis, joint kinematics
4. **跳跃力专项诊断** (~2000 words) — F-V profile, power analysis, deficit ranking
5. **防伤与负荷管理** (~1500 words) — risk assessment, symmetry scoring, training zones
6. **16周训练方案** (~5000 words) — DUP periodized daily workout plans
7. **营养与补剂策略** (~1000 words)
8. **参考文献** (~500 words, 15-22 citations)

**Title format**: Simply `体能报告` — no subtitle, no "铁牛运动表现·科学与实战的桥梁"

**Footer**: Only `2026 SteelBull Sport Performance (铁牛运动表现)` — no agent credits, no tool list

## Report Tone and Language Rules (CRITICAL)

- **Language**: Chinese with English technical terms in parentheses
- **Tone**: Performance-focused, NOT rehabilitation. The athlete is healthy and training normally.
  - ✅ "体能发展" / "训练阶段" / "性能目标" / "跳跃力提升"
  - ❌ "康复" / "术后" / "恢复里程碑" / "保护期"
- **Injury context**: Frame as "MCL损伤史" (history only) with focus on prevention, not recovery
- **Every finding** must reference specific numerical data from the force plate or video analysis
- **Every chart** must have a descriptive caption (2-3 sentences)
- **Callout boxes**: red=critical finding, orange=warning, green=positive, yellow=note

## Force Plate Chart Annotation Standards

For each of the 5 force plate tests, generate annotated charts with these layers:

### DL (Drop Landing) Chart — 7 annotation layers:
1. ACL risk threshold line (horizontal dashed red at 400% BW)
2. Peak force callout with multiplier (e.g., "602% BW = 健康运动员 1.7×")
3. Impact RFD annotation ("88,776 N/s — 力在0.05s内加载")
4. TTS callout with norm comparison
5. Risk calculation box (bottom-right): "ACL风险综合评分: X/75"
6. Phase labels: impact (12%) vs stabilization (88%)
7. L|R asymmetry note

### DJ (Drop Jump) Chart — 5 layers:
1. Spring correlation explanation box (r value + normal range)
2. Contact time zone with optimal target shade
3. Energy dissipation chain flow diagram
4. Phase breakdown: braking vs propulsive %
5. Peak braking power callout

### ISO Chart — 4 layers:
1. RFD multi-window comparison table (0-50/100/150/200/250ms)
2. Mechanism explanation: "RFD衰退 > Fmax衰退 = Type II纤维优先萎缩"
3. Force output at 50ms interval markers
4. Basketball movement mapping table

### CMJ Chart — 4 layers:
1. Phase markers with color-coded shading (unweighting/braking/propulsive)
2. SSC efficiency callout (Impulse Ratio)
3. Asymmetry alert (Braking RFD L|R difference)
4. Landing warning note

### SJ Chart — 4 layers:
1. Power drop annotation (% vs personal best)
2. "Relative force paradox" green box
3. Impulse deficiency callouts
4. Takeoff velocity comparison

## Video Joint Angle Chart Standards

For each video, generate 5 chart types per video + 6 deep analysis charts:

### Basic (25 charts total, 5 per video):
1. `video{N}_knee_angles.png` — L/R knee time series with flexion/extension shaded zones, peak markers, ROM+mean annotations
2. `video{N}_hip_angles.png` — L/R hip time series
3. `video{N}_lower_body.png` — 4-line composite (L/R knee + L/R hip)
4. `video{N}_knee_asymmetry.png` — L-R difference with ±15° threshold line
5. `video{N}_hip_asymmetry.png` — L-R difference with ±15° threshold line

### Deep Analysis (32 charts total):
6. `deep_action_video{N}.png` — 12-frame horizontal action sequence strip
7. `deep_velocity_video{N}.png` — 4-panel angular velocity charts
8. `deep_loading_video{N}.png` — loading asymmetry timeline
9. `deep_jerk_video{N}.png` — movement smoothness analysis
10. `deep_energy_video{N}.png` — kinetic energy proxy chart
11. `deep_table_video{N}.png` — per-frame joint angle table

### Cross-video Summary (6 charts):
12. `summary_knee_rom_bars.png` — knee ROM bar chart
13. `summary_hip_rom_bars.png` — hip ROM bar chart
14. `summary_asymmetry_heatmap.png` — asymmetry heatmap
15. `summary_rom_consistency.png` — ROM consistency scatter
16. `deep_cross_comparison.png` — 6-panel cross-video comparison
17. `deep_movement_signature.png` — 6-axis radar chart

## Performance Analysis Chart Standards (12 charts)

1. `perf_vertical_jump_roadmap.png` — current vs target vs elite
2. `perf_power_profile.png` — power output with normative zones
3. `perf_rfd_recovery_curve.png` — RFD recovery projection
4. `perf_asymmetry_heatmap_detailed.png` — 5 tests × all metrics
5. `perf_landing_risk_timeline.png` — 16-week improvement projection
6. `perf_force_velocity_optimization.png` — F-V profile with training zones
7. `perf_ssc_quality_index.png` — composite SSC score radar
8. `perf_strength_deficit_analysis.png` — limiting factor analysis
9. `perf_basketball_position_benchmark.png` — positional norm comparison
10. `perf_training_readiness_score.png` — 8-dimension readiness radar
11. `perf_eccentric_concentric_ratio.png` — E/C ratio analysis
12. `perf_jump_strategy_matrix.png` — jump strategy classification

## Video Frame Annotation Standards

For each frame, add:
1. Header bar (dark SSP background, white text): "🏀 篮球运动员 An · 视频N · t=X.Xs"
2. Joint angle callouts on visible joints (colored arcs + degree labels)
3. Biomechanics analysis panel (bottom-right): 4 joint values + L-R difference + phase label
4. Specific per-frame annotations (deep flexion marker, ACL risk circle on landing frame)

## SSP Brand Colors

| Element | Color | Hex |
|---------|-------|-----|
| Dark teal (headings, table headers) | #204040 |
| Green accent (borders, callouts, left side joints) | #a0c040 |
| Gold (subtle accents) | #c0c060 |
| Red (critical findings) | #cc3333 / #ff3333 |
| Orange (warnings) | #cc8833 |
| Green (positive findings) | #33aa33 |

## HTML/Python Requirements

- Single self-contained HTML file
- ALL images base64-embedded (zero external dependencies)
- @media print CSS for A4 PDF export
- Page breaks before major sections (h2)
- Tables with dark teal headers (#204040)
- Color-coded callout boxes (note-red, note-orange, note-green, note-yellow)
- Font: 'Segoe UI','Microsoft YaHei','PingFang SC',sans-serif
- Chart captions in italic below each image

## PDF Export Method

```python
edge = r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe'
if not os.path.exists(edge):
    edge = r'C:\Program Files\Microsoft\Edge\Application\msedge.exe'
subprocess.run([edge, '--headless=new', '--disable-gpu', '--no-pdf-header-footer',
    '--print-to-pdf=' + pdf_path, 'file:///C:/...html'], capture_output=True, timeout=120)
```

## 16-Week Training Program Framework

Always use Daily Undulating Periodization (DUP) with 4 phases:

| Phase | Weeks | Focus | Frequency |
|-------|-------|-------|-----------|
| 1. 基础建设 | 1-4 | Movement quality, eccentric control, landing mechanics | 5x/week |
| 2. 力量发展 | 5-8 | Max strength, RFD, address asymmetries | 5x/week |
| 3. 爆发力与反应 | 9-12 | SSC efficiency, power, COD | 4x/week |
| 4. 专项整合 | 13-16 | Sport-specific conditioning, return-to-play | 4x/week + game |

Each daily workout must specify: exercise name, sets×reps, load/RPE, tempo, rest interval, and notes.

## Workflow

1. Extract force plate data from PDFs using pymupdf
2. Run video analysis using biomechanics-yolo skill (`analyze.py --mode full --yolo-model yolov8s.pt --conf 0.4 --fps 10`)
3. Generate all annotated force plate charts (PIL + matplotlib)
4. Generate all video joint angle charts (matplotlib from analysis JSONs)
5. Generate frame annotations (PIL with CJK font)
6. Build self-contained HTML with base64-embedded images
7. Export PDF via Edge headless
8. Verify: check 8 chapters, 100+ images, correct title, clean footer

## Pitfalls

- **Never use rehabilitation language.** The athlete is healthy. Frame as performance + injury prevention.
- **Title must be ONLY "体能报告".** No subtitles, no branding lines, no version numbers.
- **Footer must NOT include agent credits.** Only "2026 SteelBull Sport Performance (铁牛运动表现)"
- **WeasyPrint fails on Windows** (needs GTK). Always use Edge headless for PDF export.
- **CJK font required**: C:\Windows\Fonts\msyh.ttc — verify it exists before chart generation.
- **Chart DPI**: minimum 150 for crisp rendering in PDF.
- **HTML will be 30-80MB** with all base64 images — this is expected and correct.
- **Video analysis takes 3-8 minutes per video** at 10fps. Run in parallel using delegate_task.
- **Force plate PDFs are compressed streams** — must use pymupdf `page.get_text()` not raw file read.
- **Check chart count before final assembly** — should be 25 basic + 32 deep + 12 performance + 5 force plate annotated + 4 cross-video summary + 6 annotated frames = 84+ minimum.
