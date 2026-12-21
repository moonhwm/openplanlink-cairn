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