# HellForge 0.5.0-beta F8 简中首批试做

## 基线

- 宿主 `0.5.0-beta`，提交 `806685d8`，引擎 `0.1.58`，游戏构建 `25480438`。旧汉化接续点 `779c5a7`。
- Editor 清单 `0.4.2`，使用 0.5 发布包的原版 DLL。SHA-256 为 `11DD4052A71E250C3D818097030D6DA1934B0EABF803AC84E64A10137AD67021`。
- Editor 目录为 `format 2`，索引和 25 个分片的构建均为 `25480438`，schema 为 `66B086922BEEFA6895B8C6689DB8922DC3DA8DB051A7906D4BA6F771BB0F838F`。索引 SHA-256 为 `1DED03A99D83CEDC628DE926A7C9182E0F698BC5068D1403AE697D2C7D9A47D8`。

## 试做内容与预览

词表有 8 条 UTF-8 `[exact]` 记录，包含五个固定标签、一条带 `{1}` 的搜索提示、AR-59 名称和「人体工学性能」。游戏简中索引中，AR-59 名称对应 `0x252b93a9`，`Ergonomics` 对应 `0x4e81dd19`。`Ergonomics` 是全局显示键，本轮只验 AR-59 上的显示。共用键 `EDITOR` 和 `VALUE` 留待裁定。

从仓库根运行 `python -B work/trial/editor-0.5.0-beta/prepare-preview.py`，在 `work/build/editor-0.5.0-beta/pilot` 生成两个独立预览。已有 0.4 的 `inspection-sweep/inspect-overlay.exe` 可以直接用，脚本将它复制进两个预览。打开各自的 `open-preview.bat`，用 F8 打开或收起窗口，用 Alt+F4 退出。

- `tsv-only` 仅加载词表。
- `with-alias` 另在对象 `weapons/AR-59 Suppressor` 的 `search` 末尾追加「消音器」。分片语义比较确认只有这一个字段变化。对象 ID、原英文检索、目录值和引用保持原值。

| 文件 | SHA-256 |
| --- | --- |
| `zh-cn.tsv` | `C10F025547A249F3BB8A8146B82F6ADE974D6DA0B9496A7DE6813A7E6FE2953F` |
| 原始 `editor-catalog-primary.json` | `AD6583314360696482A2FCFAD4B06B5D36CFE107BA1C103340212A2E63C28DA9` |
| 含别名的 `editor-catalog-primary.json` | `5C1EFA510336A4355383CF1CEBF69B2E3E76F4C2CA7B1CAD08EA523DB9241EB3` |

## 独立预览验证

- 原 0.4 独立程序加载原版 0.5 DLL，1600×900 的七页扫描在 90%、100%、150% 均通过。目视检查了三档的简中页签、列头、按钮及 AR-59 列表名。另用临时探针核对 AR-59 详情和「人体工学性能」字段。 [字段截图](../../qa/editor-0.5.0-beta-ar59-field.png)
- `ZH-CN → AUTO (ZH-CN) → ENGLISH → ZH-CN` 切换通过。回到简中的设置页与切换前画面一致，`editor-settings.json` 保存了最终语言。
- 两份副本均能用型号 `AR-59` 和英文 `Suppressor` 检索并进入对象。仅词表的副本搜「消音器」时无匹配，提示正确插入查询。加别名后，全局搜索和浏览 Ctrl+F 均只命中该对象。 [搜索截图](../../qa/editor-0.5.0-beta-ar59-search.png)
- 在 AR-59 的投射物选择器中，`Suppressor` 命中投射物引用 `139`，选项显示「AR-59 消音器」。输入「消音器」为零匹配，证实对象搜索别名未覆盖选择器。选择器标题由字段名和对象名拼成，当前仍显示英文。
- 当前词表未收录「啊喂」，独立预览中经 `WM_CHAR` 提交后显示为问号。临时将这两个字加到隔离词表后，输入框和「无匹配」提示都能显示两字。探针退出后恢复了试做词表。

实际游戏内 F8、候选窗、拼音组字、选词和 Esc 取消仍待游戏环境复验。本轮只运行独立窗口，没有用模拟字符消息替代真实输入法验收。
