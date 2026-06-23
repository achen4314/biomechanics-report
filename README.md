# Biomechanics Performance Report Generator

> 运动员体能评估与跳跃力发展报告 · 一键生成 · SSP品牌标准

## 概述

这是一个完整的运动生物力学评估报告生成系统。输入力板测试PDF和运动视频，输出一份包含 **100+ 张嵌入图表、8章结构、16周训练方案** 的自包含HTML+PDF报告。

## 快速使用

```
在 Hermes Agent 中调用:
"调用 biomechanics-report skill，为运动员 [姓名] 生成体能报告"

输入:
- 5份力板测试PDF (CMJ / SJ / DJ / Drop Landing / ISO Test)
- 5段篮球专项动作视频
```

## 报告结构

| 章节 | 内容 | 图表数 |
|------|------|--------|
| 一 | 运动员档案 | 1 |
| 二 | 力板测试深度分析 | 20+ |
| 三 | 视频动作序列关键观察 | 60+ |
| 四 | 跳跃力专项诊断 | 10+ |
| 五 | 防伤与负荷管理 | 8+ |
| 六 | 16周训练方案 | 5+ |
| 七 | 营养与补剂策略 | 2+ |
| 八 | 参考文献 | — |

## 技术要求

```bash
pip install pymupdf ultralytics mediapipe opencv-python numpy pillow scipy matplotlib markdown
```

- ffmpeg (需在 PATH 中)
- Microsoft Edge (用于 PDF 导出)
- C:\Windows\Fonts\msyh.ttc (中文字体)

## SSP 品牌色板

| 用途 | 色值 |
|------|------|
| 深青（标题/表头） | #204040 |
| 绿色（强调/左侧） | #a0c040 |
| 金色（点缀） | #c0c060 |
| 红色（警示） | #cc3333 |
| 橙色（警告） | #cc8833 |

## 文件结构

```
biomechanics-report/
├── SKILL.md              # 完整 skill 定义
├── README.md             # 本文件
├── references/
│   └── chart-specs.md    # 图表标注规范
├── templates/
│   └── report.html       # HTML 报告模板
└── scripts/
    └── export_pdf.py     # Edge headless PDF 导出脚本
```

## 关键原则

- **语言定位**: 性能导向，非康复。用"体能发展"而非"康复"
- **标题**: 仅 `体能报告`，无副标题/版本号
- **尾部**: 仅 `SteelBull Sport Performance`，无生成器声明
- **图表**: 全部 base64 内嵌，零外部依赖
- **PDF**: Edge headless 导出，A4 格式
