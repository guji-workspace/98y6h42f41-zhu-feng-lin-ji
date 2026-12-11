# cvdevpgbf193fbbb92f-c--g-ea03f9-vol2-full-health-1209

## 摘要

（存包时没给 `--summary`）

**各步运行**（产物 manifest，最近一轮先后）：

| 步 | 页 | cv | 最后一轮起 → 止（洛杉矶） | 耗时合计 |
|---|---|---|---|---|
| page_survey | 80 | 0.10.38 | 12-07 19:21 → 12-07 19:21 | 0.0 分 |
| invert_detect | 80 | 0.10.38 | 12-07 19:21 → 12-07 19:21 | 0.2 分 |
| seed_admit | 80 | 0.9.6.dev6+g36985227e4a4 | 11-26 11:19 → 12-09 05:12 | 1.5 分 |
| border_detect | 80 | 0.10.38 | 12-07 19:21 → 12-09 09:30 | 7.4 分 |
| border_detect_gate | 80 | 0.10.38 | 12-07 19:23 → 12-09 09:30 | 0.4 分 |
| seal_detect | 80 | 0.10.38 | 12-07 19:23 → 12-09 09:30 | 0.7 分 |
| column_warp | 80 | 0.10.38 | 12-07 19:23 → 12-09 09:30 | 1.3 分 |
| column_band | 80 | 0.10.38 | 12-07 19:24 → 12-09 09:30 | 0.1 分 |
| column_end | 80 | 0.10.36、0.10.38 | 12-07 14:41 → 12-09 09:30 | 0.2 分 |
| column_geometry | 80 | 0.10.36、0.10.38 | 12-07 14:41 → 12-09 09:30 | 0.1 分 |
| row_segment | 80 | 0.10.34、0.10.36、0.10.38 | 12-06 03:42 → 12-09 12:49 | 2.9 分 |
| cell_shrink | 80 | 0.10.35、0.10.38 | 12-06 18:41 → 12-09 12:49 | 2.1 分 |
| cut_gate | 80 | 0.10.35、0.10.38 | 12-06 18:42 → 12-09 12:49 | 2.0 分 |
| glyph_match | 80 | 0.10.35、0.10.38 | 12-06 18:44 → 12-09 12:53 | 24.9 分 |
| glyph_near | 80 | 0.10.35、0.10.38 | 12-06 18:51 → 12-09 12:53 | 0.9 分 |
| rare_candidates | 80 | 0.10.35、0.10.38 | 12-06 18:52 → 12-09 12:54 | 2.2 分 |
| glyph_analyzer | 80 | 0.10.35、0.10.38 | 12-06 18:52 → 12-09 12:54 | 0.0 分 |
| align_ref | 80 | 0.10.35、0.10.38 | 12-06 18:53 → 12-09 12:54 | 0.0 分 |
| context_decide | 80 | 0.10.35、0.10.38 | 12-06 18:53 → 12-09 12:54 | 0.1 分 |
| cell_state | 80 | 0.10.35、0.10.38 | 12-06 18:53 → 12-09 12:54 | 0.3 分 |
| group_decision | 80 | 0.10.35、0.10.38 | 12-06 18:53 → 12-09 12:54 | 0.0 分 |
| char_decide | 80 | 0.10.35、0.10.38 | 12-06 18:53 → 12-09 12:54 | 3.3 分 |
| decide_gate | 80 | 0.10.35、0.10.38 | 12-06 18:54 → 12-09 12:54 | 0.0 分 |

## 基本信息

- 册：2
- 存包：2026-12-10T01:07:42Z
- 基线（存包时该册的 main）：`cv0.9.12-c--g-0854f4-20261128T1042`
- 包：`products/98y6h42f41/2/cvdevpgbf193fbbb92f-c--g-ea03f9-vol2-full-health-1209`（1866 个文件，6.5 MB）；取回 `guji products pack fetch 2 --label cvdevpgbf193fbbb92f-c--g-ea03f9-vol2-full-health-1209 --to <目录>`

## 版本

| cv | cv commit | 语料库 | 底库 | 字形库钉号 | 人裁指纹 | 中心库 rev（seed_admit 跑时） |
|---|---|---|---|---|---|---|
| dev+gbf193fbbb92f | bf193fbbb92f | — | — | — | h1:502:ea03f9e4bbe8947d | 98y6h42f41@main:2042628 |

## 册配置（存包时）

```yaml
# 《朱楓林集》第 2 册：Commons CADAL02039212《朱楓林集（二）》。首页书衣。
id: "2"
cv_version: v0.10.38   # 2026-12-06 册2 起重跑，钉与册1一致
aliases: ["02"]          # 11-27 册号位数统一改名，旧名读时换新名
title: 朱楓林集 第2册
raw_dir: data_full/02
raw_pattern: "{page}.png"
dev_set: [20, 40]
page_kinds:
  cover: [1]
params:
  # 2026-12-09 册2 开书体检复核：p37/p45 页上有 10 列正文（边上多一整列，原先 0 格）；p6/28/60 右边列被判 edge 非正文，待 CV2，按页覆盖列数 10
  border_detect:
    expected_cols_pages: {37: 10, 45: 10}
  column_geometry:
    expected_cols_pages: {37: 10, 45: 10}
  border_detect_gate:
    expected_cols_pages: {37: 10, 45: 10}
  column_gate:
    expected_cols_pages: {37: 10, 45: 10}
  cut_gate:
    expected_cols_pages: {37: 10, 45: 10}
    # 2026-12-07 册2 开书体检 M2（CV2 口径）：cellq_v2＋seam_mask，只旗开、不拦
    cell_quality: cellq_v2
    seam_mask: true
    quality_hold_cell: 0
```

## 前后对比

（存包时没给 `--report <diff 目录>`）

## 记事

