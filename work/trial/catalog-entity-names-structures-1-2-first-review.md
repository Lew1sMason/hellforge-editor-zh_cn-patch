# HellForge Editor 0.4.2 建筑（structures）显示名简中一审意见（第 1、2 批）

- 工单：`entity_structures_1_2_first_review`（建筑显示名独立一审，Editor 0.4.2 浏览、搜索、引用页）。
- 审校对象：
  - 第 1 批：`work/trial/catalog-entity-names-structures-1-draft.tsv`，110 条数据行（不含表头，文件共 111 行），SHA-256 `B0B6825BEA4AF26CF23B42086B3630966CAB5C93BDDE0A2631CE3C06E9D767FA`。
  - 第 2 批：`work/trial/catalog-entity-names-structures-2-draft.tsv`，110 条数据行（不含表头，文件共 111 行），SHA-256 `27103496651A1E51A7B4031F1C2FE0F96F1AFD8099532F1825CDD4CF453289EB`（与工单一致）。
  - 对应队列：`work/build/editor-0.4.2/catalog-entity-names-structures-1-queue.tsv`（SHA-256 `81BBE5AB3636452357467786DCDC420B05084113443282FC297DEEE20A63689F`）、`catalog-entity-names-structures-2-queue.tsv`（SHA-256 `1B424DC19108634A5405BAF205D97FFDC94442FB276A3E51D0C2DAEEB38D783A`）。
- 基线：Editor 0.4.2，游戏构建 `25480438`；以队列 `game_text_candidates` 列（格式「base/variant/full 简中名 0x字符串ID」）为同版本游戏简中证据，辅以译稿 note 已注明的字符串 ID。
- 参考：`work/trial/catalog-entity-names-factions-draft.csv`（三阵营实体名，含 Boomer、Strider 等内部标签口径）、`catalog-equipment-names-draft.csv`、`terminology-pending.json` 对应项。
- 方法：按数据行逐行对照 source 与 translation；先核对队列候选是否被正确采用，再核对第二段内部对象名、变体、尺寸、编号、左右/状态标记是否保留，最后检查两批同类构件译法是否统一。队列无候选且无法从现有资料定位差异的，登记「待核」，不据此判错。
- 本轮按委托方要求小段推进：每次约 30 行、按段落盘；委托方明确后不再加载全量游戏文本索引做全目录/全游戏扫描。A5、A6 等引用的官方串为同一会话前期已取得的 25480438 索引核对结果（已注明字符串 ID）。
- 范围：只读输入；只写本报告；未联网、未新增委派、未操作源安装、未提交 Git。

## 一、已读范围与完整性核对

| 项目 | 结果 |
| --- | --- |
| 第 1 批数据行 | 110 行（译稿第 2–111 行） |
| 第 2 批数据行 | 110 行（译稿第 2–111 行） |
| 合计 | 220 组 |
| 行序 | 两批译稿 source 列与队列逐行一致，无错位、无缺行、无多余行 |
| 重复 source | 两批均 0 组 |
| 空译/列数异常 | 0；全部行均为 source/translation/note 3 列 |
| 第 2 批 SHA-256 | 与工单一致（见上） |
| 审读方式 | 分批小段通读，逐段落盘；每段列出该段判定与问题 |

## 二、第 1 批逐行核对（数据行 1–110）

### 2.1 数据行 1–30（译稿第 2–31 行）

本段 30 行全部逐行读过。队列有候选 9 行（行 1、2、3、4、8、20、22、23、28），其余行队列无候选，按内部对象名核读。判定：通过 24 行；建议返工 2 行（A1、A2）；待核 4 行（行 5、9、24、29，B1/B3/B4/B5）。

| 行 | example_id | 源名称 | 当前译文 | 队列候选/依据 | 判定 |
| --- | --- | --- | --- | --- | --- |
| 1 | enemies/generic_intel_bunker | Access Codes - Generic Intel Bunker | 访问代码 - 通用情报碉堡 | base 访问代码 0x61e1f324 | 通过；Bunker 与同版本「指挥碉堡」「碉堡炮台」一致 |
| 2 | enemies/gen_prospecting_drill | Acquire Soil Scan Data - Prospecting Drill | 获取土壤扫描数据 - 勘探钻机 | base 获取土壤扫描数据 0xfa7cfb97；variant 勘探钻机 0x072fd0c5（另 0x9cd57c67） | 通过 |
| 3 | enemies/gen_oilpump | Activate Oil Pumps - Oilpump | 启动油泵 | base 启动油泵 0x8765c752 | 通过（两段同指，合并可接受） |
| 4 | enemies/bug_tcs_01 | Activate Tcs+ Station - Bug TCS 01 | 启动TCS+站 - 虫族 TCS 01 | base 启动TCS+站 0x70f8c1e4（另 0xec8196d9） | 通过；TCS+ 与编号保留，Bug 作「虫族」 |
| 5 | enemies/activation_codes_cache_button | Activation Codes Cache Button | 激活码储藏箱按钮 | 无候选 | 待核（B1：Activation Codes 用语） |
| 6 | enemies/cyborg_alarmlight | Alarmlight | 警报灯 | 无候选 | 通过 |
| 7 | enemies/ammunition_stockpile | Ammunition Stockpile | 弹药储备 | 无候选 | 通过（Stockpile→储备；与第 2 批「库存弹药」的用词差异记 B2） |
| 8 | enemies/cy_aa_emplacement | Anti-air Emplacement - AA Emplacement | 防空炮台 | base 防空炮台 0x931fddff；variant 防空炮台 0xb0400295 | 通过（两段同义合并） |
| 9 | enemies/gen_armory_button | Armory Button | 军械库按钮 | 无候选 | 待核（B3：Armory 无同版本字符串） |
| 10 | enemies/armory_generator | Armory Generator - Armory Generator | 军械库发电机 | 无候选 | 通过（两段相同合并） |
| 11 | enemies/assembly_site_clamp | Assembly Site Clamp | 组装场夹具 | 无候选 | 通过（Assembly 依同版本任务文本「组装」0xb4199822） |
| 12 | enemies/assembly_site_control_room_light_01 | Assembly Site Control Room Light 01 | 组装场控制室照明灯 01 | 无候选 | 通过 |
| 13 | enemies/assembly_site_control_room_light_02 | Assembly Site Control Room Light 02 | 组装场控制室照明灯 02 | 无候选 | 通过；编号保留 |
| 14 | enemies/assembly_site_crank | Assembly Site Crank | 组装场曲柄 | 无候选 | 通过 |
| 15 | enemies/cy_assembly_site_speakers | Assembly Site Speakers | 组装场扬声器 | 无候选 | 通过 |
| 16 | enemies/assembly_site_steam_trigger_area | Assembly Site Steam Trigger Area | 组装场蒸汽触发区 | 无候选 | 通过 |
| 17 | enemies/cy_assembly_site_terminal | Assembly Site Terminal - Assembly Site Terminal | 组装场终端 | 无候选 | 通过（两段相同合并） |
| 18 | enemies/cy_assembly_site_terminal_small | Assembly Site Terminal Small | 组装场小型终端 | 无候选 | 通过；Small 作尺寸变体前置 |
| 19 | enemies/auto_night_light | Auto Night Light | 自动夜灯 | 无候选 | 通过 |
| 20 | enemies/landed_dropship | Automaton Dropship - Landed Dropship | 机器人运输舰 - 已降落运输舰 | base 机器人运输舰 0x0019716c（另 0x5886bbca） | 通过 |
| 21 | enemies/base_light_01_head | Base Light 01 Head | 基地照明 01 灯头 | 无候选 | 建议（A1：缺「灯」字） |
| 22 | enemies/il_black_box | Black Box | 黑匣子 | full 黑匣子 0x7d3c7c39（另 0xc77681d0、0xf1384ee2） | 通过 |
| 23 | enemies/black_box_01 | Black Box - Black Box 01 | 黑匣子 - 黑匣子 01 | base 黑匣子 0x7d3c7c39 | 通过；编号 01 保留 |
| 24 | enemies/blocking_chunk | Blocking Chunk | 阻挡块 | 无候选 | 待核（B4：Chunk 指碰撞阻挡体，译「块」是否够明确） |
| 25 | enemies/blue_corp_tool_rack_01 | Blue Corp Tool Rack 01 | Blue Corp 工具架 01 | 无候选；note 引同版本「超级地球常规工具架」0x9ff318e3 | 通过（厂商名按内部标签保留）；编号保留 |
| 26 | enemies/bridge_hologram_map_01 | Bridge Hologram Map 01 | 舰桥全息地图 01 | 无候选 | 通过（Hologram 游戏作「全息图像」，组合名可读） |
| 27 | enemies/bridge_ship_video_system | Bridge Ship Video System | 舰桥视频系统 | 无候选 | 通过 |
| 28 | enemies/briefcase | Briefcase | 公文包 | full 公文包 0x77807e61（另 0xf9fd9676） | 通过 |
| 29 | enemies/bug_central_core_hole | Bug Central Core Hole | 虫族中央核心洞 | 无候选 | 待核（B5：建议「虫巢中央核心洞」，与「虫穴」系列一致） |
| 30 | enemies/bug_destroy_stratagem_blocker | Bug Destroy Stratagem Blocker | 虫族 Destroy 战略配备屏蔽装置 | 无整串候选；同族 Bug Stratagem Blocker 见行 47 | 建议返工（A2：中英混排） |

本段问题：

- **A1（行 21 `enemies/base_light_01_head`）**：源 `Base Light 01 Head`，现译「基地照明 01 灯头」。同批 Light 的译法为「警报灯」（行 6）、「夜灯」（行 19）、「照明灯」（行 12/13），本行「基地照明」缺中心词「灯」，且「基地照明 01」容易被读成照明系统编号而非灯具。建议改为「基地照明灯 01 灯头」或「基地灯 01 灯头」，编号 01 保留。依据：同批 Light 译法一致性。
- **A2（行 30 `enemies/bug_destroy_stratagem_blocker`）**：源 `Bug Destroy Stratagem Blocker`，现译「虫族 Destroy 战略配备屏蔽装置」。同批行 47 `Bug Stratagem Blocker` 译「虫族战略配备屏蔽装置」；两批其余含 `Destroy` 的源名称均译「摧毁」（如第 2 批「摧毁控制塔」「摧毁工厂」等），全批仅本行保留英文 `Destroy`。建议改为「虫族摧毁战略配备屏蔽装置」；若项目确定 `Destroy` 属内部任务标签、需整段保留英文，则应全批统一标签口径并在待裁定项登记，不宜只此一行混排。依据：同批 Destroy 译法；译稿 note 亦标注「待二审」。

待裁定/待核（本段）：

- **B1（行 5 Activation Codes Cache Button）**：队列无候选。「Activation Codes」现译「激活码」，与行 56「碉堡激活码」一致；但同版本同类串为「访问代码」（0x61e1f324）、「发射代码」（Launch Codes）、「系统登录码」，`Activation` 在 TCS 串中又分别作「启动」（TCS+启动终端）与「激活」（TCS+激活完成）。建议二审确认统一为「激活码」还是「启动码」，并检查是否会与「访问代码」类任务物混淆。
- **B2（行 7 vs 第 2 批行 37）**：`Stockpile`/`Stockpiled` 分别译「储备」（弹药储备）与「库存」（摧毁库存弹药）。两处指同类设施，建议统一「储备」或「库存」口径。
- **B3（行 9 Armory Button）**：队列无候选，`Armory` 在本构建未见字符串（按本轮不加载全量索引，未能定位）；现译「军械库」为通用译法，与行 10 一致，登记待核。
- **B4（行 24 Blocking Chunk）**：`Chunk` 为不可见碰撞阻挡体，现译「阻挡块」可接受，但若编辑器内另有 `Blocker` 类对象（如同批 Stratagem Blocker 译「屏蔽装置」），「块」的层级需二审确认。
- **B5（行 29 Bug Central Core Hole）**：现译「虫族中央核心洞」。同版本 `Bug Hole` 作「虫穴」，本对象为虫巢中央核心洞，`Bug` 更接近「虫巢」而非阵营名；建议「虫巢中央核心洞」，并与行 70「中央核心洞封堵」保持词根一致。

### 2.2 数据行 31–60（译稿第 32–61 行）

本段 30 行全部逐行读过。行 31–46 为 `Bug Hole` 同族生成器（队列仅给 base「虫穴」0x5c675569，变体名无候选），保持「虫穴 - X型」结构；行 47–54 为 Bug Stratagem/TCS 系列；行 55–60 为 Bulk Fabricator 至 Cache Button。判定：通过 28 行；建议返工 1 行（A3）；待核/待裁定 3 项（B6–B8）。

| 行 | example_id | 源名称 | 当前译文 | 队列候选/依据 | 判定 |
| --- | --- | --- | --- | --- | --- |
| 31 | enemies/bug_spawner_base | Bug Hole - Bug Spawner Base | 虫穴 - 基础型 | base 虫穴 0x5c675569 | 通过（Base→基础型，与三阵营「Hunter Base」口径一致） |
| 32 | enemies/bug_spawner_bile_titan | Bug Hole - Bug Spawner Bile Titan | 虫穴 - 吐酸泰坦型 | base 虫穴 0x5c675569 | 通过（Bile Titan 同版本作「吐酸泰坦」0x95dc53b6） |
| 33 | enemies/bug_spawner_boomer | Bug Hole - Bug Spawner Boomer | 虫穴 - Boomer 型 | base 虫穴 0x5c675569 | 通过（Boomer 按三阵营口径保留内部标签） |
| 34 | enemies/bug_spawner_hiveguard | Bug Hole - Bug Spawner Hiveguard | 虫穴 - 虫窝护卫型 | base 虫穴 0x5c675569 | 通过（Hive Guard 同版本作「虫窝护卫」0x255af5a1） |
| 35 | enemies/bug_spawner_hunter | Bug Hole - Bug Spawner Hunter | 虫穴 - 追猎虫型 | base 虫穴 0x5c675569 | 通过（Hunter 0xae1ac1e6） |
| 36 | enemies/bug_spawner_prowler | Bug Hole - Bug Spawner Prowler | 虫穴 - 潜掠虫型 | base 虫穴 0x5c675569 | 通过（Prowler 0x7de7e937） |
| 37 | enemies/bug_spawner_scavenger | Bug Hole - Bug Spawner Scavenger | 虫穴 - 食腐虫型 | base 虫穴 0x5c675569 | 通过（Scavenger 0x953057c0） |
| 38 | enemies/bug_spawner_scavenger_captive | Bug Hole - Bug Spawner Scavenger Captive | 虫穴 - 捕获食腐虫型 | base 虫穴 0x5c675569 | 通过（Captive→捕获，与三阵营「（捕获）」一致） |
| 39 | enemies/bug_spawner_spitter | Bug Hole - Bug Spawner Spitter | 虫穴 - 吐沫虫型 | base 虫穴 0x5c675569 | 通过（Bile Spitter 0x1a7ef9bc 词干） |
| 40 | enemies/bug_spawner_warrior | Bug Hole - Bug Spawner Warrior | 虫穴 - 武斗虫型 | base 虫穴 0x5c675569 | 通过（Warrior 0x66bd22b0） |
| 41 | enemies/bug_spawner_warrior_captive | Bug Hole - Bug Spawner Warrior Captive | 虫穴 - 捕获武斗虫型 | base 虫穴 0x5c675569 | 通过 |
| 42 | enemies/bug_spawner_warrior_ceiling | Bug Hole - Bug Spawner Warrior Ceiling | 虫穴 - 洞顶武斗虫型 | base 虫穴 0x5c675569 | 待核（B6：Ceiling 含义） |
| 43 | enemies/bug_spawner_warrior_tutorial | Bug Hole - Bug Spawner Warrior Tutorial | 虫穴 - 教程武斗虫型 | base 虫穴 0x5c675569 | 通过（Tutorial→教程，与第 2 批「教程开场」一致） |
| 44 | enemies/bug_tcs_spawner | Bug Hole - Bug TCS Spawner | 虫穴 - TCS 型 | base 虫穴 0x5c675569 | 通过（TCS 缩写保留；Spawner 依同族体例不译） |
| 45 | enemies/mechanical_bughole | Bug Hole - Mechanical Bughole | 虫穴 - 机械型 | base 虫穴 0x5c675569 | 通过 |
| 46 | enemies/mechanical_bughole_scavenger | Bug Hole - Mechanical Bughole Scavenger | 虫穴 - 机械食腐虫型 | base 虫穴 0x5c675569 | 通过 |
| 47 | enemies/bug_stratagem_blocker | Bug Stratagem Blocker | 虫族战略配备屏蔽装置 | 无候选；note 引同版本「关闭战略配备屏蔽装置」0x23adf9cb | 通过 |
| 48 | enemies/bug_tcs_01_terminal | Bug TCS 01 Terminal - Bug TCS 01 Terminal | 虫族 TCS 01 终端 | 无候选 | 通过（两段相同合并） |
| 49 | enemies/bug_tcs_01_terminal_screen | Bug TCS 01 Terminal Screen | 虫族 TCS 01 终端屏幕 | 无候选 | 通过 |
| 50 | enemies/bug_tcs_01_terminal_screen_a | Bug TCS 01 Terminal Screen A | 虫族 TCS 01 终端屏幕 A | 无候选 | 通过；分区字母保留 |
| 51 | enemies/bug_tcs_01_terminal_screen_b | Bug TCS 01 Terminal Screen B | 虫族 TCS 01 终端屏幕 B | 无候选 | 通过 |
| 52 | enemies/bug_tcs_01_terminal_screen_c | Bug TCS 01 Terminal Screen C | 虫族 TCS 01 终端屏幕 C | 无候选 | 通过 |
| 53 | enemies/bug_tcs_02_terminal | Bug TCS 02 Terminal - Bug TCS 02 Terminal | 虫族 TCS 02 终端 | 无候选 | 通过（两段相同合并） |
| 54 | enemies/bug_tcs_02_terminal_screen | Bug TCS 02 Terminal Screen | 虫族 TCS 02 终端屏幕 | 无候选 | 通过 |
| 55 | enemies/colony_spawner_base | Bulk Fabricator - Colony Spawner Base | 巨型构筑者 - 拓殖地生成点 | base 巨型构筑者 0x26683cae（另 0x58836877） | 建议返工（A3） |
| 56 | enemies/bunker_activation_codes | Bunker Activation Codes | 碉堡激活码 | 无候选 | 通过（与行 5 用词一致；见 B1） |
| 57 | enemies/bunker_cache | Bunker Cache | 碉堡储藏箱 | 无候选 | 通过 |
| 58 | enemies/bureau_terminal | Bureau Terminal | 办公终端 | 无候选 | 待核（B7：Bureau 含义） |
| 59 | enemies/gen_button | Button | 按钮 | 无候选 | 通过 |
| 60 | enemies/cache_button | Cache Button | 储藏箱按钮 | 无候选 | 通过 |

本段问题：

- **A3（行 55 `enemies/colony_spawner_base`）**：源 `Bulk Fabricator - Colony Spawner Base`，现译「巨型构筑者 - 拓殖地生成点」。两点不一致：① `Spawner` 在本批行 78「平民生成器」、行 92「指挥碉堡生成器」均作「生成器」，本行作「生成点」；② 第二段 `Base` 变体标记未译，而同批行 31 同族的 `Bug Spawner Base` 译「基础型」。建议核对对象定位后改为「巨型构筑者 - 拓殖地生成器（基础）」或「巨型构筑者 - 基础拓殖地生成器」，使「Spawner→生成器」与「Base→基础」两项口径一致；若确认此处 `Base` 无区分意义，请在 note 写明依据。依据：同批 Spawner/Base 译法；队列仅给基础名「巨型构筑者」，变体名无游戏候选。
- 说明：行 31–46 的变体名（Bile Titan、Boomer、Hiveguard 等）队列无候选，本段依据 `catalog-entity-names-factions-draft.csv` 的实体名口径核对，均能对应，未发现错译。

待裁定/待核（本段）：

- **B6（行 42 Warrior Ceiling）**：`Ceiling` 现译「洞顶」。若该生成器实际从洞穴天花板/洞壁生成，「洞顶」可读；若指上限或天花板变体，需二审/实机确认（译稿 note 亦自标待二审）。
- **B7（行 58 Bureau Terminal）**：`Bureau` 在本构建无字符串（按本轮要求未做全量检索），现译「办公终端」。若 `Bureau` 指超级地球行政机构（局/署），可能应作「事务局终端」或保留 `Bureau`；登记待核，与全部无候选内部名称一并交二审。
- **B8（行 56/57 与行 5 的 Activation/Cache）**：三行均用「激活码/储藏箱」，内部自洽；与游戏「访问代码/发射代码/登录码」体系的差异见 B1，建议二审统一裁定后一次性同步。

### 2.3 数据行 61–90（译稿第 62–91 行）

本段 30 行全部逐行读过。队列有候选 6 行（68、72、73、80、84、90）；行 63–67、74–79、85–89 无候选。判定：通过 27 行；建议返工 2 行（A4，行 70/71）；待核 1 行（行 58，B7）；另登记 B9–B12。

| 行 | example_id | 源名称 | 当前译文 | 队列候选/依据 | 判定 |
| --- | --- | --- | --- | --- | --- |
| 61 | enemies/cache_button_left | Cache Button Left | 储藏箱按钮（左） | 无候选 | 通过（左/右标记用括号，与三阵营口径一致） |
| 62 | enemies/cache_interactable_box | Cache Interactable Box | 可互动储藏箱 | 无候选 | 通过 |
| 63 | enemies/il_cannon_crank_vertical | Cannon Crank Vertical | 加农炮垂直曲柄 | 无候选 | 通过（Vertical 前置，与「大型冷却管道」等前置体例一致） |
| 64 | enemies/cape_dispenser | Cape Dispenser | 披肩发放机 | 无候选；CAPE 同版本作「披肩」0x40542c99 | 通过 |
| 65 | enemies/capital_defense_building | Capital Defense Building | 首都防御建筑 | 无候选 | 通过（Capital 三行一致，见 B10） |
| 66 | enemies/capital_defense_pillar | Capital Defense Pillar | 首都防御支柱 | 无候选 | 通过 |
| 67 | enemies/capital_defense_tower | Capital Defense Tower | 首都防御塔 | 无候选 | 通过 |
| 68 | enemies/cargo_container | Cargo Container | 货物集装箱 | full 货物集装箱 0xfe86c989 | 通过 |
| 69 | enemies/cctv_camera | Cctv Camera | 监控摄像头 | 无候选 | 通过（CCTV 意译；如须保留缩写，二审可改「CCTV 摄像头」） |
| 70 | enemies/central_core_hole_plug | Central Core Hole Plug | 中央核心洞封堵 | 无候选 | 建议返工（A4：Plug→封堵体） |
| 71 | enemies/central_core_hole_plug_nav | Central Core Hole Plug Nav | 中央核心洞封堵导航 | 无候选 | 建议返工（A4：Nav 含义） |
| 72 | enemies/bug_darkfluid_backpack | Chemical Backpack - Bug Darkfluid Backpack | 装有化学武器的背包 - 虫族暗液体背包 | base 装有化学武器的背包 0xb6122be8 | 通过（Darkfluid 同版本作「暗液体」） |
| 73 | enemies/chemicals_backpack | Chemical Backpack - Chemicals Backpack | 装有化学武器的背包 - 化学品背包 | base 装有化学武器的背包 0xb6122be8 | 通过 |
| 74 | enemies/il_city_cannon | City Cannon | 行星防御加农炮 | 无本对象候选；note 引同版本任务文本「使用终端抬升行星防御加农炮」0xcb38cfd9 | 通过（采任务文本用语） |
| 75 | enemies/city_cannon_lock | City Cannon Lock | 行星防御加农炮锁定装置 | 无候选 | 通过 |
| 76 | enemies/il_city_cannon_terminal | City Cannon Terminal - City Cannon Terminal | 行星防御加农炮终端 | 无候选 | 通过（两段相同合并） |
| 77 | enemies/city_car | City Car | 城市汽车 | 无候选 | 通过 |
| 78 | enemies/civilian_spawner | Civilian Spawner | 平民生成器 | 无候选；Civilian 同版本作「平民」0x9ba27878 | 通过 |
| 79 | enemies/il_scrambler_battery | Cognitive Disruptor Battery - Scrambler Battery | 感知干扰器电池 - 扰频器电池 | 无本对象候选；两词各有同版本候选 0x6869dcee / 0x6d9d72f8 | 通过 |
| 80 | enemies/cy_factory_world_access_point_icon | Collect Black Box - Factory World Access Point Icon | 收集黑匣子 - 工厂星球接入点图标 | base 收集黑匣子 0xd2b2cd04 | 通过（Factory World 译法见 B9） |
| 81 | enemies/il_collect_black_box_terminal | Collect Black Box Terminal - Collect Black Box Terminal | 黑匣子收集终端 | 无候选 | 通过（两段相同合并） |
| 82 | enemies/collect_data_drop_off | Collect Data Drop Off | 数据收集交付点 | 无候选；Drop Off 依同版本「交付点」0xe9370050 | 通过 |
| 83 | enemies/objective_collect_data_terminal | Collect Data Terminal - Collect Data Terminal | 数据收集终端 | 无候选 | 通过 |
| 84 | enemies/gen_collect_data | Collect Encrypted Hard Drive - Collect Data | 收集加密硬盘 - 收集数据 | base 收集加密硬盘 0xc1edb443 | 通过 |
| 85 | enemies/objective_colony_relay_alarm_light | Colony Relay Alarm Light | 拓殖地中继警报灯 | 无候选；Colony 同版本作「拓殖地」 | 通过 |
| 86 | enemies/objective_colony_relay_terminal | Colony Relay Terminal - Colony Relay Terminal | 拓殖地中继终端 | 无候选 | 通过（两段相同合并） |
| 87 | enemies/objective_colony_relay_tower_light | Colony Relay Tower Light | 拓殖地中继塔灯 | 无候选 | 通过（「中继塔灯」与行 85「中继警报灯」可区分） |
| 88 | enemies/objective_colony_relay_tower_terminal | Colony Relay Tower Terminal | 拓殖地中继塔终端 | 无候选 | 通过（与行 86 以「塔」区分） |
| 89 | enemies/colony_sign_01 | Colony Sign 01 | 拓殖地标牌 01 | 无候选；Sign 同版本有「欢迎标牌」0xb6c981e8 | 通过；编号保留 |
| 90 | enemies/command_bunker | Command Bunker | 指挥碉堡 | full 指挥碉堡 0x0ea99e32（另 0xb0d9d742） | 通过 |

本段问题：

- **A4（行 70/71 `enemies/central_core_hole_plug`、`..._plug_nav`）**：源 `Central Core Hole Plug` / `Central Core Hole Plug Nav`，现译「中央核心洞封堵」「中央核心洞封堵导航」。① `Plug` 是实体堵头/封堵件，译稿 note 自述「按封堵体译」，但译文只写「封堵」，名词性不足，读者会读成动作；建议「中央核心洞封堵体」。② `Nav` 在该对象系列指导航网格（navmesh）版本，译「导航」不成词，建议「中央核心洞封堵体（导航网格）」或按内部标签保留 `Nav`；与行 29「中央核心洞」词根保持一致。依据：译稿 note 自述的译法；同批同类体例（如行 50–52 保留分区字母、行 61 保留方位括号）。

待裁定/待核（本段）：

- **B9（行 80、第 2 批行 82）**：`Factory World` 现译「工厂星球」。本批无候选，既有项目资料（两批译稿外）未见同版本正式简中对照；若游戏内正式名为「工厂世界」或其他，需统改，登记待核。
- **B10（行 65–67）**：`Capital Defense` 现译「首都防御」。三行内部一致；`Capital` 是否为游戏内正式「首都」未能核实（无候选），登记待核；若后续批次出现 `Capital` 其他指代，需回改。
- **B11（行 69）**：`Cctv Camera` 现译「监控摄像头」，属意译（未保留 CCTV 缩写）。可接受；若项目要求保留标识性缩写，可改「CCTV 摄像头」，不影响功能，登记备查。
- **B12（行 71 与行 70）**：`Plug` 与 `Plug Nav` 的区分若改为「封堵体 / 封堵体（导航网格）」，需与行 29「虫族中央核心洞」的组合名同步（见 B5），建议二审一并处理。

### 2.4 数据行 91–110（译稿第 92–111 行）

本段 20 行全部逐行读过，本批 110 行至此覆盖完毕。队列有候选 10 行（94–101、104、105）；其余行无候选。判定：通过 20 行；仅登记 B13、B14。

| 行 | example_id | 源名称 | 当前译文 | 队列候选/依据 | 判定 |
| --- | --- | --- | --- | --- | --- |
| 91 | enemies/command_bunker_side | Command Bunker Side | 指挥碉堡侧面 | 无候选；Bunker 同版本作「指挥碉堡」0x0ea99e32 | 通过 |
| 92 | enemies/cyborg_command_bunker_spawner | Command Bunker Spawner | 指挥碉堡生成器 | 无候选 | 通过（Spawner→生成器，与行 55 对照见 A3） |
| 93 | enemies/command_bunker_top | Command Bunker Top | 指挥碉堡顶部 | 无候选 | 通过 |
| 94 | enemies/artifact_sample_01 | Common Sample - Artifact Sample 01 | 普通样本 - 古物样本 01 | base 普通样本 0x2925099b（另 0xc8db2673） | 通过（note 称 Artifact→古物，未给 ID，见 B13） |
| 95 | enemies/automaton_enemy_sample_01 | Common Sample - Automaton Enemy Sample 01 | 普通样本 - 机器人敌人样本 01 | base 普通样本 0x2925099b | 通过 |
| 96 | enemies/automaton_sample_01 | Common Sample - Automaton Sample 01 | 普通样本 - 机器人样本 01 | base 普通样本 0x2925099b | 通过 |
| 97 | enemies/bio_sample_01 | Common Sample - Bio Sample 01 | 普通样本 - 生物样本 01 | base 普通样本 0x2925099b | 通过 |
| 98 | enemies/bug_enemy_sample_01 | Common Sample - Bug Enemy Sample 01 | 普通样本 - 虫族敌人样本 01 | base 普通样本 0x2925099b | 通过 |
| 99 | enemies/bug_sample_01 | Common Sample - Bug Sample 01 | 普通样本 - 虫族样本 01 | base 普通样本 0x2925099b | 通过 |
| 100 | enemies/illuminate_enemy_sample_01 | Common Sample - Enemy Sample 01 | 普通样本 - 敌人样本 01 | base 普通样本 0x2925099b；faction illuminate | 通过（源无阵营词，未擅加「光能者」；与行 95/98 可区分，见 B14） |
| 101 | enemies/tech_sample_01 | Common Sample - Tech Sample 01 | 普通样本 - 科技样本 01 | base 普通样本 0x2925099b | 通过（note 称 Tech Sample→科技样本，未给 ID，见 B13） |
| 102 | enemies/communications_relay | Communications Relay | 通信中继站 | 无本对象候选；note 引同版本任务文本「通信中继站」0xbb090f3f | 通过 |
| 103 | enemies/computer_tablet | Computer Tablet | 平板电脑 | 无候选 | 通过 |
| 104 | enemies/il_flesh_labs | Condemn Illicit Experiments - Flesh Labs | 谴责非法实验 - 血肉实验室 | base 谴责非法实验 0x35548234 | 通过 |
| 105 | enemies/automaton_super_sample_01 | Confidential Data - Automaton Super Sample 01 | 机密数据 - 机器人超级样本 01 | base 机密数据 0x23e53403（另 0x6977a6e1、0xa6eba814、0xe4d5c424）；Super Sample 0xdc199a0e | 通过 |
| 106 | enemies/cy_control_tower | Control Tower | 控制塔 | 无本对象候选；note 引同版本「控制塔」0x3e7faa0f | 通过 |
| 107 | enemies/control_tower_delivery_drop_off | Control Tower Delivery Drop Off | 控制塔交付点 | 无候选；Drop Off 依「交付点」0xe9370050 | 通过 |
| 108 | enemies/objective_control_tower_terminal | Control Tower Terminal - Control Tower Terminal | 控制塔终端 | 无候选 | 通过（两段相同合并） |
| 109 | enemies/cy_convoy_end_marker | Convoy End Marker | 车队终点标记 | 无候选；Convoy 同版本作「车队」（note 引 0x2e539111「车队目的地」） | 通过 |
| 110 | enemies/cy_obj_asset_cooling_pipe | Cooling Pipe | 冷却管道 | 无候选 | 通过（与第 2 批「大型/中型冷却管道」词根一致） |

待裁定/待核（本段）：

- **B13（行 94、101）**：行 94 note 称 `Artifact` 同版本作「古物」、行 101 note 称 `Tech Sample` 同版本有「科技样本」，均未给出字符串 ID；按本轮「小段、不加载全量索引」的要求未复核。建议二审补 ID 或实机确认；若无法确认，两行按语义暂译交总验收。
- **B14（行 100）**：`illuminate_enemy_sample_01` 的显示源为 `Common Sample - Enemy Sample 01`（无阵营词），现译「普通样本 - 敌人样本 01」忠于源名，且与行 95/98 的「机器人敌人样本/虫族敌人样本」不冲突。若项目要求引用页按阵营补齐（「光能者敌人样本」），需同时改动源名口径，登记备查。

### 2.5 第 1 批小结

| 项目 | 结果 |
| --- | --- |
| 数据行 | 1–110 全部覆盖，逐段核对（2.1–2.4） |
| 通过 | 99 行 |
| 建议返工 | 5 行 / 4 项：A1（行 21 基地照明）、A2（行 30 Destroy 混排）、A3（行 55 生成点/Base）、A4（行 70/71 封堵/Nav） |
| 待裁定/待核 | 14 项：B1–B14 |
| 官方候选采用 | 队列给出的 base/full/variant 候选均与译文一致，未发现错用旧译或非官方名 |
| 编号/变体标记 | 01–03、A/B/C、左/右、Large/Medium/Small、Captive、Ceiling、Tutorial 等均保留，未发现丢失 |
| 重复译名 | 本批 110 条完整译名无完全相同者 |

## 三、第 2 批逐行核对（数据行 1–110）

### 3.1 数据行 1–30（译稿第 2–31 行）

本段 30 行全部逐行读过。队列有候选 8 行（11、23、24、25、26、28、29、30）；其余行无候选。判定：通过 22 行；建议返工 2 行（A5，行 13/14）；待核 6 行（8、9、10、12、21、26）。

| 行 | example_id | 源名称 | 当前译文 | 队列候选/依据 | 判定 |
| --- | --- | --- | --- | --- | --- |
| 1 | enemies/cy_obj_asset_cooling_pipe_assembly_site | Cooling Pipe Assembly Site | 冷却管道组装场 | 无候选；Assembly 依同版本「组装」 | 通过（与第 1 批「组装场」体例一致） |
| 2 | enemies/cy_obj_asset_cooling_pipe_large | Cooling Pipe Large | 大型冷却管道 | 无候选 | 通过（尺寸词前置，与第 1 批「大型冷却管道」无冲突） |
| 3 | enemies/cy_obj_asset_cooling_pipe_medium | Cooling Pipe Medium | 中型冷却管道 | 无候选 | 通过 |
| 4 | enemies/cyborg_cooling_structure | Cooling Tower - Cooling Structure | 冷却塔 - 冷却结构 | 无候选 | 通过（两段分别指塔体与结构件） |
| 5 | enemies/cy_obj_asset_cooling_valve | Cooling Valve | 冷却阀 | 无候选 | 通过 |
| 6 | enemies/cy_core_production_button | Core Production Button | 核心生产按钮 | 无候选 | 通过 |
| 7 | enemies/il_crashed_harvester | Crashed Harvester | 坠毁猎杀器 | 无候选；Harvester 同版本作「猎杀器」0x24bb3f2d | 通过 |
| 8 | enemies/cryo_chamber | Cryo Chamber | 低温室 | 无候选 | 待核（B15：Cryo 译法） |
| 9 | enemies/cryo_pod | Cryo Pod | 低温舱 | 无候选 | 待核（B15） |
| 10 | enemies/cryo_rocket | Cryo Rocket | 低温火箭 | 无候选 | 待核（B15） |
| 11 | enemies/bug_tcs_02 | Deactivate Termicide Tower - Bug TCS 02 | 关闭灭虫终结塔 - 虫族 TCS 02 | base 关闭灭虫终结塔 0xe9bb27d3 | 通过；TCS 02 编号与「虫族」保留 |
| 12 | enemies/debug_store_screen | Debug Store Screen | 调试商店屏幕 | 无候选 | 待核（B16：Store 含义） |
| 13 | enemies/defend_horde_silo | Defend Horde Silo | 防守虫潮发射井 | 无候选；同版本「BUG HORDE」作「虫族群袭」、「Defend Battery Silo」作「保卫电池舱」 | 建议返工（A5） |
| 14 | enemies/defend_horde_terminal | Defend Horde Terminal - Defend Horde Terminal | 防守虫潮终端 | 无候选；同上 | 建议返工（A5） |
| 15 | enemies/gen_delivery_drop_off | Delivery Drop Off | 交付点 | 无候选；Drop Off 同版本作「交付点」0xe9370050 | 通过 |
| 16 | enemies/delivery_drop_off_upload | Delivery Drop Off Upload | 交付点上传 | 无候选 | 通过 |
| 17 | enemies/il_delivery_dropoff_blackbox | Delivery Dropoff Blackbox | 黑匣子交付点 | 无候选；Blackbox 0x7d3c7c39 | 通过（语序按中文调整） |
| 18 | enemies/gen_delivery_location | Delivery Location | 交付地点 | 无候选 | 通过（与行 15「交付点」区分） |
| 19 | enemies/deploy_flag_area_marker | Deploy Flag Area Marker | 部署旗帜区域标记 | 无候选；Deploy 同版本作「部署」、Flag 作「旗帜」 | 通过 |
| 20 | enemies/deploy_flag_area_marker_bot_base | Deploy Flag Area Marker Bot Base | 部署旗帜区域标记（机器人基地） | 无候选 | 通过（变体加括号，可区分） |
| 21 | enemies/deploy_flag_area_marker_bug_hive | Deploy Flag Area Marker Bug Hive | 部署旗帜区域标记（虫族巢穴） | 无候选 | 待核（B18：Hive 用词） |
| 22 | enemies/deploy_flag_area_marker_tut_intro | Deploy Flag Area Marker Tut Intro | 部署旗帜区域标记（教程开场） | 无候选 | 通过（与行 44「教程开场任务」一致） |
| 23 | enemies/gen_seismic_probe | Deploy Seismic Probe - Seismic Probe | 部署地震探测仪 - 地震探测仪 | base 部署地震探测仪 0x2f45aeaa；variant 地震探测仪 0x135cf4fc、0x8c4f940b | 通过 |
| 24 | enemies/cy_destroy_control_tower | Destroy Air Base Control Tower - Destroy Control Tower | 摧毁航空基地控制塔 - 摧毁控制塔 | base 摧毁航空基地控制塔 0x6245006f | 通过（Air Base 与行 29 同译「航空基地」） |
| 25 | enemies/cy_destroy_command_bunker | Destroy Automaton Command Bunker - Destroy Command Bunker | 摧毁机器人指挥碉堡 - 摧毁指挥碉堡 | base 摧毁机器人指挥碉堡 0x85dd3f76；variant 摧毁指挥碉堡 0xf3351bde | 通过 |
| 26 | enemies/cy_shutdown_grinder | Destroy Bio-processors - Shutdown Grinder | 摧毁生物处理器 - 关闭研磨机 | base 摧毁生物处理器 0x3f57eae3 | 待核（B17：Shutdown 语义） |
| 27 | enemies/objective_destroy_communication_terminal | Destroy Communication Terminal - Destroy Communication Terminal | 摧毁通信终端 | 无候选 | 通过（两段相同合并） |
| 28 | enemies/content/objectives/obj_cyborgs/cyborg_orbital_cannon/cy_orbital_cannon | Destroy Counter-orbital Cannon - Orbital Cannon | 摧毁反轨道加农炮 - 轨道加农炮 | base 摧毁反轨道加农炮 0x01ede324 | 通过 |
| 29 | enemies/cy_destroy_airbase | Destroy Dropships - Destroy Airbase | 摧毁运输舰 - 摧毁航空基地 | base 摧毁运输舰 0xdd3db6a8 | 通过 |
| 30 | enemies/bug_purge_hatchery | Destroy Eggs - Bug Purge Hatchery | 摧毁虫卵 - 虫族清除孵化场 | base 摧毁虫卵 0x67bbd785 | 通过 |

本段问题：

- **A5（行 13/14 `enemies/defend_horde_silo`、`enemies/defend_horde_terminal`）**：源 `Defend Horde Silo` / `Defend Horde Terminal`，现译「防守虫潮发射井」「防守虫潮终端」。同版本游戏简中两处用词均不同：`Defend Battery Silo 01/02/03` 作「保卫电池舱01/02/03」（0x15b0bd84 等），`BUG HORDE` 作「虫族群袭」（0x5d1faae6）、`Automaton Horde` 作「机器人群袭」（0xb082311e）。同批第 2 批行 14 与行 13 内部一致，但与官方不一致。建议按官方改为「保卫……群袭……」结构（如「保卫群袭发射井」「保卫群袭终端」）；若「Horde」在此指虫潮而非波次名，需在 note 说明并交二审裁定。依据：同版本上述三串；译稿 note 亦自标「Horde 暂按虫潮，待二审」。

待裁定/待核（本段）：

- **B15（行 8、9、10 Cryo 系列）**：现译「低温室/低温舱/低温火箭」。三行内部一致（Chamber→室、Pod→舱），但 `Cryo` 在游戏简中是否作「低温」还是「冷冻」本轮无候选可核（按本轮不加载全量索引）；若游戏另有正式用词（如「冷冻休眠舱」），需三行同步。
- **B16（行 12 Debug Store Screen）**：`Store` 可指商店或存储。若为编辑器调试用「商店」界面（超级商店）则「调试商店屏幕」正确；若指数据存储则为「存储」。现译按商店处理，登记待核。
- **B17（行 26 Shutdown Grinder）**：`Shutdown` 现译「关闭」。若该对象为「已关闭的研磨机」状态变体，应作「关闭状态研磨机」或「已关闭研磨机」；若为任务动作名，则「关闭研磨机」可保留。该行为 `Destroy Bio-processors` 的目标变体，倾向状态/目标名，建议与第 1 批「Bug Destroy Stratagem Blocker」的标签口径一并裁定。
- **B18（行 21 Bug Hive）**：`Hive` 现译「巢穴」，同批行 74「Hive World」译「虫巢世界」，第 1 批「Bug Hole」译「虫穴」。Hive 的「巢穴/虫巢」用词需统一；建议 Hive World 与 Hive 同根（如「虫巢」），登记待裁定。

### 3.2 数据行 31–60（译稿第 32–61 行）

本段 30 行全部逐行读过。队列有候选 16 行（33–36、38、39、43–49、57、58、60）。判定：通过 25 行；待核 5 行（37、44、48、49、55）；无建议返工项。

| 行 | example_id | 源名称 | 当前译文 | 队列候选/依据 | 判定 |
| --- | --- | --- | --- | --- | --- |
| 31 | enemies/cy_destroy_factories | Destroy Factories | 摧毁工厂 | 无候选 | 通过 |
| 32 | enemies/cy_objective_destroy_factory_terminal | Destroy Factory Terminal - Destroy Factory Terminal | 摧毁工厂终端 | 无候选 | 通过（两段相同合并） |
| 33 | enemies/cy_destroy_fuel | Destroy Fuel Reserves - Destroy Fuel | 销毁燃料储备 - 销毁燃料 | base 销毁燃料储备 0x02b0f1b4 | 通过（官方动词「销毁」优先；见 B24） |
| 34 | enemies/gen_destroy_research_station | Destroy Rogue Research Station - Destroy Research Station | 摧毁叛变科研站 - 摧毁科研站 | base 摧毁叛变科研站 0xf2a20ae2 | 通过 |
| 35 | enemies/cy_destroy_ammo | Destroy Stockpiled Ammunition - Destroy Ammo | 摧毁库存弹药 - 摧毁弹药 | base 摧毁库存弹药 0xcb4ecd2b | 通过（与第 1 批「弹药储备」用词差异见 B2） |
| 36 | enemies/cy_destroy_communication | Destroy Transmission Network - Destroy Communication | 摧毁传输网络 - 摧毁通信 | base 摧毁传输网络 0xfb9027ca | 通过（与行 27 通信终端非同一对象，已区分） |
| 37 | enemies/se_destroyer_supportcannon_missile_launcher | Destroyer Supportcannon Missile Launcher | 驱逐舰支援加农炮导弹发射器 | 无候选 | 待核（B19：断句/层级） |
| 38 | enemies/cy_detector_tower | Detector Tower | 探测塔 | full 探测塔 0xa3a58ef0 | 通过 |
| 39 | enemies/cy_destroy_detector_tower | Detector Tower - Destroy Detector Tower | 探测塔 - 摧毁探测塔 | base 探测塔 0xa3a58ef0 | 通过 |
| 40 | enemies/door_01 | Door 01 | 门 01 | 无候选 | 通过（与行 94「大门 01」以门/大门区分） |
| 41 | enemies/door_light | Door Light | 门灯 | 无候选 | 通过（与行 96「大门灯 01」区分） |
| 42 | enemies/drone_camera | Drone Camera | 无人机摄像头 | 无候选 | 通过 |
| 43 | enemies/tut_intro_mission | Earn Your Helldiver Cape - Tut Intro Mission | 努力赢得绝地潜兵披肩 - 教程开场任务 | base 努力赢得绝地潜兵披肩 0x40542c99 | 通过 |
| 44 | enemies/bug_assassinate_striders | Eliminate Bile Titan - Bug Assassinate Striders | 消灭吐酸泰坦 - 虫族刺杀 Striders | base 消灭吐酸泰坦 0x1106b59e | 待核（B20：Striders 指代） |
| 45 | enemies/bug_assassinate_commander | Eliminate Brood Commander - Bug Assassinate Commander | 消灭虫族指挥官 - 虫族刺杀指挥官 | base 消灭虫族指挥官 0x39611ee3 | 通过 |
| 46 | enemies/bug_assassinate_chargers | Eliminate Charger - Bug Assassinate Chargers | 消灭强袭虫 - 虫族刺杀强袭虫 | base 消灭强袭虫 0xb64588df | 通过（复数不强译） |
| 47 | enemies/cy_assassinate_devastator | Eliminate Devastator - Assassinate Devastator | 消灭蹂躏者 - 刺杀蹂躏者 | base 消灭蹂躏者 0x2493d364 | 通过 |
| 48 | enemies/cy_assassinate_fabricator | Eliminate Factory Strider - Assassinate Fabricator | 消灭移动工厂 - 刺杀 Fabricator | base 消灭移动工厂 0x43f25767 | 待核（B21：Fabricator 与官方「构筑者」） |
| 49 | enemies/cy_assassinate_lt | Eliminate Hulk - Assassinate Lt | 消灭巨型者 - 刺杀 Lt | base 消灭巨型者 0x7223d202 | 待核（B22：Lt→中尉） |
| 50 | enemies/embryo_01 | Embryo 01 | 胚胎 01 | 无候选 | 通过；编号保留 |
| 51 | enemies/embryo_01_cluster_x6 | Embryo 01 Cluster X6 | 胚胎 01 集群 X6 | 无候选 | 通过；代号 X6 保留 |
| 52 | enemies/embryo_01_cluster_x6_destroyed | Embryo 01 Cluster X6 Destroyed | 胚胎 01 集群 X6（已摧毁） | 无候选 | 通过（状态变体加括号，与三阵营「（捕获）」体例一致） |
| 53 | enemies/emplacement_hmg | Emplacement HMG | HMG 炮台 | 无候选；Emplacement 同版本「防空炮台」作「炮台」 | 通过（HMG 缩写保留） |
| 54 | enemies/emplacement_mg | Emplacement MG | MG 炮台 | 无候选 | 通过 |
| 55 | enemies/encounter_ship_landed_door_shield | Encounter Ship Landed Door Shield | 遭遇飞船降落舱门护盾 | 无候选 | 待核（B23：语序/语义） |
| 56 | enemies/cy_energy_core_station | Energy Core Station | 能量核心站 | 无候选 | 通过 |
| 57 | enemies/cy_kill | Eradicate Automaton Forces - Kill | 彻底消灭机器人部队 - 击杀 | base 彻底消灭机器人部队 0x17482b4e | 通过 |
| 58 | enemies/bug_tcs_02_destroy_eggs | Eradicate Mutated Nests - Bug TCS 02 Destroy Eggs | 彻底摧毁变异巢穴 - 虫族 TCS 02 摧毁虫卵 | base 彻底摧毁变异巢穴 0x03e983cd | 通过 |
| 59 | enemies/escape_pod | Escape Pod | 逃生舱 | 无候选；同版本有「上传逃生舱的数据」 | 通过 |
| 60 | enemies/gen_military_uplink | Establish Communication Uplink - Military Uplink | 建立通信上行链路 - 军用上行链路 | base 建立通信上行链路 0xfe6e4d1c | 通过 |

待裁定/待核（本段）：

- **B19（行 37 Destroyer Supportcannon Missile Launcher）**：现译「驱逐舰支援加农炮导弹发射器」。`Destroyer` 依「超级驱逐舰」取「驱逐舰」；`Supportcannon` 为连写内部部件名，现按「支援加农炮」拆译；`Missile Launcher` 导弹发射器。断句层级无法从名称确认（是「驱逐舰的支援加农炮导弹发射器」还是「驱逐舰支援加农炮的导弹发射器」），登记待裁定；若编辑器内可见父对象，可按父对象补「的」。
- **B20（行 44 Striders）**：`Bug Assassinate Striders` 中 `Striders` 保留英文。三阵营一审口径允许保留内部标签（Strider 在「Bile Titan - Strider」中即保留），但此处阵营为 terminids 而 Striders 属机器人单位名（纵步者）疑点，且译稿 note 自标「未能确认对应实体」。建议二审确认 `Striders` 指虫族生成器目标还是内部标签；若确认对应「纵步者」，应改「虫族刺杀纵步者」。
- **B21（行 48 Fabricator）**：`Assassinate Fabricator` 保留英文。同批行 77–81 的 `Fabricator` 均译「构筑者」（0x3d58e32f），本行 note 解释为与建筑「构筑者」同名不同物（指移动工厂目标）。若属内部标签，保留英文符合三阵营口径；若按官方实体名，应作「刺杀构筑者」。两种口径只能选一，且需与行 77–81 一致，登记待裁定。
- **B22（行 49 Lt）**：`Assassinate Lt` 保留英文。三阵营译稿把 `lieutenant` 译「中尉」（如「中尉旗帜」`enemies/lieutenant_flag`），`Lt` 为 Lieutenant 缩写；若指同一兵种，建议「刺杀中尉」，否则保留 `Lt` 并说明。登记待裁定。
- **B23（行 55 Encounter Ship Landed Door Shield）**：现译「遭遇飞船降落舱门护盾」。`Landed` 为状态（已降落），`Door Shield` 为舱门护盾；现译语序读作「降落舱门」，像是舱门类型。建议「遭遇飞船（已降落）舱门护盾」或「已降落遭遇飞船舱门护盾」，登记待核。
- **B24（行 33）**：`Destroy Fuel Reserves` 官方串作「销毁燃料储备」（0x02b0f1b4），与其余行「摧毁」并存。属官方用词差异，按官方优先保留；建议二审确认同屏并列时不会被视为两套动词。

### 3.3 数据行 61–90（译稿第 62–91 行）

本段 30 行全部逐行读过。队列有候选 9 行（63、69、70、71、76–80 的基础名）；其余行无候选。判定：通过 15 行；建议返工 4 行（A6，行 64–67）；待核 11 行（71、70、76–80、82–84、90）。

| 行 | example_id | 源名称 | 当前译文 | 队列候选/依据 | 判定 |
| --- | --- | --- | --- | --- | --- |
| 61 | enemies/gen_evacuate_button | Evacuate Button | 疏散按钮 | 无候选；Evacuate 同版本作「疏散」 | 通过 |
| 62 | enemies/objective_evacuate_civilians_main_terminal | Evacuate Civilians Main Terminal - Evacuate Civilians Main Terminal | 疏散平民主终端 | 无候选；Civilian 0x9ba27878 | 通过（两段相同合并） |
| 63 | enemies/gen_evacuate_civilians | Evacuate Priority Citizens - Evacuate Civilians | 疏散优先级公民 - 疏散平民 | base 疏散优先级公民 0xb55c223f | 通过 |
| 64 | enemies/il_weather_device_battery | Exospire Battery - Weather Device Battery | Exospire 电池 - 天气装置电池 | 无本对象候选；但同版本 `DESTROY EXOSPIRE` 作「摧毁异界尖塔」0x3038c257 | 建议返工（A6） |
| 65 | enemies/il_obj_asset_weather_device_core | Exospire Core - Weather Device Core | Exospire 核心 - 天气装置核心 | 无本对象候选；同版本 `DISRUPT EXOSPIRE CORE` 作「破坏异界尖塔核心」0x181b80ff | 建议返工（A6） |
| 66 | enemies/il_obj_asset_weather_device_generic_shield | Exospire Shield - Weather Device Generic Shield | Exospire 护盾 - 天气装置通用护盾 | 无本对象候选；同上 | 建议返工（A6） |
| 67 | enemies/il_weather_device_tower | Exospire Tower - Weather Device Tower | Exospire 塔 - 天气装置塔 | 无本对象候选；同上 | 建议返工（A6） |
| 68 | enemies/exploration_reward_generic | Exploration Reward Generic | 探索奖励（通用） | 无候选 | 通过（Generic→通用，括号与三阵营体例一致） |
| 69 | enemies/canister | Explosive Barrel - Canister | 爆炸桶 - 罐体 | base 爆炸桶 0x6c601eb7 | 通过（Canister→罐体，与桶区分） |
| 70 | enemies/habs_barrel_fuel | Explosive Barrel - Habs Barrel Fuel | 爆炸桶 - 居住区燃料桶 | base 爆炸桶 0x6c601eb7 | 待核（B27：Habs） |
| 71 | enemies/bug_kill | Exterminate Terminids - Bug Kill | 消灭终结族 - 虫族击杀 | base 消灭终结族 0x8e9a2218 | 待核（B25：虫族/终结族） |
| 72 | enemies/extract_civilians_rescue_point | Extract Civilians Rescue Point | 撤离平民救援点 | 无候选 | 通过（Extract 作「撤离」，与 Evacuate「疏散」区分） |
| 73 | enemies/objective_extract_oil_hive_world_terminal | Extract Oil Hive World Terminal - Extract Oil Hive World Terminal | 虫巢世界原油提取终端 | 无候选 | 通过（两段相同合并；Hive World 见 B18） |
| 74 | enemies/objective_extract_oil_hive_world_valve | Extract Oil Hive World Valve | 虫巢世界原油提取阀 | 无候选 | 通过 |
| 75 | enemies/cy_extract_organic_soup_terminal | Extract Organic Soup Terminal - Extract Organic Soup Terminal | 提取有机浓汤终端 | 无候选 | 通过（两段相同合并） |
| 76 | enemies/spawner_factory_conscript_airborne | Fabricator - Spawner Factory Conscript Airborne | 构筑者 - 空降征召兵型 | base 构筑者 0x3d58e32f | 待核（B26：Conscript） |
| 77 | enemies/spawner_factory_conscript_assault | Fabricator - Spawner Factory Conscript Assault | 构筑者 - 突击征召兵型 | base 构筑者 0x3d58e32f | 待核（B26） |
| 78 | enemies/spawner_factory_conscript_base | Fabricator - Spawner Factory Conscript Base | 构筑者 - 基础征召兵型 | base 构筑者 0x3d58e32f | 待核（B26） |
| 79 | enemies/spawner_factory_conscript_phalanx | Fabricator - Spawner Factory Conscript Phalanx | 构筑者 - 方阵征召兵型 | base 构筑者 0x3d58e32f | 待核（B26） |
| 80 | enemies/spawner_factory_conscript_standard | Fabricator - Spawner Factory Conscript Standard | 构筑者 - 标准征召兵型 | base 构筑者 0x3d58e32f | 待核（B26） |
| 81 | enemies/cy_factory_world_gate_icon | Factory World Gate Icon | 工厂星球大门图标 | 无候选 | 通过（与第 1 批行 80 同译「工厂星球」；见 B9） |
| 82 | enemies/cy_filling_station | Filling Station | 加油站 | 无候选 | 待核（B28） |
| 83 | enemies/cy_filling_station_barrel | Filling Station Barrel | 加油站油桶 | 无候选 | 待核（B28） |
| 84 | enemies/objective_filling_station_terminal | Filling Station Terminal - Filling Station Terminal | 加油站终端 | 无候选 | 待核（B28） |
| 85 | enemies/carry_flag | Flag - Carry Flag | 旗帜 - 携带旗帜 | base 旗帜 0xa29d1fbf | 通过 |
| 86 | enemies/flag_hanging_01 | Flag Hanging 01 | 悬挂旗帜 01 | 无候选 | 通过；编号保留 |
| 87 | enemies/flag_hanging_02 | Flag Hanging 02 | 悬挂旗帜 02 | 无候选 | 通过 |
| 88 | enemies/flag_wall_01 | Flag Wall 01 | 墙面旗帜 01 | 无候选 | 通过 |
| 89 | enemies/fleet_ship_01 | Fleet Ship 01 | 舰队舰船 01 | 无候选 | 通过；编号保留 |
| 90 | enemies/gen_footage_volume | Footage Volume | 拍摄区域 | 无候选；同版本 `EXTRACT WITH FOOTAGE` 作「带录像撤离」 | 待核（B29：Footage→录像） |

本段问题：

- **A6（行 64–67 `il_weather_device_battery`/`_core`/`_generic_shield`/`il_weather_device_tower`）**：译稿把 `Exospire` 当作「无同版本简中候选」的内部造名并整段保留英文，但同版本游戏有官方串：`DESTROY EXOSPIRE` →「摧毁异界尖塔」（0x3038c257）、`DISRUPT EXOSPIRE CORE` →「破坏异界尖塔核心」（0x181b80ff），且 `SPIRE` 系列同版本作「尖塔」（`DESTROY GAZER SPIRE`→「摧毁凝视者尖塔」0x460f9151）。因此 `Exospire` 的官方简中名为「异界尖塔」，四行应改为：
  - 行 64：`异界尖塔电池 - 天气装置电池`
  - 行 65：`异界尖塔核心 - 天气装置核心`
  - 行 66：`异界尖塔护盾 - 天气装置通用护盾`（另见下）
  - 行 67：`异界尖塔 - 天气装置塔`（首段已含「塔」，避免「异界尖塔塔」）
- A6 附加（行 66 Shield）：游戏内 `DISRUPT SHIELD GENERATOR` 作「破坏防护罩生成装置」（0x3cfba94f），`Shield` 在设施语境多作「防护罩」而非「护盾」。若本对象为防护罩发生装置，建议「异界尖塔防护罩 - 天气装置通用防护罩」；与军械「护盾」区分，登记待裁定。

待裁定/待核（本段）：

- **B25（行 71 及两批多行）**：`Bug` 译「虫族」、`Terminids` 译「终结族」，两套阵营称谓并存（第 1 批约 30 行用「虫族」，本行用「终结族」）。游戏正式阵营名应为「终结族」；「虫族」是否作为内部 `Bug` 标签的固定译法，需项目裁定。若统一为「终结族」，两批涉及 `Bug` 的行需整批同步（约 30+ 行），建议二审前先定。
- **B26（行 76–80）**：`Conscript` 本批译「征召兵」，但 `catalog-entity-names-factions-draft.csv` 把 Conscript 模型后缀译作「装甲兵」（其一审 B3 已指出与官方 `Trooper`=「装甲兵」重名）。同一 Conscript 两套译法，建议统一为「征召兵」并回头同步 factions 稿，或由负责人定夺；本批暂不判错。
- **B27（行 70 及行 104/105）**：`Habs` 译「居住区」，同行 `Habs Forklift 01`「居住区叉车 01」、`Habs Lamp Wall 01`「居住区灯具墙 01」。`Habs` 疑为超级地球居住舱/居住模块内部简称；「居住区」可读，但若游戏内另有「居住舱」正式用词，需三行同步。登记待核。
- **B28（行 82–84）**：`Filling Station` 译「加油站」。机器人的 `Filling Station` 更可能是燃料加注站（弹药/燃料补给），「加油站」偏民用车辆语境；若对象为机器人燃料补给设施，建议「加注站」或「燃料补给站」。登记待裁定。
- **B29（行 90 Footage Volume）**：`Footage` 同版本作「录像」（`EXTRACT WITH FOOTAGE`→「带录像撤离」0xf53b018e），`Volume` 为编辑器触发体积。现译「拍摄区域」未用官方词；建议「录像区域」或「录像触发区域」，登记待裁定。

### 3.4 数据行 91–110（译稿第 92–111 行）

本段 20 行全部逐行读过，第 2 批 110 行至此覆盖完毕。队列有候选 6 行（91、96、97、98、102、109）。判定：通过 16 行；待核 4 行（92、103、104、107）。

| 行 | example_id | 源名称 | 当前译文 | 队列候选/依据 | 判定 |
| --- | --- | --- | --- | --- | --- |
| 91 | enemies/carry_battery_core | Fusion Battery - Carry Battery Core | 聚变电池 - 携带电池核心 | base 聚变电池 0x10b89e2c | 通过 |
| 92 | enemies/galactic_campaign_interact_point | Galactic Campaign Interact Point | 银河战役互动点 | 无候选；note 引同版本「银河战争」 | 待核（B30） |
| 93 | enemies/gate_01 | Gate 01 | 大门 01 | 无候选 | 通过（与行 40「门 01」区分） |
| 94 | enemies/gate_02 | Gate 02 | 大门 02 | 无候选 | 通过；编号保留 |
| 95 | enemies/gate_light_01 | Gate Light 01 | 大门灯 01 | 无候选 | 通过（与行 41「门灯」区分） |
| 96 | enemies/Gazer | Gazer - Turret 01 | 凝视者 - 炮塔 01 | base 凝视者 0x0a112583 | 通过；编号保留 |
| 97 | enemies/turret_tactical_obj | Gazer Spire - Turret Tactical Obj | 凝视者尖塔 - 炮塔战术目标 | base 凝视者尖塔 0x819127d6 | 通过（Tactical Obj 展开为战术目标） |
| 98 | enemies/generator | Generator | 发电机 | full 发电机 0x020aa333 | 通过 |
| 99 | enemies/grinder | Grinder | 研磨机 | 无候选 | 通过（与行 26「研磨机」一致） |
| 100 | enemies/objective_grinder_terminal | Grinder Terminal - Grinder Terminal | 研磨机终端 | 无候选 | 通过（两段相同合并） |
| 101 | enemies/cyborg_gunship_spawner | Gunship Fabricator - Gunship Spawner | 炮舰构筑者 - 炮舰生成器 | 无本对象候选；Fabricator 0x3d58e32f、炮舰设施 0x3d628c07 | 通过（构筑者/生成器与官方一致；对照 A3） |
| 102 | enemies/cy_destroy_gunship | Gunship Facility - Destroy Gunship | 炮舰设施 - 摧毁炮舰 | base 炮舰设施 0x3d628c07 | 通过 |
| 103 | enemies/habs_forklift_01 | Habs Forklift 01 | 居住区叉车 01 | 无候选 | 待核（B27） |
| 104 | enemies/habs_lamp_wall_01 | Habs Lamp Wall 01 | 居住区灯具墙 01 | 无候选 | 待核（B27） |
| 105 | enemies/cy_obj_asset_hack_turrets_dropoff | Hack Turrets Dropoff | 骇入炮塔交付点 | 无候选；Dropoff 依「交付点」0xe9370050 | 通过 |
| 106 | enemies/cy_obj_asset_hack_turrets_terminal | Hack Turrets Terminal - Hack Turrets Terminal | 骇入炮塔终端 | 无候选 | 通过（两段相同合并） |
| 107 | enemies/hangar_basic_customisation | Hangar Basic Customisation | 机库基础定制 | 无候选 | 待核（B31：是否分类名） |
| 108 | enemies/hangar_diagonal_elevator_01 | Hangar Diagonal Elevator 01 | 机库斜向升降机 01 | 无候选 | 通过；编号保留 |
| 109 | enemies/harvester | Harvester | 猎杀器 | full 猎杀器 0x24bb3f2d | 通过 |
| 110 | enemies/hazard_vent_01 | Hazard Vent 01 | 危险排气口 01 | 无候选 | 通过（Vent 排气口；编号保留） |

待裁定/待核（本段）：

- **B30（行 92 Galactic Campaign Interact Point）**：`Galactic` 现译「银河」；同版本银河战争系统（Galactic War）作「银河战争」。若本对象是银河战争地图上的互动点，建议「银河战争互动点」；若 `Campaign` 另有所指，需保留「战役」。登记待裁定。
- **B31（行 107 Hangar Basic Customisation）**：`Customisation` 现译「定制」。若为编辑器机库分类名（自定义项），可译「机库基础自定义」；若指飞船机库的改装项，「定制」可读。现译可接受，登记备查。
- 说明：行 101 的 `Fabricator→构筑者`、`Spawner→生成器` 与官方串（0x3d58e32f「构筑者」）一致，可作为行 55（A3）的对照依据。

### 3.5 第 2 批小结

| 项目 | 结果 |
| --- | --- |
| 数据行 | 1–110 全部覆盖，逐段核对（3.1–3.4） |
| 通过 | 78 行 |
| 建议返工 | 6 行 / 2 项：A5（行 13/14 防守虫潮）、A6（行 64–67 Exospire） |
| 待核/待裁定 | 26 行次、B15–B32 共 18 项 |
| 官方候选采用 | 队列给出的 base/full/variant 候选均与译文一致；未发现旧译或非官方名（Exospire 属漏用官方串，见 A6） |
| 编号/变体标记 | 01/02、X6、A/B/C、Large/Medium、HMG/MG、TCS 02、（已摧毁）等保留，未发现丢失 |
| 重复译名 | 本批 110 条完整译名无完全相同者 |

## 四、明确问题汇总（建议返工）

以下 6 项为可定位的错译或与同版本官方简中不一致，建议返工后二审；均附源名称、批次、行号与依据。

### A1. 第 1 批行 21 `enemies/base_light_01_head` —— 「基地照明 01 灯头」缺中心词

- 源名称：`Base Light 01 Head`；现译：`基地照明 01 灯头`。
- 问题：Light 在本批作「警报灯」「夜灯」「照明灯」，本行「基地照明」缺「灯」，「基地照明 01」易被读成照明系统编号。
- 建议：`基地照明灯 01 灯头` 或 `基地灯 01 灯头`；编号 01 保留。
- 依据：同批 Light 译法（行 6、12、13、19）。

### A2. 第 1 批行 30 `enemies/bug_destroy_stratagem_blocker` —— 「虫族 Destroy 战略配备屏蔽装置」中英混排

- 源名称：`Bug Destroy Stratagem Blocker`；现译：`虫族 Destroy 战略配备屏蔽装置`。
- 问题：同批行 47 `Bug Stratagem Blocker` 译「虫族战略配备屏蔽装置」；两批其余 `Destroy` 均译「摧毁」，仅本行保留英文，形成中英混排且无法按「摧毁」归并。
- 建议：`虫族摧毁战略配备屏蔽装置`；若确需保留内部标签，按全批 English 标签统一口径处理并在第五节登记，不宜单行混排。
- 依据：同批 Destroy 译法；译稿 note 自标「待二审」。

### A3. 第 1 批行 55 `enemies/colony_spawner_base` —— 「巨型构筑者 - 拓殖地生成点」Spawner/Base 不一致

- 源名称：`Bulk Fabricator - Colony Spawner Base`；现译：`巨型构筑者 - 拓殖地生成点`。
- 问题：① `Spawner` 在本批作「生成器」（行 78、92 及第 2 批行 101），本行作「生成点」；② 第二段 `Base` 变体标记未译，而第 1 批行 31 `Bug Spawner Base` 译「基础型」。
- 建议：核对对象定位后改为 `巨型构筑者 - 拓殖地生成器（基础）` 或 `巨型构筑者 - 基础拓殖地生成器`；若 `Base` 确无区分意义，请在 note 写明依据。
- 依据：同批 Spawner/Base 译法；队列仅给基础名「巨型构筑者」0x26683cae。

### A4. 第 1 批行 70/71 `central_core_hole_plug` / `_nav` —— 「封堵」「封堵导航」名词性不足

- 源名称：`Central Core Hole Plug` / `Central Core Hole Plug Nav`；现译：`中央核心洞封堵` / `中央核心洞封堵导航`。
- 问题：`Plug` 为实体堵头/封堵件，译稿 note 自述「按封堵体译」但译文缺「体」；`Nav` 指导航网格版本，译「导航」不成词。
- 建议：`中央核心洞封堵体` / `中央核心洞封堵体（导航网格）`（或保留 `Nav`）；与行 29「虫族中央核心洞」词根统一（见 B5）。
- 依据：译稿 note；同批括号/方位标记体例（行 50–52、61）。

### A5. 第 2 批行 13/14 `defend_horde_silo` / `defend_horde_terminal` —— 「防守虫潮」与官方用词不一致

- 源名称：`Defend Horde Silo` / `Defend Horde Terminal`；现译：`防守虫潮发射井` / `防守虫潮终端`。
- 问题：同版本 `Defend Battery Silo 01/02/03` 作「保卫电池舱01/02/03」（0x15b0bd84 等），`BUG HORDE` 作「虫族群袭」（0x5d1faae6）、`Automaton Horde` 作「机器人群袭」（0xb082311e）；「防守」「虫潮」两词均与官方不一致。
- 建议：按官方改为「保卫……群袭……」结构（如 `保卫群袭发射井`、`保卫群袭终端`）；若 `Horde` 在此确指虫潮波次，请在 note 说明并交二审裁定。
- 依据：同版本上述三个字符串；译稿 note 自标「待二审」。

### A6. 第 2 批行 64–67 `Exospire` 系列 —— 漏用官方简中「异界尖塔」

- 源名称：`Exospire Battery / Core / Shield / Tower - Weather Device ...`；现译：`Exospire 电池 / 核心 / 护盾 / 塔 - 天气装置 ...`。
- 问题：译稿称「Exospire 无同版本简中候选」并整段保留英文，但同版本存在官方串：`DESTROY EXOSPIRE`→「摧毁异界尖塔」（0x3038c257）、`DISRUPT EXOSPIRE CORE`→「破坏异界尖塔核心」（0x181b80ff）；`SPIRE` 系列同版本作「尖塔」（`DESTROY GAZER SPIRE`→「摧毁凝视者尖塔」0x460f9151）。
- 建议：
  - 行 64：`异界尖塔电池 - 天气装置电池`
  - 行 65：`异界尖塔核心 - 天气装置核心`
  - 行 66：`异界尖塔护盾 - 天气装置通用护盾`（Shield 官方多作「防护罩」，见 B32）
  - 行 67：`异界尖塔 - 天气装置塔`（避免「异界尖塔塔」）
- 依据：上述官方字符串；三处均为 25480438 同版本数据。

## 五、待裁定与待核项

以下 32 项按性质分列；均不据此判错，需二审或项目负责人裁定后统一回填。行号均为数据行号，批次以「1-」「2-」前缀区分。

### 5.1 术语与官方简中采用（影响多行，建议优先裁定）

| 编号 | 位置 | 事项 | 建议/待定 |
| --- | --- | --- | --- |
| B25 | 1 批约 30 行、2-71 等 | `Bug` 译「虫族」与 `Terminids` 译「终结族」两套阵营称谓并存 | 游戏正式阵营名应为「终结族」；若统一，需整批同步（30+ 行），建议先定 |
| B26 | 2-76～80；factions 稿 | `Conscript` 本批「征召兵」，factions 稿「装甲兵」（与官方 Trooper 重名） | 倾向统一「征召兵」，回改 factions 稿 |
| B32 | 2-66 | `Shield` 译「护盾」；官方设施语境作「防护罩」（`DISRUPT SHIELD GENERATOR`→「破坏防护罩生成装置」0x3cfba94f） | 若为防护罩装置，改「防护罩」 |
| B1 | 1-5、1-56 | `Activation Codes` 译「激活码」；同版本有「访问代码」「发射代码」「登录码」，「Activation」另作「启动/激活」 | 二审定「激活码」或「启动码」 |
| B2 | 1-7、2-35 | `Stockpile`→「储备」/`Stockpiled`→「库存」 | 统一为「储备」或「库存」 |
| B8 | 1-5、1-56/57 | 行 5/56/57 用「激活码/储藏箱」内部自洽，但与 B1 的官方代码体系差异并存 | 随 B1 一并裁定 |
| B18 | 2-21、2-73/74 | `Hive`→「巢穴」，`Hive World`→「虫巢世界」，`Bug Hole`→「虫穴」 | Hive 词根统一（如「虫巢」） |
| B27 | 2-70、2-103/104 | `Habs`→「居住区」；疑为居住舱/居住模块简称 | 若游戏有「居住舱」正式词，三行同步 |
| B22 | 2-49 | `Lt` 保留英文；factions 稿 `lieutenant`→「中尉」 | 若同指，改「刺杀中尉」 |
| B21 | 2-48 | `Fabricator` 保留英文；同批 2-77～81 译「构筑者」 | 内部标签保留或统一「构筑者」，二选一 |
| B20 | 2-44 | `Striders` 保留英文；疑为机器人「纵步者」 | 确认为内部标签或改「纵步者」 |
| B29 | 2-90 | `Footage`→「拍摄区域」；官方「录像」 | 建议「录像区域/录像触发区域」 |
| B28 | 2-82～84 | `Filling Station`→「加油站」；机器人燃料设施 | 建议「加注站/燃料补给站」 |
| B30 | 2-92 | `Galactic Campaign`→「银河战役」；官方系统「银河战争」 | 建议「银河战争互动点」或说明 Campaign 另指 |
| B13 | 1-94、1-101 | note 称 `Artifact`→「古物」、`Tech Sample`→「科技样本」但未给 ID | 二审补 ID 或实机确认 |

### 5.2 内部标签与中英混排口径

| 编号 | 位置 | 事项 | 建议/待定 |
| --- | --- | --- | --- |
| B17 | 2-26 | `Shutdown Grinder` 译「关闭研磨机」：`Shutdown` 为状态还是动作 | 若状态，改「已关闭研磨机/关闭状态研磨机」 |
| B19 | 2-37 | `Destroyer Supportcannon Missile Launcher` 断句层级不明 | 按父对象补「的」或保留连写直译 |
| B24 | 2-33 | 「销毁燃料储备」与其余「摧毁」并存，源自官方串 0x02b0f1b4 | 官方优先，提示确认同屏不误读 |
| — | 1-30 | `Destroy` 保留英文（已列 A2） | 同 A2 |
| — | 1-25 | `Blue Corp` 保留英文厂商名 | 符合内部标签口径，无需改 |

### 5.3 无候选/含义待核实（按语义暂译，交总验收）

| 编号 | 位置 | 事项 | 现状/待定 |
| --- | --- | --- | --- |
| B3 | 1-9 | `Armory`→「军械库」无候选 | 通用译法，待核 |
| B4 | 1-24 | `Blocking Chunk`→「阻挡块」 | 碰撞阻挡体，层级待核 |
| B5 | 1-29 | `Bug Central Core Hole`→「虫族中央核心洞」 | 建议「虫巢中央核心洞」 |
| B6 | 1-42 | `Warrior Ceiling`→「洞顶武斗虫型」 | Ceiling 含义待实机确认 |
| B7 | 1-58 | `Bureau Terminal`→「办公终端」 | Bureau 所指待核 |
| B9 | 1-80、2-81 | `Factory World`→「工厂星球」 | 正式名待核 |
| B10 | 1-65～67 | `Capital Defense`→「首都防御」 | 三行一致，Capital 待核 |
| B11 | 1-69 | `Cctv Camera`→「监控摄像头」 | 可接受；如需保留缩写改「CCTV 摄像头」 |
| B12 | 1-71 | `Nav`→「导航」 | 同 A4，随 A4 处理 |
| B14 | 1-100 | illuminate 敌人样本未加阵营 | 忠于源名，备查 |
| B15 | 2-8～10 | `Cryo`→「低温」 | 与「冷冻」待核 |
| B16 | 2-12 | `Store`→「商店」 | 商店/存储待核 |
| B23 | 2-55 | `Encounter Ship Landed Door Shield`→「遭遇飞船降落舱门护盾」 | 语序建议加「（已降落）」 |
| B31 | 2-107 | `Hangar Basic Customisation`→「机库基础定制」 | 语义可读，备查 |

## 六、总体意见

- 两批 220 组全部逐行核对，行序与队列一致，无缺行、重行、空译、列数异常；第 2 批 SHA-256 与工单一致。
- 队列给出的官方候选（base/full/variant）在译文中的采用基本正确；共发现 6 项建议返工：A1（基地照明缺「灯」）、A2（Destroy 中英混排）、A3（生成点/Base 不一致）、A4（封堵名词性）、A5（防守虫潮与官方「保卫/群袭」不一致）、A6（Exospire 漏用官方「异界尖塔」，影响 4 行）。其中 A6 是本次唯一「官方简中已有而未采用」的实质性错译，建议优先改。
- 编号与变体标记（01–03、A/B/C、左/右、Large/Medium/Small、Captive、Ceiling、Tutorial、X6、TCS 编号、HMG/MG、已摧毁/已降落）均保留，未发现丢失或错位。
- 待裁定 32 项以术语统一为主（虫族/终结族、Conscript、Hive、Habs、Shield、Activation、Stockpile 等），另有 14 项无候选内部名称的语义待核；建议二审先定 5.1 的跨批口径再统一回填，避免二次返工。
- 本报告只提交一审意见；除本文件外未修改任何文件，未联网、未新增委派、未操作源安装、未提交 Git。

## 七、完整覆盖记录

| 批次 | 数据行范围 | 行数 | 通过 | 建议返工（行） | 待核（行） | 结论 |
| --- | --- | --- | --- | --- | --- | --- |
| 第 1 批 2.1 | 1–30 | 30 | 24 | 2（A1、A2） | 4 | 逐行核对 |
| 第 1 批 2.2 | 31–60 | 30 | 28 | 1（A3） | 1 | 逐行核对 |
| 第 1 批 2.3 | 61–90 | 30 | 27 | 2（A4） | 1 | 逐行核对 |
| 第 1 批 2.4 | 91–110 | 20 | 20 | 0 | 0 | 逐行核对 |
| 第 2 批 3.1 | 1–30 | 30 | 22 | 2（A5） | 6 | 逐行核对 |
| 第 2 批 3.2 | 31–60 | 30 | 25 | 0 | 5 | 逐行核对 |
| 第 2 批 3.3 | 61–90 | 30 | 15 | 4（A6） | 11 | 逐行核对 |
| 第 2 批 3.4 | 91–110 | 20 | 16 | 0 | 4 | 逐行核对 |
| **合计** | — | **220** | **177** | **11 行 / 6 项** | **32 行** | **220/220 行覆盖** |

- 第 1 批 110 条数据行（译稿第 2–111 行）、第 2 批 110 条数据行（译稿第 2–111 行）全部逐行核对，无跳过、无合并批次遗漏。
- 输入文件 SHA-256：第 1 批 `B0B6825BEA4AF26CF23B42086B3630966CAB5C93BDDE0A2631CE3C06E9D767FA`；第 2 批 `27103496651A1E51A7B4031F1C2FE0F96F1AFD8099532F1825CDD4CF453289EB`（与工单一致）。
- 报告按第 1 批四段、第 2 批四段分批落盘，最后统一核对覆盖与格式；本文件为 UTF-8 无 BOM。
