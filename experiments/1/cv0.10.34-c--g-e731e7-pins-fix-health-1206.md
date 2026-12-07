# cv0.10.34-c--g-e731e7-pins-fix-health-1206

## 摘要

（存包时没给 `--summary`）

**各步运行**（产物 manifest，最近一轮先后）：

| 步 | 页 | cv | 最后一轮起 → 止（洛杉矶） | 耗时合计 |
|---|---|---|---|---|
| page_survey | 113 | 0.10.17、0.9.6 | 11-26 17:35 → 12-01 22:39 | 0.0 分 |
| invert_detect | 113 | 0.10.17、0.9.6 | 11-26 17:36 → 12-01 22:39 | 0.3 分 |
| border_detect | 113 | 0.10.17、0.9.8 | 11-27 11:18 → 12-01 22:40 | 4.7 分 |
| border_detect_gate | 113 | 0.10.17、0.9.8 | 11-27 11:20 → 12-01 22:40 | 0.5 分 |
| seal_detect | 113 | 0.10.1、0.10.17 | 11-29 22:29 → 12-01 22:40 | 0.5 分 |
| column_warp | 113 | 0.10.34 | 12-05 20:32 → 12-05 20:33 | 1.7 分 |
| column_band | 113 | 0.10.34 | 12-05 20:33 → 12-05 20:33 | 0.2 分 |
| column_end | 113 | 0.10.34 | 12-05 20:33 → 12-05 20:33 | 0.3 分 |
| column_geometry | 113 | 0.10.34 | 12-05 20:33 → 12-05 20:33 | 0.1 分 |
| row_segment | 113 | 0.10.34 | 12-05 20:33 → 12-05 21:06 | 2.8 分 |
| cell_shrink | 113 | 0.10.34 | 12-05 20:35 → 12-05 21:07 | 2.3 分 |
| cut_gate | 113 | 0.10.34 | 12-05 20:35 → 12-05 21:07 | 2.6 分 |
| glyph_match | 113 | 0.10.34 | 12-05 20:38 → 12-05 21:11 | 21.7 分 |
| glyph_near | 113 | 0.10.34 | 12-05 20:46 → 12-05 21:11 | 6.5 分 |
| rare_candidates | 113 | 0.10.34 | 12-05 20:53 → 12-05 21:11 | 2.0 分 |
| glyph_candidate | 113 | 0.10.34 | 12-05 20:53 → 12-05 21:11 | 1.9 分 |
| glyph_analyzer | 113 | 0.10.34 | 12-05 20:55 → 12-05 21:12 | 0.1 分 |
| align_ref | 113 | 0.10.34 | 12-05 20:55 → 12-05 21:12 | 0.0 分 |
| context_decide | 113 | 0.10.34 | 12-05 20:56 → 12-05 21:12 | 0.1 分 |
| cell_state | 113 | 0.10.34 | 12-05 20:56 → 12-05 21:12 | 0.4 分 |
| group_decision | 113 | 0.10.34 | 12-05 20:57 → 12-05 21:12 | 0.0 分 |
| char_decide | 113 | 0.10.34 | 12-05 20:57 → 12-05 21:12 | 2.2 分 |
| decide_gate | 113 | 0.10.34 | 12-05 20:58 → 12-05 21:12 | 0.0 分 |

## 基本信息

- 册：1
- 存包：2026-12-06T05:13:24Z；说明：体检后钉 25:2 113:1 82:6 2:1 并重切（cv0.10.34）
- 基线（存包时该册的 main）：`cv0.10.2-c--g-aa2f10-newhuman-1130`
- 包：`products/98y6h42f41/1/cv0.10.34-c--g-e731e7-pins-fix-health-1206`（2625 个文件，14.1 MB）；取回 `guji products pack fetch 1 --label cv0.10.34-c--g-e731e7-pins-fix-health-1206 --to <目录>`

## 版本

| cv | cv commit | 语料库 | 底库 | 字形库钉号 | 人裁指纹 | 中心库 rev（seed_admit 跑时） |
|---|---|---|---|---|---|---|
| 0.10.34 | 8116735baec4 | — | — | — | h1:316:e731e788215d617c | 98y6h42f41@main:2042628 |

## 册配置（存包时）

```yaml
# 《朱楓林集》第 1 册：Commons CADAL02039211《朱楓林集（一）》，113 页（一页一半叶）。
# 页型：1 书衣；2–9 序（大字六行十四字，按页列数 6，见 params）；10–36 目錄；37–113 卷一（誥、詔、表等，多抬头）。
id: "1"
aliases: ["01"]          # 11-27 册号位数统一改名，旧名读时换新名
cv_version: v0.10.34   # 2026-12-02 升钉 v0.10.17（跳 0.10.16；底库 b37；blank_column_grid 修 p113 空栏）；此前 v0.10.2 # 2026-11-30 改钉 v0.10.2（#2230 ink_trim flat_ratio 防扁笔被削）；v0.10.1：#2213 列首尾四键、#2205 人裁按 u 绑定、ink_trim 贴墨收框；此前 v0.9.12（11-28，#1993 印章／墨点／骑线字）、v0.9.8
title: 朱楓林集 第1册
raw_dir: data_full/01
raw_pattern: "{page}.png"
dev_set: [50, 51, 86, 104]
# 序（2–9 页）六行十四字：按页每列字数（cv v0.9.8，2026-11-27）。之前按正文 20 字凑格，短列劈字、空隙切成碎格（实验记录/2026-11-27-网站标注与字框检查.md）。
chars_per_line_pages: {"2-9": 14}
page_kinds:
  cover: [1]
params:
  glyph_candidate:
    enabled: true   # 2026-11-30 A20 建议：3c 全字表候选（CV3 生僻字 bench：top10 41%→95.7%，dataset #195；cv #2201 证等价）
  # 序（2–9 页）大字六行十四字，按页覆盖列数（Sheldon 2026-11-26：要能按页设行数、字数）。
  # 按页列数 expected_cols_pages 要写全 border_detect、column_geometry、border_detect_gate、column_gate、cut_gate
  # （2026-11-27 前只写了前两处，2–9 页整页被闸拒）；每列字数见顶层 chars_per_line_pages。
  # 边列过窄修正（2026-11-26，实验记录/切分体检-边列过窄.md）：自由模式在 23 页把穿字的假线当内框，
  # 首／末列被切窄；10–113 页改网格模式（列距 150px）。副本实测待审 6.31% → 4.34%，第 1 列 15.2% → 4.4%。
  border_detect:
    column_grid_pages: ["10-113"]
    grid_col_pitch: 150
    expected_cols_pages: {2: 6, 3: 6, 4: 6, 5: 6, 6: 6, 7: 6, 8: 6, 9: 6}
  column_geometry:
    expected_cols_pages: {2: 6, 3: 6, 4: 6, 5: 6, 6: 6, 7: 6, 8: 6, 9: 6}
  # cv v0.9.7 起 2b side_cut 缺省开；本册改钉 0.9.8 只为序页按页字数，先关着，免得 10–113 页整页重切、
  # 网站标注格号跟着动（side_cut 对本书的效果另做 A/B 再定）。
  column_band:
    side_cut: false
  # v0.1 后迭代（cv v0.9.12 #1993，2026-11-28；实验记录/2026-11-27-v0.1后迭代-印章污点夹列字.md）：
  # 卷端页「新安」「裔孫」骑在界行上，合一格进右列、左列记空（Sheldon 11-28 定放右列开头一次）。
  row_segment:
    straddle_merge: {}
    blank_column_grid: true   # 2026-12-02 CV2 #2253：p113 卷末空栏列 DP 无解出等分空格网（A20 12-01 要求显式写 true）
  # 藏书印、墨点按原图墨打格旗；char_w＝本书正文中位字宽（序页大字别拉偏页中位数）。
  cell_shrink:
    end_dash_row: false   # 2026-11-30 CV2/A20：cv #2287 切字八项改缺省开，本书 2e-frame 坏 2 格＝end_dash_row 列尾切笔，书层关
    ink_marks: {char_w: 103}
    frame_band_dense: true      # #2213 列首尾字粘版框（Sheldon 11-30 确认金标；cut-2e-frame 0.841→0.968）
    frame_line_tail_all: true
    ink_trim: {}                # 贴墨收框（shrink-ink 0.967→0.993，CV0 11-30）
  column_end:
    e_fringe_max: 4
    b_margin: true
  border_detect_gate:
    expected_cols_pages: {2: 6, 3: 6, 4: 6, 5: 6, 6: 6, 7: 6, 8: 6, 9: 6}
  column_gate:
    expected_cols_pages: {2: 6, 3: 6, 4: 6, 5: 6, 6: 6, 7: 6, 8: 6, 9: 6}
  cut_gate:
    expected_cols_pages: {2: 6, 3: 6, 4: 6, 5: 6, 6: 6, 7: 6, 8: 6, 9: 6}
    # 2026-12-06 开书体检 M2（CV2 口径 无金标册机检口径-2026-12-06）：cellq_v2＋seam_mask，只旗开、不拦（quality_hold_cell 写 0）
    cell_quality: cellq_v2
    seam_mask: true
    quality_hold_cell: 0
  # 第 9 页序末两方小印（seal_detect 按殿本调，没认出），人核覆盖；bbox 规范空间（右上原点）。
  seal_detect:
    overrides:
      9:
        - {kind: crisp, bbox: [1230, 1330, 1480, 1615]}
        - {kind: crisp, bbox: [1255, 1890, 1485, 2165]}
  # 字框几何闸（cv v0.9.8）：碎格、框线扁条、墨点、一字劈两框、过高框退回待审（seg_defect）。
  # 01 册 rev-001-r0 包扫全册，自动放行命中 2 格（3:4:7 碎格成「一」、25:2:6 其二劈三框）都是真错，全开。
  seed_admit:
    seg_box_check: [all]
    human_by_u: true     # #2205 人裁按字格永久编号 u 绑定（冷启动 u-only 人裁）
    ink_marks: true      # 印、墨点对位无字判非字放行；对位有字或贴字的墨点送审（v0.9.12）
```

## 前后对比

（存包时没给 `--report <diff 目录>`）

## 记事

- 2026-12-07T19:25:13Z ★ 标为 main
