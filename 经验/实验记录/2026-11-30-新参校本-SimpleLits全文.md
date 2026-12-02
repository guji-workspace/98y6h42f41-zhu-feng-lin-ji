# 2026-11-30 找更准的参校文本：SimpleLits 全文 × 现 OCR 参校本

**起因**：Sheldon：现参校本是另一套 OCR 做的，很不准（常把生僻字认成常用字）。请去网上找整套文集的文本，没有再按篇找、合并。

## 结论

1. 整套文本**找到一份**：SimpleLits「朱枫林集」（传硕公版书，Public Domain，十卷全，14 章，约 6.1 万字，底本说是美国国会图书馆藏万历本，和我们的万历歙邑朱氏刻本同版）。<https://simplelits.com/books/classical/classical-03807-朱枫林集>
   - 缺点：**简体**、无标点；生僻字／缺字用 `?` 占位（全书约 48 处）；异体字被抹平（羣→群之类）；有 着／著、已／巳 之类转换噪声。
2. 其他渠道：维基文库没有此书（站内搜索无）；ctext 有条目但有反爬，按规矩不碰；殆知阁、识典古籍、国学大师没搜到全文。**按篇找**这一步暂不必做：全文已有，且文集里的文章别处多为选录，覆盖远不如这份。
3. 合成方式（`tools/build_simplelits_ref.py`）：S 转繁体，与 OCR 对齐。简体折叠后一致的字，回填 OCR 的字形（保异体，共 903 处）；1:1 真异字取 S（1353 处）；已／巳／己 三字之间取 OCR（68 处）。
4. 成品（项目文件，不进本仓）：`mbj/98y6h42f41-staging/corpus/simplelits/` 下 `merged_ref.txt`（新参校本）、`simplelits_s.txt`（简体原文）、`conflicts.tsv`（被替换处和上下文）、`stats.json`。

## 数字

- OCR 59234 字，S 61456 字。简体折叠后逐字一致 55592，占 OCR 的 93.85%。
- 剩下的差：大块插入／删除多是体例不同（S 每卷前有分卷目录，OCR 只有总目录），已知 52 处大段共 S 多 3557 字、OCR 多 1638 字；1:1 真异字约 1400 处，约占对齐字的 2.4%。
- **谁对谁错（抽样 45 处 1:1 真异字，我按上下文文意判）**：S 对 30，OCR 对 4，异体或难判 11。可判的里面 S 约 88% 对。例：S 对的有 旱／蓍龜／淛江／桮觴／庖饌／賁／閭／軿／斂／塈；OCR 对的有 定基／統萃／皆晁錯。
- 金标（open-guji-dataset decide-bench/book-human/98y6h42f41 v0.1.0）：带上下文又能在两边唯一定位的只有 13 格（金标多数是字卡，没带上下文），人定字：S 对 7，OCR 对 4，两边都没对的 5 格（䟦、叅、蕐、𣱵、𦘕）都是生僻字或异体，S 只能给常用字。样本太小，只作旁证。
- 因此新参校本在“把生僻字认成常用字”这类上明显好于现 OCR，估计字准在 99% 以上（OCR 约 97.6–98%），还没拿图版逐字验过。

## 没做、要注意

- 没有逐页对图版算准确率。要量准，须按页抽样人看图，或等 1-r2 人裁完，用人裁金标重量（金标要带上下文，建议后续标注页把前后字存下）。
- 简转繁有歧义（后／後、里／裏裡、干／乾幹、发／髮發 等）；`?` 占位处合成稿里被丢掉，那几处靠 OCR 补不上（对齐是 delete）。
- S 的异体抹平：OCR 里的异体（叅、疎、祐 等）已回填，但 OCR 认错的异体仍错。
- 合成稿是不分行的（一段一行）；page／列没有对位。喂给 cv 当 ref 时：`line_is_column: false`，`reference_trust` 暂仍标 high 还是 mid，等人看图抽样后再定。
- 这份新参校本还没替换 staging 里的 `zfl_mbj_ocr.txt`，也没跑 A/B；交给「迭代朱楓林集切分」线程决定怎么用（建议先做两本投票：三家——CV 字形、OCR、S——两家以上一致才放行）。

## 复现

```
pip install opencc-python-reimplemented
python3 tools/build_simplelits_ref.py <zfl_mbj_ocr.txt> <输出目录>
```

## 2026-11-30 更正：做成独立的第二个参校本，不合并（Sheldon 定）

cv 现已支持 `references:` 列多个参校本。为了能分别量正确率，**两本并列、互不掺**：
- 参校本二 = `zfl_simplelits.txt`（SimpleLits 只做 s2t 转繁，不回填 OCR 字形，不取 OCR 字）。已放项目文件 `mbj/98y6h42f41-staging/corpus/zfl_simplelits.txt`，脚本同步输出。
- 前面的 `merged_ref.txt` 只留作对照，不上线。

册 yaml／book_defaults 里加（还没推中心库，推前先 `guji db sync`，由「迭代」线程或用户定）：

```yaml
references:
  - {file: zfl_mbj_ocr.txt,   quality: best,   label: 明別集叢刊本 OCR 清理稿, line_is_column: false}
  - {file: zfl_simplelits.txt, quality: good,  label: SimpleLits 全文（簡轉繁）, line_is_column: false}
```
（`quality` 档位名我没核对 cv 当前取值，上线前以 guji-manager 规格为准。）

之后分别量：两本各自与人裁金标、与网站待审结果比一致率，再决定 `reference_trust` 与权重。已知差别：S 缺 `?` 占位处，异体被抹平；OCR 常把生僻字认成常用字。

## 2026-12-01 已推中心库（Sheldon 点头）

- `config/book_defaults.yaml` 的 `references:` 加第二本：`zfl_simplelits.txt`，四维 `form: text`、`punct: none`、`script: trad`、`accuracy: low`（没量，证据写在 `accuracy_evidence`）；语料 `corpus/zfl_simplelits.txt` 同推。OCR 一本原样不动。
- 做法：`guji db sync --no-glyph`（先 dry-run 看 merged 为空，别人只写了 feedback／output），推后 `guji db status` behind 0、unpushed 空，rev 2023052。
- 坑：cv 现用四维（`accuracy` 取代 `quality`），旧键 `quality`／`line_is_column` 迁移期并存，新增条目两套都写了。
- 还没重跑；「迭代」线程下次出单时才会读到第二本。`accuracy` 档按 `参校本四维与准确度分档.md` 量后再改。
