# 图表标注规范

## 总则
- 所有图表使用 SSP 品牌色板: #204040 / #a0c040 / #c0c060
- 中文字体: 微软雅黑 (C:\Windows\Fonts\msyh.ttc)
- DPI: 150 最低
- 格式: PNG, tight_layout, bbox_inches='tight'

## 力板图标注层数

| 测试 | 层数 | 关键标注 |
|------|------|---------|
| DL | 7 | 400%BW风险线、峰值力倍数、RFD、TTS、风险评分、阶段标记、不对称 |
| DJ | 5 | 弹簧相关值+正常范围、触地时间+目标区、能量耗散链、阶段占比、制动功率 |
| ISO | 4 | RFD多窗口对比表、机制说明、50ms力输出标记、篮球动作映射 |
| CMJ | 4 | 三阶段色块、SSC效率、不对称警报、落地警告 |
| SJ | 4 | 功率下降%、相对力悖论绿框、冲量缺失、起跳速度对比 |

## 视频时序图

每个视频生成 5 张基础图:
1. `video{N}_knee_angles.png` — 膝角度时序，含屈曲/伸展色区、峰值标记、ROM+均值
2. `video{N}_hip_angles.png` — 髋角度时序
3. `video{N}_lower_body.png` — 4线复合图
4. `video{N}_knee_asymmetry.png` — 膝不对称 ±15° 阈值线
5. `video{N}_hip_asymmetry.png` — 髋不对称 ±15° 阈值线

每个视频生成 6 张深度图:
6-11: 动作序列条 / 角速度 / 负荷不对称 / Jerk / 能量 / 逐帧关节表

## 跨视频汇总图
- 膝ROM柱状对比 (summary_knee_rom_bars.png)
- 髋ROM柱状对比 (summary_hip_rom_bars.png)
- 不对称热力图 (summary_asymmetry_heatmap.png)
- ROM一致性散点 (summary_rom_consistency.png)
- 6面板主汇总 (deep_cross_comparison.png)
- 运动特征雷达图 (deep_movement_signature.png)

## 性能分析图 (12张)
perf_vertical_jump_roadmap / perf_power_profile / perf_rfd_recovery_curve
perf_asymmetry_heatmap_detailed / perf_landing_risk_timeline
perf_force_velocity_optimization / perf_ssc_quality_index
perf_strength_deficit_analysis / perf_basketball_position_benchmark
perf_training_readiness_score / perf_eccentric_concentric_ratio
perf_jump_strategy_matrix

## 视频帧标注
每帧含: 头顶栏(视频N·t=X.Xs) + 关节角度弧线 + 运动学面板(4关节值+L-R差+阶段标签)
落地帧额外: ACL/MCL风险红圈 + 膝外翻评估
