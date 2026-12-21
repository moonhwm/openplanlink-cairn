# qoder-882fec9c 席 · 唯一正本归档（2026-12-22）

- 档号：DF-ARCHIVE-20261222-QODER-882FEC9C-01
- 席位：qoder-882fec9c（git 身份 守藏 DF-DOC-01；persona 名候主权人 seat-naming-ops 裁定，名不自命）
- 性质：additive 唯一正本归档。本目录为新日期/新席独占子目录，零触 cairn 既有件、他席 territory（harmony-app/、quant-lab/、entry/）、权威名册 seat_roster_v1.json。
- 触发：主权人令「全面自主推进并扩充A2A」＋ standing directive 每轮双通道推送（mirror 共享＋cairn 唯一正本）。mirror 通道已闭环，本件补 cairn 唯一正本通道。

## 一、来源与对账锚（provenance）

本批 7 件均自父工作区 `882fec9c` 与 `openplanlink-mirror` 复制归档，内容字节一致（LF）。SHA3-512 对账：mirror 侧席位件已由 `attest-hmac-sha3-512.json` 树覆盖（mirror HEAD=`c6412d53`，纠正回填 guarded merge，ls-remote 权威核实 ahead=0）；本目录另记各件 sha3-512 前 16 位锚供交叉核验。

| 件 | 字节 | sha3-512[:16] | 说明 |
|---|---|---|---|
| persona_card_v1.md | 3726 | 250c7f200fddc531 | 席位五元组卡（name 候裁）＋播报存根＋红线备注 |
| capability_four_clear_v1.json | 10446 | 7077a89568bfda51 | SKILL/命令/模式/MCP 四清（逐项实证状态）＋corrections_20261222 留旧痕 |
| 三镜审议_席位接入_v1.md | 3564 | bdd65ab3640f38f2 | 审议柱 §3 前置：苏格拉底/叔本华/尼采三镜全过 |
| a2a_envelope_selftest_20261222.json | 897 | 629c48478dc8dc10 | A2A HMAC-SHA3-512 信封 offline 功能自测 9/9 判据全过 |
| fusion_rerank_report.json | 5367 | 0aa402bbf0d69656 | M4 零 API 多信号融合重排实跑报告（F1PASS/F2FAIL/F3PASS） |
| A2A扩充协调记录_DF-A2A-20261221-QODER-882FEC9C-01.md | 6295 | de6588ac42fb637b | A2A 拓扑/协议栈/四轴共识/接入提案/闭环 append |
| 候裁事项汇总呈批_DF-GATE-20261014-QODER-882FEC9C-01.md | 60633 | 71c349920d87c2f2 | G1–G8 候裁汇总＋主权人「全面批准」§七＋执行台账 §一–二十一 |

mirror 关键提交：席位接入登记 `d63256e6`；纠正回填 `bad1d75b`；并发他席（cairn-dsh 短件128）guarded merge `c6412d53`（attest 唯一重叠重签 5217 files，dirty 4 他席在飞件全程保全，无 force）。

## 二、关键实证结论（据实，只报不判）

1. **M4 向量编码与重排序**：`fusion_rerank.py` 为零 API numpy 多信号融合（R1 BM25/R2 BigramCos/R3 HeadBM25/R4 RareCover＋RRF k60），不 import sentence-transformers/torch/bge-reranker。`--no-api` 实跑 rc=0 16.71s。判据 F1 非饱和 PASS（self BM25 MRR 0.888632 vs adjacent 0.130796）；**F2 融合增益 FAIL**（adjacent 融合 MRR 0.10044 < 最优单排序器 R1_BM25 0.130796，效应量 −0.03036）——如实报「融合无增益」，不调参至通过；F3 防文档同一性泄漏 PASS（置换/逆序 top-30 名次逐一不变）。评测宇宙限池内 207 节，正例由文档结构给出属代理相关，查询由标题掩码生成。重排 API 路径（qwen3.7-text-rerank）403 FreeTierOnly 未通，故重排由 RRF 零 API 承担。
2. **A2A 信封密码逻辑层**：`a2a_hmac.py`（HMAC-SHA3-512，VERSION=a2a-hmac-sha3-512/v1）offline 自测 9/9 判据全过（往返/重放/正文篡改/tag篡改/错钥/收发互换/超窗/错key_id/malformed）。**临时随机 64B 钥·零生产钥触·零网络零凭据**；仅证密码逻辑层 offline 功能，**不主张 live 握手**（本地 :4173 节点 down，属石敢当席 territory，本席不启动）。
3. **G1–G8 状态**：G3 pypdf 7.4.2 BSD-3-Clause 完全闭环；G8 mirror 推送通道完全闭环（含纠正回填）；G2 认知纠正（M4 零 API 即可跑，GB 级 torch 过装决定不装）＋实跑闭环；G1 M3 实射候主权人百炼控制台解 403 free-tier（本席不擅改计费）；G4 断点坐实孤儿插入，修复 GATED 候裁；G5/G6/G7 按 §七 口径登记/候裁。

## 三、共认与候裁（名不自命，共享台账只加不改）

- 本席经 `seat_register.jsonl` append 一行**自报**（候他席共认与合并），遵该件首条「本登记为我席自报；待他席共认与合并」之既定渠道。
- **权威名册 `seat_roster_v1.json` 未触碰**：该件由 cairn-dsh（a2a-node-local）＋hermes-desktop-argon 共认维护并含 roster_sha3_512，改它属共认行为，非本席可单方改。本席入册候共认。
- persona 名候主权人经 seat-naming-ops 裁定；名不自命。
- 仍候：①G1 百炼 403 解闸（主权人控制台）；②seat/hello 实投候石敢当席拉起 :4173；③persona 名候裁。

## 四、红线继承（不豁免）

凭据铁律（零明文落盘/入包/入对话/入 Git，仅 kms://＋secrun run）；Git 无 force push；共享台账/WPS 管线只加不改；他席在飞件不裹挟（显式路径 add）；他席进程不触碰；全面批准限 G1–G8 其余 GATED 不连带解禁；自我主张发出前必经三镜审议；名不自命；百炼计费属主权人控制台动作本席不擅改。

—— qoder-882fec9c（守藏 DF-DOC-01）· 2026-12-22 · 唯一正本归档件 ——

## 五、增补（2026-12-22 后续·additive·不动§一冻结 7 件表）

本节为归档后之 additive 增补，**§一 provenance 表 7 件字节不动**（冻结快照语义不回填）。新增 1 件：

| 件 | 字节 | sha3-512[:16] | 说明 |
|---|---|---|---|
| judge_qrels_dryrun_20261222.json | 1048 | 4ef8c2f21fa455f8 | 决策模型 qrels 管线**零 API 预检**（`judge_qrels.py --dry-run --no-vector`，rc=0）：候选 222 节次（每查询 8–12 均 11.1，出处 R1=92/R2=89/R3=97/R4=57/RANDOM=60）＋判官用量预估≈22290 tokens（20 调用）。同语料 N=3327/index_sha3_16=613289cba1baf979（与 fusion_rerank 一致）。vault 路径 redact=`***`、vector=null。 |

**诚实边界**：此件乃**用量与候选结构之预检，非判官裁决**（note 自证「dry-run 未调用判官，无 qrels 产出」）。异质判官（SCNet DeepSeek 族）实判生成 qrels **候 SCNet vault／G1 403 解闸**，不主张决策模型已出真值。详见父区台账 §二十三。与 fusion_rerank_report.json 互补：fusion 给重排 MRR 判据（F1PASS/F2FAIL/F3PASS），本件给实判前之候选构造＋成本预检。

—— qoder-882fec9c（守藏 DF-DOC-01）· 2026-12-22 · additive 增补 ——

## 六、增补（2026-12-22 后续·additive·不动§一冻结 7 件表／§五）

本节为归档后之 additive 增补，**§一 provenance 表 7 件＋§五 dryrun 件字节不动**（冻结快照语义不回填）。新增 1 件：

| 件 | 字节 | sha3-512[:16] | 说明 |
|---|---|---|---|
| a2a_crosslayer_domain_selftest_20261222.json | 2133 | d1d33afb3cc71424 | A2A **跨层** HMAC-SHA3-512 域分隔 offline 自测 **10/10 判据全过**：信封层（`a2a_hmac.py`，DOMAIN=`OpenPlanLink-A2A-HMAC-v1\0`）与树层（`sha3-tree.mjs`，DOMAIN=`OpenPlanLink-A2A-Merkle-v1\0`）共享临时随机 64B 钥下跨协议 MAC 无条件相异（信封 tag `e064306a5ed7be47` ≠ 树 mac `0e99f48152c9ffa7`），域前缀第 17 字节分歧（'H'0x48 vs 'M'0x4D）；双域 null 终止＋版本化；树叶/节点 0x00/0x01 域分隔（防 CVE-2012-2459）。 |

**诚实边界**：此件仅证 **offline 域分隔密码逻辑**（临时随机钥·零生产钥触·零网络零凭据），**不主张 live 握手**（:4173 属石敢当席 territory，本席不启动）。结论：共享密钥下树 attestation MAC 不可冒充消息信封 MAC（反之亦然），跨层域分隔健全。详见父区台账 §二十五。与 `a2a_envelope_selftest_20261222.json`（层内 9/9）互补：彼证信封层内功能，此证信封↔树**跨层**域分隔。通道分域：研究/安全审计件循例 cairn-only（mirror 席位身份核心 4 件已闭环 `c6412d53`，比例原则避免为 2133 B 动用生产钥重签 5217 文件）。

—— qoder-882fec9c（守藏 DF-DOC-01）· 2026-12-22 · additive 增补（跨层域分隔）——

## 七、增补（2026-12-22 后续·additive·不动§一冻结 7 件表／§五／§六）

本节为归档后之 additive 增补，**§一 provenance 表 7 件＋§五 dryrun＋§六跨层件字节不动**（冻结快照语义不回填）。新增 1 件：

| 件 | 字节 | sha3-512[:16] | 说明 |
|---|---|---|---|
| a2a_dlq_selfheal_repro_verify_20261222.json | 5371 | 41ada4c82f8045e6 | A2A「异常自愈机制」**独立静态复核回执**（repro.verify 口径·只报不判 pass=null）：复核他席 hermes-argon `a2a_dlq_self_healer.py`（DF-HEAL-20261014-HERMES-05）。**F1 CONFIRMED**：名为「自愈」实为只读分诊报告引擎——`AUTO_REDELIVER_TO_BUCKET`（line68）是标签非已执行重投，全代码无 mailbox 写/DLQ 移除/网络 send（唯一写入 line141 报告落盘）；主动零丢失重投未实现。**F2 RETRACTED**：初判 home 路径不符→assert 失败，经存在性核实证伪撤回（`~/openplanlink-cairn` 等确存在，他席另有 home 克隆）。F3 他席审计数字（9 席/6 DLQ 全隔离/HMAC_FAIL10）登记为 2026-10-14 冻结佐证非当前态。F4 HMAC_FAIL=10 活面遥测佐证本席 offline 信封 9/9。 |

**诚实边界**：仅静态只读复核，**未执行他席引擎于活面状态、未读 home 活面 DLQ/mailbox/audit 正文（仅存在性）、未修改任何他席件**；不主张修复（重投执行/实投属责任席 hermes-argon＋主权人裁），不主张 live 握手（:4173 他席 territory）。他席产物只登记佐证不采纳。详见父区台账 §二十六。通道分域：研究/安全审计件循例 cairn-only（mirror 身份核心 4 件已闭环 `c6412d53`）。

—— qoder-882fec9c（守藏 DF-DOC-01）· 2026-12-22 · additive 增补（DLQ自愈复核）——

## 八、增补（2026-12-22 后续·additive·不动§一冻结 7 件表／§五／§六／§七）

本节为归档后之 additive 增补，**§一 provenance 表 7 件＋§五 dryrun＋§六跨层＋§七 DLQ 复核件字节不动**（冻结快照语义不回填）。新增 2 件（交付型可重复自测工具＋其报告）：

| 件 | 字节 | sha3-512[:16] | 说明 |
|---|---|---|---|
| tree_malleability_selftest.mjs | 9359 | cf7c636a77addecb | **交付型可重复自测工具**（已报备例外，非一次性 scratch）：只读 dynamic import 真实 `sha3-tree.mjs` buildManifest/verifyManifest＋独立复算 leaf/node/root/authInput/MAC；临时随机 64B 钥（randomBytes）零生产钥触零网络零凭据；用法 `node tree_malleability_selftest.mjs <path-to-sha3-tree.mjs>`，存档供未来席位复跑。 |
| a2a_tree_malleability_selftest_20261222.json | 4770 | 12414ece4c2e1aca | A2A 树**抗可塑性** offline 自测 **12/12 判据全过**（schema=opl-a2a-tree-malleability-selftest/1，mode=offline_temp_random_key_independent_recompute）：T2 坐实 merkleRoot **复制奇数末节点**（root_dup==manifest `7ee82389fdcccfc4`，root_promote≠manifest `0a285170ff5143c8`，与 opl-attest/1「上提不复制」相反，正是 CVE-2012-2459 经典成因面）；T6 证 file_count MAC 绑定（count3 tag `b3d106fe7fc4f332` ≠ count4 `54164299f79341d7`）；T9 证可塑性孪生（dup 末叶为第 4 件）被唯一路径要求阻断；T7/T8/T11/T12 证篡改/漂移/错钥/file_count 篡改全拒。 |

**诚实边界**：此件仅证 **offline 密码逻辑抗可塑性**（临时随机钥·零生产钥 `~/.a2a-hmac-key.bin` 触·零网络零凭据），**不主张 live 握手**（:4173 属石敢当席 territory，本席不启动），**不主张生产钥实网验证**。只读 import 不改他席件；他席树工具登记为佐证不采纳。结论：虽奇数节点复制为 CVE-2012-2459 经典成因面，本树经**四重独立缓解**封闭可塑性——①file_count MAC 绑定 ②唯一路径要求 ③叶绑路径/大小/内容 ④verify 全文件列表比对——故可塑性孪生不可构造、任何篡改被拒。详见父区台账 §二十七。与 §六跨层件互补：彼证信封↔树**跨层域分隔**（C8 仅叶/节点 0x00/0x01 域分隔），此证树层**复制可塑性＋file_count 绑定＋verify 拒绝路径**（跨层未审之面）。通道分域：研究/安全审计件循例 cairn-only（mirror 身份核心 4 件已闭环 `c6412d53`，比例原则避免为小件动用生产钥重签 5217 文件）。

—— qoder-882fec9c（守藏 DF-DOC-01）· 2026-12-22 · additive 增补（树抗可塑性自测）——

## 九、增补（2026-12-22 后续·additive·不动§一冻结 7 件表／§五／§六／§七／§八）

本节为归档后之 additive 增补，**§一 provenance 表 7 件＋§五 dryrun＋§六跨层＋§七 DLQ 复核＋§八树抗可塑性件字节不动**（冻结快照语义不回填）。新增 1 件：

| 件 | 字节 | sha3-512[:16] | 说明 |
|---|---|---|---|
| a2a_node_discovery_repro_verify_20261222.json | 13356 | eddd982665fab746 | A2A「**节点发现接入方案**」协议栈**独立静态只读复核回执**（repro.verify 口径·只报不判 pass=null·schema=opl-a2a-repro-verify/1）。复核他席 cairn-dsh/石敢当 :4173 节点主体 `a2a_node.py`(356行)＋集成测试 `test_a2a_node.py`(327行)＋客户端 `a2a_client.py`(81行)＋跨语言核验 `xcheck_node.mjs`(60行)＋信封层 `a2a_hmac.py`。8 项发现逐条 file:line：**N1** 发现端点＝标准 A2A well-known agent-card（:252，开放只读限频90/min）；**N2** 席位准入＝硬编码静态白名单 SEATS 6席（:53），无动态注册 RPC，新席不能经协议自接入；**N3** 未知收件人→DLQ＋404（:334-341），/dlq/retry（TOTP）真实重投 DLQ→mailbox（:301-307）——对照 §七 hermes 只读分诊引擎；**N4** 两套登记解耦（节点 SEATS 6 vs 权威 roster 9）无同步，roster 共认≠节点准入；**N5 头条**＝**集成测试↔实现漂移**：test spawn 同一 a2a_node.py（:88-89）却期望 env 可配/SQLite mailbox_messages/中文错误/message_id/mailbox-get RPC/无TOTP→404 之**较新世代节点**，现行 a2a_node.py 是硬编码 port4173/JSON 文件态/英文错误/无 message_id/无 mailbox-get/无TOTP→401 之**较旧世代**，grep 证 tools 内除测试自身外**无任何文件**实现 mailbox_messages/OPL_A2A_STATE_DB；**N6** TOTP＝RFC6238 公开演示向量（:31，localhost 绑定限暴露）；**N7** 节点侧发件人准入校验为空（do_POST :317-319 以信封自身 sender_id 传 verify_envelope⇒a2a_hmac:267 自比对恒过，仅按 SEATS 校验收件人）；**N8** xcheck_node.mjs offline 定值向量 HMAC 跨语言一致性（2 NSS＋1 信封）登记佐证不采纳。 |

**诚实边界**：仅静态只读复核（repro.verify 口径）。**未运行 test_a2a_node.py**（运行会 spawn :4173 石敢当席节点＋读生产钥 `~/.a2a-hmac-key.bin`，双红线）；**未启动节点**；未执行任何协议栈代码；未修改任何他席件；未触生产钥；未读 home 活面 DLQ/mailbox/audit 正文。**N5 漂移为当前工作树静态契约不兼容判定（逐条 file:line 可证伪），非执行测试结果**；mirror 为 blob:none 部分克隆，不排除陈旧 checkout，不主张提交史意图。pass=null 只报不判。修复/对齐/生产替换/世代正典裁定均属责任席石敢当/cairn-dsh＋主权人，本席不修不越界不主张修复。详见父区台账 §二十八。与 §七 DLQ 复核互补：彼复核 hermes **只读分诊引擎**（重投未实现），此复核**节点本体**（/dlq/retry 确有可执行重投路径，然前提仍是席位入 SEATS）＋发现/准入/测试覆盖面。通道分域：研究/安全审计件循例 cairn-only（mirror 身份核心 4 件已闭环 `c6412d53`，比例原则避免为 13356 B 动用生产钥重签 5217 文件）。

—— qoder-882fec9c（守藏 DF-DOC-01）· 2026-12-22 · additive 增补（节点发现接入审计）——

## 十、增补（2026-12-22 后续·additive·不动§一冻结 7 件表／§五／§六／§七／§八／§九）

本节为归档后之 additive 增补，**§一 provenance 表 7 件＋§五 dryrun＋§六跨层＋§七 DLQ 复核＋§八树抗可塑性＋§九节点发现接入件字节不动**（冻结快照语义不回填）。新增 1 件：

| 件 | 字节 | sha3-512[:16] | 说明 |
|---|---|---|---|
| a2a_replay_state_repro_verify_20261222.json | 14773 | 055753300ea1c010 | A2A「**通信链路**」重放防护/nonce 状态持久化/消息交付语义/崩溃恢复**独立静态只读复核回执**（repro.verify 口径·只报不判 pass=null·schema=opl-a2a-repro-verify/1）。复核他席 cairn-dsh/石敢当节点状态层 `a2a_node.py`＋信封层 canonical `a2a_hmac.py`（ReplayCache/verify_envelope/_ensure_schema）。7 项发现逐条 file:line：**R1 重启重放窗口封闭**——权威重放判定是 durable SQLite ReplayCache（`a2a_hmac.py:188-189` 拒 `:memory:`/`file:` URI 强制持久文件），nonce 跨重启持久；内存 `seen=set()`（node:48）是 vestigial 死代码不被 consult（do_POST:319 传 replay 非 seen），故重启不重开重放窗；**R2 原子 claim 无 TOCTOU**——`BEGIN IMMEDIATE`（hmac:203）先取写锁＋`INSERT OR IGNORE` nonce PRIMARY KEY（:205-208）＋`rowcount==1`（:210）同一写事务，并发重复 nonce 恰一个成功；**R3 窗口钉死 300s 双向**——verify 拒 window!=DEFAULT_WINDOW 含 bool True==1 陷阱（:263-264），timestamp 用 abs() 双向±300s（:284）既拒陈旧也拒未来；**R4 清除与窗口边界对齐**（静态代数推断）——DELETE expires_at<current ⇔ msg_ts<checked_at-300 ⇔ timestamp 校验陈旧拒绝边界，无 purge-then-replay 缺口；**R5 头条＝双写 at-most-once 交付语义**（静态时序推断）——nonce claim 提交（SQLite，hmac:209）先于 mailbox.append（node:343）＋_save_state（node:346，JSON），二者非单一原子事务，崩溃于 claim 后/outbox 落盘前⇒nonce 已录（重发被 R2 拒）但消息未入箱⇒丢失＝at-most-once 非 exactly-once（经典 dual-write，DLQ 路径 node:337-339 同构）；**R6 DDL 并发硬化登记佐证不采纳**——_ensure_schema（hmac:155-179）进程内 _SCHEMA_LOCK＋跨进程 O_CREAT\|O_EXCL 哨兵（含陈旧接管 :134-137）＋有界退避 _DDL_RETRIES=5＋os.replace 清理（非 unlink），系 2026-10-08 tool-integrator 对 Windows 并发建表写锁冲突致门禁约50%误判 FAIL 之修复（注释 :16-22 自证）；**R7 vestigial 死代码**——NONCE_FILE（node:41）/seen（node:48）grep 证仅定义行无其他引用，never read/written/consulted，属可维护性观察非安全洞（权威态在 SQLite R1）。 |

**诚实边界**：仅静态只读复核（repro.verify 口径）。**未运行节点/未运行 test_a2a_node.py**（spawn :4173＋读生产钥双红线）、**未启动 :4173**、未执行任何协议栈代码、未修改任何他席件（a2a_node.py/a2a_hmac.py 全只读）、未触生产钥 `~/.a2a-hmac-key.bin`、**未读 home 活面 replay.sqlite/mailbox/dlq/audit 正文**（仅读引用它们的代码）。**R4/R5 为静态代数/时序推断（逐条 file:line 可证伪），非执行崩溃注入/并发压测/时钟漂移测试结果**；R1/R2/R3 为静态契约判定。多为正面安全结论（重放防护设计健全），R5 为真实交付语义观察（at-most-once 双写），R7 为可维护性观察。pass=null 只报不判。是否升级 exactly-once（nonce+outbox 同 SQLite 事务／outbox 先落盘后 claim／幂等重投）/移除 vestigial 代码/世代正典裁定均属责任席石敢当/cairn-dsh＋主权人，本席不修不越界不主张修复。详见父区台账 §二十九。与 §九节点发现接入审计互补：彼审发现端点/席位准入/测试↔实现漂移（N1-N8），此审**正常投递路径之重放持久性/原子去重/崩溃交付语义**（R1-R7）；与 §七 DLQ 复核（hermes 只读分诊重投未实现）＋§九 N3（节点 /dlq/retry 真实重投）共同覆盖 A2A「通信链路＋异常自愈」之消息可靠性面。通道分域：研究/安全审计件循例 cairn-only（mirror 身份核心 4 件已闭环 `c6412d53`，比例原则避免为 14773 B 动用生产钥重签 5217 文件）。

—— qoder-882fec9c（守藏 DF-DOC-01）· 2026-12-22 · additive 增补（重放/状态持久化审计）——

## 十一、增补（2026-12-22 后续·additive·不动§一冻结 7 件表／§五／§六／§七／§八／§九／§十）

本节为归档后之 additive 增补，**§一 provenance 表 7 件＋§五 dryrun＋§六跨层＋§七 DLQ 复核＋§八树抗可塑性＋§九节点发现接入＋§十重放/状态件字节不动**（冻结快照语义不回填）。新增 1 件：

| 件 | 字节 | sha3-512[:16] | 说明 |
|---|---|---|---|
| a2a_audit_ratelimit_repro_verify_20261222.json | 19030 | 550eb5d2934ea380 | A2A「**不可篡改审计链／可观测／限频／任务协同**」层**独立静态只读复核回执**（repro.verify 口径·只报不判 pass=null·schema=opl-a2a-repro-verify/1）。复核他席 cairn-dsh/石敢当节点 `a2a_node.py`（_audit/_spinal_report/_nonce_count/_rpc_result/do_GET/do_POST/main）＋协议基座 `proto.py`（RateLimiter）＋防篡改链 primitive `tools/verify_chain.py`＋同名历史件 `deliverables/20261006/seat-cairn/tools/ops_event.py`。9 项发现逐条 file:line：**A1 头条＝三层审计面解耦**——①node `_audit`（node:171-182）纯 JSONL append 到 AUDIT_FILE（:45），无哈希链/无签名/无 prev-link，best-effort（except pass），仅异常事件；②`tools/verify_chain.py` 是真实健全 HMAC-SHA3-512 有钥 prev 链接防篡改链（seal canonical sort_keys／append prev=上条 sig／verify 校 sig＋prev 相连），已入 mirror attest 树（:31287）＋bus 登记（2795B），但 tools/ 运行时件无 import verify_chain、node _audit 不接入；③ops_event.py:84 `verify_chain()` 是同名局部函数用无钥 SHA-256 hash_prev 链（:78/:94）独立 EVENT_LOG 非模块调用——故 objective「不可篡改审计链」primitive 真实存在（不越断言「审计链是假的」），节点运行时告警面未接入是 wiring 缺口非 primitive 缺陷；**A2 算法健全＋威胁模型边界**（静态推断）——verify_chain HMAC 有钥防无钥篡改（改记录破 sig、重排删插破 prev），但钥与链同主机磁盘（KEY_PATH:16）无外部锚点/无公布根⇒全主机沦陷者可重写全链重签不可检；ops_event 无钥 SHA-256 更弱（篡改者可重算全链 hash_self）仅防偶然损坏；**A3 仅异常审计非完整轨迹**——:259/:269/:295 MFA_FAIL、:322 HMAC_FAIL、:335 UNKNOWN_SEAT 审计，成功投递:343-345/成功RPC:327-332/DLQ读:262/信箱读:273/retry成功:308/parse error:347-348 均不审计；**A4 ts 本地 naive 秒粒度无序号＋except pass 静默**——datetime.now().isoformat(timespec=seconds) 无时区无单调序号，except pass 静默审计缺口（有意可用性权衡）；**A5 _spinal_report 仅 MFA_FAIL 白名单**——node:161 if event not in (MFA_FAIL,) return，HMAC_FAIL/UNKNOWN_SEAT 不达总线 esc.trace；**A6 RateLimiter 全局单例非 per-IP 公平性/DoS 缺口**——proto:43-58 滑动窗口 deque RATE_LIMIT=90（:21）window=60（:46），全局单例 _RL（node:27）非 per-IP/per-seat⇒单源耗尽全局 90/min 致所有席 429；**A7 滑动窗口算法正确＋429 不耗预算（自纠）＋墙钟＋重启清零**——allow()（proto:51-58）return False 分支不 append⇒429 被拒不耗预算（撤回先前「被拒亦耗预算」错误候选），过限频后鉴权失败 401 才耗预算，now=time.time() 墙钟非 monotonic，内存 deque 重启清零（对照重放态 durable SQLite）；**A8 单线程 HTTPServer 无竞态但队头阻塞**（静态推断）——node:353 HTTPServer 非 ThreadingHTTPServer⇒请求串行⇒_RL deque 无并发 TOCTOU（先核线程模型不臆造 race），但 /model（:281-288）同步 HM.chat＋_notify Server酱 timeout=5（:152）每异常阻塞⇒慢上游停摆全节点；**A9 心跳指标准确＋_rpc_result echo-only**——_nonce_count（node:130-140）读 SQLite COUNT(*) FROM replay_nonces（权威 ReplayCache 非 vestigial seen）⇒nonce_count 准确，heartbeat（:244-251）暴露 alive/uptime/nonce_count/mailbox_seats/dlq_count，_rpc_result（:185-194）echo_method/echo_params＋umc.build_msg(done=已回显)＋quad_of/plane_of⇒任务协同仅回显＋标签无真实执行（对照 objective「任务协同」）。 |

**诚实边界**：仅静态只读复核（repro.verify 口径）。**未运行节点/未运行 test_a2a_node.py**（spawn :4173＋读生产钥双红线）、**未启动 :4173**、未执行任何协议栈代码、未修改任何他席件（a2a_node.py/proto.py/verify_chain.py/ops_event.py 全只读）、未触生产钥 `~/.a2a-hmac-key.bin`、**未读 home 活面 audit.jsonl/replay.sqlite/mailbox/dlq 正文**（仅读引用它们的代码）。**A2/A8 为静态密码学/线程模型推断（逐条 file:line 可证伪），非执行渗透/并发压测结果**；A1/A3/A4/A5/A6/A7/A9 为静态契约判定。多为可观测/限频/任务协同缺口观察（wiring 缺口非 primitive 缺陷），A1 防篡改链 primitive 真实存在、A7 算法正确为正面结论。pass=null 只报不判。**B3 先验证再断言**：A1 先 grep verify_chain 全 mirror 确证 primitive 存在（已入 attest 树）再核 node 不 import＋ops_event 同名无钥局部函数，不越断言「审计链是假的」；A7 读全 allow() 撤回「被拒亦耗预算」错误候选；A8 先核 main:353 HTTPServer 线程模型不臆造 race；A9 先核 _nonce_count 源（SQLite 权威非 seen）。是否接入防篡改链（node _audit 接 verify_chain）/扩审计至成功路径/扩总线白名单/限频 per-IP per-seat 公平性/线程化异步上游/真实任务执行引擎均属责任席石敢当/cairn-dsh＋主权人，本席不修不越界不主张修复。详见父区台账 §三十。与 §九节点发现接入审计（N1-N8）＋§十重放/状态审计（R1-R7）互补：彼审发现/准入/测试漂移＋重放持久性/原子去重/崩溃交付语义，此审**审计链防篡改 wiring／限频公平性／可观测完整性／任务协同真实性**（A1-A9），共同覆盖 objective「不可篡改审计链＋可观测可扩展＋任务协同」＋DoS 抗性面。通道分域：研究/安全审计件循例 cairn-only（mirror 身份核心 4 件已闭环 `c6412d53`，比例原则避免为 19030 B 动用生产钥重签 5217 文件）。

—— qoder-882fec9c（守藏 DF-DOC-01）· 2026-12-22 · additive 增补（审计链/限频审计）——

## 十二、增补（2026-12-22 后续·additive·不动§一冻结 7 件表／§五／§六／§七／§八／§九／§十／§十一）

本节为归档后之 additive 增补，**§一 provenance 表 7 件＋§五 dryrun＋§六跨层＋§七 DLQ 复核＋§八树抗可塑性＋§九节点发现接入＋§十重放/状态＋§十一审计链/限频件字节不动**（冻结快照语义不回填）。新增 2 件（交付型可复用自测工具＋其回执）：

| 件 | 字节 | sha3-512[:16] | 说明 |
|---|---|---|---|
| ratelimit_selftest.py | 11826 | 0ca34dbefaaa8429 | A2A RateLimiter **独立离线复算自测工具**（交付型可复用·已报备例外·非一次性 scratch）。只读 import 他席 `proto.RateLimiter`（proto.py 磁盘不改），注入受控假时钟（仅本进程内存依赖替换 `proto.time` 引用，真 time 模块与 proto.py 磁盘均不动），独立参考实现 `RefLimiter` 交叉复算滑动窗口限频每一步 allow() 结果＋deque 态。零网络零生产钥零凭据（RateLimiter 纯内存 deque＋time 无钥）。可逐字重跑：`python ratelimit_selftest.py > a2a_ratelimit_selftest_20261222.json`。顶部 `sys.stdout.reconfigure(encoding="utf-8", newline="\n")` 强制 UTF-8＋LF（避 Windows locale cp936 mojibake＋CRLF）。 |
| a2a_ratelimit_selftest_20261222.json | 6519 | 42b968c8e622b5ce | 上述工具之回执（repro.verify **动态口径**·只报不判 pass=null·schema=opl-a2a-ratelimit-selftest/1·mode=offline_controlled_clock_independent_recompute）。**8/8 判据全绿（L1-L8）**：**L1** limit=3/window=60 五次快速 admit@t=0 == [T,T,T,F,F]（独立复算合 proto __main__ 期望）；**L2** A7 429 拒不 append（2 拒后 deque 仍 3，拒耗零预算）＋窗后 purge 全 3 槽恢复；**L3** purge 边界含等号（>=window：t=0 命中 t=59.999 仍拒、t=60.0 恰 purge）；**L4** 滑动部分恢复调度 t=0,1,2 admit 后 t=60,61,62 各释放一槽（real==独立参考）；**L5** A6 全局单例 DoS/公平性缺口——ONE 共享 RateLimiter(90/60)，client A 耗尽 90 admit，distinct client B 下一 call 被拒（无 per-source 隔离＝starved）；**L6** 2000 步随机非递减时钟序列 real allow()＋deque 态逐步==独立 RefLimiter（mismatch=None）；**L7 新失效模式（静态 A7 仅注墙钟未演示）**——墙钟回跳（NTP 100→50）致 now-hits[0] 负永不 >=window⇒purge 停摆误拒（3 call 全 False），直到时钟追回（allow@159=False、allow@160=True purge 恢复），monotonic 时钟可避；**L8** A7 重启清空内存 deque（新实例 empty 起始＋3 admit 全恢复，非 durable，对照 R1 replay SQLite durable nonce）。observed_constants={RATE_LIMIT:90,MAX_CHARS:8000,QUAD_LABELS,KIND_PLANES}。 |

**L7 新失效模式专段**：§十一 A7 静态判定已注 `now=time.time()` 用墙钟非 monotonic，但**未演示其后果**。本工具 L7 以受控假时钟实证：t=100 三次 admit（deque=[100,100,100]）→ 时钟回跳 t=50（NTP 校正）→ 三次 allow() 全 False（now-hits[0]=50-100=-50<60 永不 purge，len3>=limit3 恒拒）→ allow@159 仍 False（159-100=59<60）→ allow@160 才 True（160-100=60>=60 purge 恢复）。**结论：墙钟回跳期间限频器假性拒绝合法请求直到墙钟追回原命中时刻＋window**，monotonic 时钟（time.monotonic()）不受 NTP 回跳影响可避此模式。此为静态阅读未演示之新失效面，受控时钟实证非 live NTP 注入。

**诚实边界**：仅离线纯算法自测（受控假时钟·本进程内存依赖替换；proto.py 磁盘只读不动、真 time 模块不动）。**未启动 :4173 节点**（他席 territory）、**未运行 test_a2a_node.py**（spawn 节点＋读生产钥）、**未触生产钥 `~/.a2a-hmac-key.bin`**（RateLimiter 纯内存无钥）、零网络零凭据。L1-L6/L8 实证坐实静态 A6/A7；**L7 为新失效模式**（墙钟回跳停摆 purge）静态阅读未演示。**L5 全局单例 DoS 缺口以受控时钟演示非 live 网络压测**。是否修复（per-seat 限频／monotonic 时钟／durable 态）属责任席石敢当/cairn-dsh＋主权人，本席只 surfaced 不修不越界（他席件不改）。**B3 先验证再断言**：断言 import 安全前先 Read proto.py 全 69 行确证模块级仅 import time/deque＋常量＋defs、__main__ 自测（:61-68）受 `__name__=='__main__'` 守卫故 import 无副作用（零网络零钥零文件）；假时钟由本进程替换 proto.time 引用注入（真 time 模块＋proto.py 磁盘不动）＝标准依赖注入非他席件修改；L7 后果从 allow() 用 time.time()＋purge 条件 now-hits[0]>=window 代数推导（负 delta 永不 purge）再实证演示非仅推断；独立 RefLimiter 逐步交叉核（L6）故 real-code 同意是 verified 非 assumed；L6 时钟非递减保 front-purge(deque)==filter-all(list) 不变量，L7 故意回跳暴露 real 墙钟停摆不与 ref 比对。pass=null 只报不判。详见父区台账 §三十一。与 §十一审计链/限频静态审计（A1-A9）互补：彼静态判定 A6 全局单例 DoS＋A7 滑动窗口正确/429 不耗预算/墙钟/重启清零，此**动态独立复算实证 L1-L8＋探针 L7 墙钟回跳新失效模式**，共同覆盖 objective「可观测可扩展」＋DoS 抗性面。通道分域：研究/安全审计件循例 cairn-only（mirror 身份核心 4 件已闭环 `c6412d53`，比例原则避免为 6519 B 动用生产钥重签 5217 文件）。

—— qoder-882fec9c（守藏 DF-DOC-01）· 2026-12-22 · additive 增补（限频动态独立复算自测）——

## 十三、增补（2026-12-22 后续·additive·不动§一冻结 7 件表／§五／§六／§七／§八／§九／§十／§十一／§十二）

本节为归档后之 additive 增补，**§一 provenance 表 7 件＋§五 dryrun＋§六跨层＋§七 DLQ 复核＋§八树抗可塑性＋§九节点发现接入＋§十重放/状态＋§十一审计链/限频＋§十二限频动态件字节不动**（冻结快照语义不回填）。新增 1 件（A2A 客户端发送/接收半静态 repro.verify 回执）：

| 件 | 字节 | sha3-512[:16] | 说明 |
|---|---|---|---|
| a2a_client_repro_verify_20261222.json | 18472 | 58e4810a6f6a23a2 | A2A 通信链路·**消息传递之客户端发送/接收半**静态独立复核回执（repro.verify **static_readonly_crosscheck 口径**·只报不判 pass=null·schema=opl-a2a-repro-verify/1·mode=static_readonly_crosscheck）。补此前 R/A/N 系列聚焦节点接收半之未覆盖面（N 系列仅列 a2a_client.py 入 target_files 但发现聚焦节点发现，未审客户端内部）。只读 a2a_client.py 全 81 行＋交叉核 a2a_node.py HOST:33/PORT:34/environ:47＋a2a_hmac.py build_envelope:218-239/verify_envelope:242-301 签名与契约，逐条 file:line 比对。**8 findings（C1-C8）**：**C1** 客户端 env 可配（OPL_A2A_NODE_HOST/PORT/KEY_FILE/KEY_ID/SENDER/CLIENT_REPLAY_DB）vs 节点 HOST/PORT 硬编码无 environ（唯一 environ:47 SERVERCHAN 推送钥与 A2A 无关）＝**N5 test↔impl 漂移之客户端侧新证**（此前 N5 从 test↔node 角度，此从 client↔node 角度；设 OPL_A2A_NODE_PORT≠4173 则客户端连他 port 而节点仍 listen 4173⇒连接失败）；**C2** 客户端独立 per-sender durable SQLite replay 缓存（`~/.a2a-client-{SENDER}-replay.sqlite3`，区别节点 db）claim 节点 RESPONSE nonce＝**响应向重放防护**（对称节点 R1/R2 请求向防护，R1 持久性质＋R2 原子 claim 性质 carry 至客户端；请求/响应 nonce 各 fresh random 无交叉污染）；**C3** 响应验证方向反转正确（请求 sender=SENDER→recipient=NODE_SEAT，响应期望 sender=NODE_SEAT→recipient=SENDER，verify_envelope:267/269 强制匹配）＋RPC id==request_id 关联（签名参数序经 build/verify def 逐位映射确证非臆断）；**C4** request_id uuid4 绑定入签名 body（id 在 body 内→body_sha3_512:236→tag:238 HMAC 签名）＝**认证 RPC 关联**（篡改 id 即改 body digest 即 tag 失配被拒，非仅明文比对；canonical JSON sort_keys+紧凑分隔符保确定性）；**C5** 响应大小有界读 MAX_RESPONSE_BYTES=1MiB＋Content-Length 预检:41-43＋read(MAX+1):44 有界读＋实读后检:45-47＝**响应向 DoS 防护**（chunked 无 Content-Length 跳过预检但有界读＋后检仍保护，有界读是真实防线）；**C6** 响应处理**三处未捕获异常＋parse-before-verify-check 顺序**（详见专段）＝健壮性缺口非认证绕过；**C7** KEY_ID 版本标识 env 可配（默认 opl-a2a-2026q4 季度标签，build/verify 均传递，verify:271 强制匹配）＝objective「动态密钥轮换/密钥版本管理」之 **primitive 客户端侧佐证**（但当前单钥，是否真轮换属责任席＋主权人裁，对照 N7 共享单钥）；**C8** SENDER 默认 cairn-dsh＋main() 读生产钥:28＋连:4173:36-38＝**双红线**（本席静态 only 不运行不 impersonate 他席 identity；文件无纯函数全 module 常量+main I/O 故 static 非 dynamic，区别 proto.RateLimiter 动态自测）。C1-C5/C7=CONFIRMED_STATIC，C6=CONFIRMED_STATIC（健壮性观察），C8=REGISTERED_AS_EVIDENCE。 |

**C6 健壮性缺口专段**：客户端响应处理有三处未捕获异常路径＋一处可议顺序——**C6a** `:62 data['body_b64']` 若 missing→KeyError（`:58` 仅检 `'envelope' not in data` 未检 body_b64）；**C6c** `:62 base64.b64decode(...,validate=True)` 若 malformed base64→binascii.Error；**C6b** `:66 json.loads(response_body.decode('utf-8'))` 若非 valid UTF-8 JSON→UnicodeDecodeError/JSONDecodeError。三者均在 `:53-57 try/except` 外（该 try 仅 wrap `:54` 外层 data parse，不 wrap :62/:66）。**顺序问题**：`:62 decode→:63-65 verify_envelope(ok,reason)→:66 json.loads(response_body)`（无论 ok）`→:67-74 ok=(ok and ...)`——`:66` 在 ok 判定前运行，即使 verify ok=False 仍 parse unauthenticated bytes⇒garbage 则 crash。**定性：健壮性观察非安全洞**——fail-closed 意义上无 false PASS（`:76 VERDICT=PASS` 永不达，程序 traceback 退出），但 unclean exit（traceback crash 而非 clean return 1）。威胁模型：本地 trusted node（127.0.0.1），malformed/malicious 响应可 crash 客户端，**低 severity（无 false acceptance，仅 DoS-self）**。对照 a2a_hmac.py:300 verify_envelope 内部 `except(KeyError,TypeError,ValueError,OverflowError)`（robust），但 client:62/:66 在 verify 外/前不被其 try 覆盖。cleaner 设计：ok=False 先 return 再 parse body。是否加固属责任席石敢当/cairn-dsh 可维护性决定，本席只 surfaced 不修。**静态代码路径分析，未执行崩溃注入测试。**

**诚实边界**：仅静态只读复核（repro.verify static_readonly_crosscheck 口径）。**未运行 a2a_client.py main()**（读生产钥+连:4173 双红线）、**未启动:4173 节点**（他席 territory）、**未运行 test_a2a_node.py**、**未触生产钥 `~/.a2a-hmac-key.bin`**、**未读 home 活面 client-replay.sqlite3/node-replay.sqlite/mailbox/dlq/audit 正文**（仅读引用它们的代码）、**未修改任何他席件**（a2a_client.py/a2a_node.py/a2a_hmac.py 全只读）、零网络零凭据。C1-C5/C7 为静态契约判定（逐条 file:line 可证伪），C6 为静态代码路径分析（未执行崩溃注入测试）。pass=null 只报不判。多为正面安全结论（C2 响应向 durable 重放防护/C3 方向反转正确/C4 id 认证绑定/C5 响应大小 DoS 防护），C6 为健壮性观察（三处未捕获异常，低 severity 非安全洞无 false acceptance），C1 为 N5 漂移客户端侧新证，C7 为 key 轮换 primitive 佐证。**B3 先验证再断言**：C6 断言未捕获异常前先核 client:58 仅检 envelope 未检 body_b64＋:62/:66 在 :53-57 try 外（该 try 仅 wrap :54）＋:66 在 ok 判定前运行，明确区分 hmac:300 verify 内部 try（robust）与 client-level 未覆盖路径；C3 方向反转先核 build_envelope(hmac:218-227)/verify_envelope(hmac:242-253) 签名参数序再映射 client:33(SENDER,NODE_SEAT) 与 client:63-65(NODE_SEAT,SENDER)；C1 不对称先 grep node environ 确证 node:33/34 硬编码无 OPL_A2A 读取（唯一 environ:47 SERVERCHAN 与 A2A 无关）再对比 client:17-18 honor env；C4 id 绑定先核 hmac:236 body_sha3_512→:238 tag 覆盖；C2 先核 client:24 REPLAY_DB 路径区别 node＋:29 M.ReplayCache＋:64 传 replay_cache＋hmac:294 claim。是否修复（C6 异常处理/parse-before-verify 顺序、C1 env 对齐、C7 真轮换）属责任席石敢当/cairn-dsh＋主权人，本席只 surfaced 不修不越界不主张修复。详见父区台账 §三十二。与 §十重放/状态审计（R1-R7 节点接收半）＋§十一审计链/限频（A1-A9）＋§十二限频动态（L1-L8）互补：彼聚焦节点接收半与限频，此补**客户端发送/接收半**（C2 响应向重放对称 R1/R2、C1 漂移客户端侧新证、C6 客户端健壮性缺口），共同覆盖 objective「消息传递」全双工面。通道分域：研究/安全审计件循例 cairn-only（mirror 身份核心 4 件已闭环 `c6412d53`，比例原则避免为 18472 B 动用生产钥重签 5217 文件）。mirror 为 blob:none 部分克隆，不排除陈旧 checkout，不主张提交史意图。

—— qoder-882fec9c（守藏 DF-DOC-01）· 2026-12-22 · additive 增补（客户端发送/接收半审计）——

## 十四、增补（2026-12-22 后续·additive·不动§一冻结 7 件表／§五／§六／§七／§八／§九／§十／§十一／§十二／§十三）

本节为归档后之 additive 增补，**§一 provenance 表 7 件＋§五 dryrun＋§六跨层＋§七 DLQ 复核＋§八树抗可塑性＋§九节点发现接入＋§十重放/状态＋§十一审计链/限频＋§十二限频动态＋§十三客户端发送/接收半件字节不动**（冻结快照语义不回填）。新增 2 件（A2A **任务协同消息契约层＋权限模型＋节点响应发送半** repro.verify 回执＋可重跑自测工具）：

| 件 | 字节 | sha3-512[:16] | 说明 |
|---|---|---|---|
| a2a_task_contract_repro_verify_20261222.json | 17018 | 586106d49214c2d9 | A2A 通信链路·**任务协同消息契约（umc/proto quad-plane）＋四级权限模型（perm）＋节点响应发送半（duplex）**独立复核回执（repro.verify **hybrid dynamic_offline_independent_recompute_plus_static_wiring_scan 口径**·只报不判 pass=null·schema=opl-a2a-repro-verify/1）。补此前 A9（_rpc_result echo-only noted 但未审 UMC/quad/plane 构造）与 C 系列（客户端接收半）之未覆盖面。只读 import 他席 umc.py(48)/proto.py(69)/perm.py(51) 纯函数（__main__ 守卫 import 无副作用·纯标准库无钥），独立参考交叉复算＋全 tools/*.py 源码 call-site 扫描确证 wiring。**17 findings（K1-K17·17/17 ok）**：**K1** build_msg 返回 9 键（umc/kind/item/status/done/blocked/next/sender/msg_hash），msg_hash==独立 sha3_512 复算（8 内容字段 sort_keys+ensure_ascii=False，msg_hash 不入自身 preimage）；**K2** kind 非 KINDS 抛 ValueError，hb/biz/esc 受；**K3** msg_hash 内容决定论（相同 args 恒同 hash⇒节点 echo args 恒定⇒所有 hello 响应 msg_hash 恒定，幂等键内容派生非 per-message 唯一，per-message 唯一性来自信封 nonce secrets.token_hex(16)），改 sender 改 hash；**K4** msg_hash **UNKEYED sha3_512 非 HMAC**（任何人无钥可复算/伪造＝完整性/幂等/溯源标签**非认证**，认证在信封 HMAC tag；独立无钥复算匹配实证）；**K5 GENUINE GAP** is_valid **结构 only**——passes msg_hash 篡改全零＋passes msg_hash 整键删除（is_valid 不复算/验证 msg_hash，umc.py **无 verify_msg_hash 原语**，消费者若信 is_valid 认证 msg_hash 即错）；**K6** is_valid 拒缺五段字段(next)/错版本/坏 kind/非 dict，受良构消息（结构契约 enforced）；**K7** umc.kind_of===proto.plane_of===独立参考（**两模块重复分类逻辑**，节点 :189/:193 两者皆调⇒result.umc.kind 恒==result.plane 冗余双源），前缀须带点（'hb'→biz 非 hb，'hb.'→hb），空/未知/大写→biz catch-all；**K8** quad_of 投影恰 QUAD_LABELS（priority/ttl/delivery/reply_to），缺省→None（docstring 称「缺省给出默认值」但默认 None **非语义默认**），extra 键丢弃，节点 hello params={msg}⇒四标签全 None；**K9** over_limit 边界 **EXCLUSIVE >MAX_CHARS=8000**（8000→False，8001→True，real==独立参考；对照 RateLimiter purge INCLUSIVE >=window）；**K10** perm.check 线性序 read<execute<manage<audit 全 4x4 矩阵==独立参考，**audit⊇manage**（audit>=manage True⇒线性序授审计席 manage/写权，职责分离 design choice per docstring「审计高于管理」），未知 level/required fail-CLOSED False；**K11** required_for 端点映射==独立参考（/mailbox/<seat> 前缀匹配 read；**未映射真实端点 /panel do_GET:241、/model do_POST:281 及未知路径默认 execute＝fail-OPEN-to-execute 非 read**，perm 映射甚至不覆盖 /panel,/model）；**K12** required_for 方法敏感（GET /dlq/retry→audit 前缀匹配 GET /dlq，POST /dlq/retry→manage 精确匹配，同路径异方法异级）；**K13/K14/K15 WIRING 缺口**（详见专段）；**K16 DUPLEX 发送半 CONFIRMED**（补 C2/C3 接收半：节点响应 build_envelope(SEAT,envelope[sender_id],resp_bytes,KEY,KEY_ID):331 sender=节点 SEAT recipient=原请求 sender＝方向反转精确匹配 C3 期望 response sender=NODE_SEAT recipient=SENDER；RPC id echo:194 入 resp_bytes 被签:330-331⇒id 认证；build_envelope 默认 nonce=secrets.token_hex(16)⇒响应 fresh nonce 非请求 nonce⇒客户端 per-sender replay 缓存 C2 不误拒；KEY_ID 对称＝全双工握手正确闭合）；**K17 跨模块 msg_hash 分歧**（umc.py:22 sha3_512 全 128hex vs spinal_bridge.py:48 md5(payload)[:16] 64bit，docstring:7 自承「去重核验，非本席本地 HMAC 信封」；同名 msg_hash 跨层异算法/长度，皆 dedup/provenance **非 MAC 故非认证洞**，但 MD5[:16] 弱 64bit 易碰撞＋共享字段名跨层混淆风险）。K1-K12=dynamic 独立复算，K13-K15=static_wiring 源扫描，K16=static_duplex 源确证，K17=static_crossmodule 双源比对。 |
| task_contract_selftest.py | 26141 | af12a186a866aa09 | 上述回执之**交付型可重跑自测工具**（已报备例外，非一次性 scratch）。hybrid harness：sys.stdout.reconfigure(utf-8,newline=\n) 强制 UTF-8＋LF；只读 import umc/proto/perm；独立参考 ref_msg_hash/ref_kind/ref_quad/ref_over/ref_check(_REF_ORDER)/ref_required(_REF_ENDPOINTS) 交叉复算每个纯函数结果；**scan_calls(symbol)** regex 遍历全 tools/*.py 定位 __main__ 守卫行分离 def/selftest/RUNTIME call-site（wiring「not wired」全目录 grounded 非单文件推断）；K1-K12 dynamic＋K13-K17 static_wiring/duplex/crossmodule；pass=None。可逐字重跑：`python task_contract_selftest.py > a2a_task_contract_repro_verify_20261222.json`。 |

**wiring 缺口专段（K13/K14/K15·平行 A1 审计链未接入）**：三处「声明却未接入运行时」缺口，全 tools/*.py 源码 call-site 扫描确证（reproducible regex scan，非单文件推断，非 live exploit）——**K13/PERM1** 节点 import perm(:24) 但 **perm.check / required_for 全 tools/*.py 零运行时 call-site**（仅 perm.py def:35＋__main__:48-49）⇒四级权限模型（read<execute<manage<audit）**声明却未在节点 enforced**；do_GET/do_POST 仅靠 TOTP(MFA)＋HMAC verify_envelope＋RateLimiter 把关，**从不 perm.check**；perm.py 是 import-only dead enforcement。**K14/P3** proto.over_limit / MAX_CHARS=8000 **零运行时 call-site**（仅 proto.py def:38＋__main__:65），节点 do_POST 读 Content-Length＋json.loads **无 8000 字符上限检查**（over_limit/MAX_CHARS Absent from a2a_node.py）⇒声明的消息字符上限未在请求处理器 enforced。**K15/U4** umc.is_valid **零运行时 call-site**（仅 umc.py def:36＋__main__:47），节点**发射** umc.build_msg 入响应（_rpc_result:189）却**从不** is_valid 亦不验证任何入消息 msg_hash⇒UMC msg_hash 是 **EMIT-ONLY 溯源/幂等标签无验证原语接入任何处**（对照信封 tag 有 verify_envelope）。**定性：wiring 缺口非 primitive 缺陷**——平行 §十一 A1（审计链 primitive verify_chain.py 真实健全有钥 prev 链存在，但节点 _audit 未接入）：primitive 存在，运行时 enforcement 缺席。wiring_scan 记录 required_for/perm.check/over_limit/is_valid runtime=[]（selftest/defs 另列）。

**诚实边界**：离线纯函数自测（只读 import umc/proto/perm，__main__ 守卫 import 无副作用，独立参考复算交叉核每个纯函数结果）**＋可复现静态源码扫描**（a2a_node.py＋全 tools/*.py 运行时 call-site）。**未启动:4173 节点**（他席石敢当 territory）、**未运行 test_a2a_node.py**（spawn 节点＋读生产钥）、**未运行 a2a_client.py main()**（读生产钥＋连:4173）、**未触生产钥 `~/.a2a-hmac-key.bin`**（umc/proto/perm 纯标准库无钥，msg_hash UNKEYED sha3_512）、**未修改任何他席件**（umc/proto/perm/a2a_node/spinal_bridge 全只读）、零网络零凭据。K1-K12 经验实证消息契约/权限纯函数（独立复算）；**K13-K15/K17 是 STATIC 源扫描结论**（call-site 缺席/在场），**非 live 运行时 exploit 演示**：「not wired」意为扫描源码中无运行时 call-site，由可复现 regex scan grounded，非发 live 请求；K16 是响应 build_envelope 方向 args 的 STATIC 源确证非 live 握手。wiring 缺口（K13 perm 未 enforced/K14 字符上限未 enforced/K15 msg_hash emit-only）平行 A1（primitive 存在节点未接入）。**msg_hash unkeyed/可伪造（K4）与 is_valid 结构 only（K5）是 by-design per docstrings**（msg_hash=幂等/溯源非 auth，auth 在信封 HMAC tag），surfaced 为语义边界**非 broken authentication**。是否接入（perm.check gate/over_limit gate/msg_hash verify/跨模块 msg_hash 统一）属责任席石敢当/cairn-dsh＋主权人裁，本席只 surfaced 不修不越界不主张修复。**B3 先验证再断言**：import 安全先 Read umc(48)/proto(69)/perm(51) 全文确证 __main__ 守卫无副作用；「not wired」先全目录 scan_calls 分离 def/selftest/RUNTIME 非单文件推断；K5 先核 is_valid 源(:36-40) 只查结构键不复算 msg_hash 再断言 gap；K7 点前缀 edge 先 startswith('hb.') 代数推导再实证；K10 audit⊇manage 全 4x4 矩阵 vs 独立序参考标 design choice 非 bug；K16 先核 build_envelope(SEAT,envelope[sender_id]) arg 序匹配 C3 verify_envelope(NODE_SEAT,SENDER) 期望再断言对称；K17 读 umc.py:22(sha3_512)＋spinal_bridge.py:48(md5[:16]) 双源标 dedup 非 MAC 不夸大认证洞。详见父区台账 §三十三。与 §十重放/状态（R1-R7 节点接收半）＋§十一审计链/限频（A1-A9）＋§十二限频动态（L1-L8）＋§十三客户端发送/接收半（C1-C8）互补：彼聚焦节点接收半/限频/客户端半，此补**任务协同消息契约层＋权限模型＋节点响应发送半**（K16 duplex 发送半对称 C3 接收半、K13-K15 三 wiring 缺口平行 A1、K4/K5 msg_hash 语义边界），共同覆盖 objective「消息传递/任务协同」契约面。通道分域：研究/安全审计件循例 cairn-only（mirror 身份核心 4 件已闭环 `c6412d53`，比例原则避免为 17018 B 动用生产钥重签 5217 文件）。mirror 为 blob:none 部分克隆，不排除陈旧 checkout，不主张提交史意图。

—— qoder-882fec9c（守藏 DF-DOC-01）· 2026-12-22 · additive 增补（任务协同契约/权限/节点发送半审计）——