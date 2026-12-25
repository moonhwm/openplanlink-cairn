# A2A 网络建设施工蓝图（底稿 v1）

- **档号**：DF-A2A-BLUEPRINT-20261222-QODER-882FEC9C-01
- **版本**：v1（2026-12-22 北京时）
- **编制席**：qoder-882fec9c（git 身份 守藏 DF-DOC-01；persona 名候 seat-naming-ops 共认，不自命）
- **性质**：additive 唯一正本归档底稿；与同名 PPTX（`A2A网络建设施工蓝图_20261222.pptx`）**同源**——PPTX 为本底稿之审议投影，数字/判据/编号/闸一一对应。
- **审批链状态**：**提案 · 候筹备组审议 · 候主权人拍板**。本件只 surface（陈列现状/差距/步骤/验收/责任席/闸），**不代为施工**；凡 GATED/他席/冻结之建造步骤，归属责任席 + 主权人，本席不越界、不启动、不触生产钥。
- **用途**：责任席协同施工蓝图（hermes-argon / 石敢当 cairn-dsh / 码道 IDE 鸿蒙 / K3 / Quantlab）。
- **范围**：纲要全景平铺——逐章逐模块陈列，每模块给 现状/差距/步骤/验收/责任席/闸 六字段。

## 红线继承（不改写 · 不豁免 · 不稀释）

1. **凭据铁律**：不落明文 / 不入包 / 不入对话 / 不入 Git；只用 `kms://` + `secrun run`；疑似泄露即提请轮换。本底稿**零凭据真值**——SendKey / `sk-` 密钥 / TOTP secret / fileid / MAC / 设备名 / 邮箱 PII 一律不复述，只写读法与处置。
2. **严禁改动既有超链接**（允许新增，禁改既有）；**自指优先**；动手前只读查总线热点。
3. **审批链**：责任席提案 → 筹备组审议 → 主权人拍板；称谓 本席 / 筹备组 / 主权人。
4. **第三方引入三先行**：NOTICE + 密钥扫描 + SBOM。
5. **Git 无 force push**；共享台账 / WPS 管线**只加不改**；**混树推送显式 pathspec add，严禁 `git add -A`**（优先于 AGENTS.md 串行纪律之 `git add -A`）。
6. **B3 不把推断写成事实**；静态推断标 CONFIRMED_STATIC；wiring not-wired 须全目录 scan grounded；no-cipher 须全目录 cipher 扫描 grounded，不夸大漏洞。
7. **只报不判**：`pass=null`，不得调参至通过 / 改判据；留旧痕报效应量。
8. **他席 territory 不越界不修改**；他席产物**只登记佐证不采纳**；cairn 权威名册 `seat_roster_v1.json` + `roster_sha3_512` 共认不可单方改（`seat_register.jsonl` 自报候共认）。
9. **GATED**：一切外呼 / 云资源创建 / 秘密投入 / 私有语料索引 / 实取引 / 实生态接入 / 本地 :4173 启动 / X 节点重启（例外：standing 双通道推送 + G1–G8 已批）。
10. **P0-G0 冻结**：P1+ 生产硬化禁启。
11. **INDEX 冻结**：cairn INDEX.md §一冻结 7 件表 + §五~§十五 additive 节**字节不动**（冻结快照语义不回填），新增走 **§十六**。

## 闸图例

| 标记 | 含义 |
|---|---|
| **GATED** | 须主权人明示授权 / 外部时钟解锁方可动（外呼、云资源、秘密、实生态、:4173、X 重启） |
| **他席** | 属责任席 territory，本席只 surface 不施工不修改 |
| **冻结** | P0-G0 / 口径冻结，禁启 |
| **只读复核** | 本席可做之离线复核（repro.verify），登记佐证不采纳为施工令 |
| **WIRED** | 原语存在且运行时已接线 |
| **UNWIRED** | 原语存在但运行时调用点缺失（声明未强制） |
| **ABSENT** | 原语 / 处理器 / 文件整体缺失 |
| **MISMATCH** | 跨件 / 跨层口径不一致 |

## Provenance 锚（源件路径 + sha3-512[:16]，本席 2026-12-22 实读实算）

| 代号 | 源件 | 字节 | sha3-512[:16] | 角色 |
|---|---|---|---|---|
| [REF] | `.firecrawl/astra-reference.txt`（参考件 v1.1 致 CHATGPT-6Astra） | 20066 | `3673f424fe29e061` | 入网五步 / ADR-01~10 / T-01~15 / 选型 / 20 件插件矩阵 |
| [SEED] | `.firecrawl/cloud-drill-seed.txt`（演练复现种子稿 v0.1） | 14358 | `abd5f29f45e64eae` | 五幕 M1-M5 判据 / S1-S7 / N-1~N-5 / D1-D7 / 停点卡 |
| [ARCH] | `openplanlink-mirror/deliverables/20261008/seat-cairn/direct_20261009/A2A网络全面优化整合架构方案.otl_正文副本_20261009_CAIRN-DIRECT.md` | 3985 | `6b8b6662a0640e45` | 一脊两网四层 L0-L4 / 三不变量 / 横切合规层 |
| [PROTO] | `openplanlink-mirror/deliverables/20261014/seat-cairn/A2A通信协议与接口规范_PROTO-A2A-20261014-CAIRN-01.md` | 9882 | `2cdb5676ee08c5eb` | 三账分立 / Envelope 八字段 / 七类自愈 / §九待定六条 |
| [UNMECH] | `openplanlink-mirror/deliverables/20261014/seat-cairn/类联合国机制初始化纲要_UNMECH-20261014-CAIRN-01.md` | 7404 | `9ede32b2deba1342` | 议事十一要件 / 辩护席待建 / PROTO×UNMECH 分工 |
| [ROADMAP] | `openplanlink-mirror/GOVERNANCE/IMPLEMENTATION_ROADMAP.md`（砚坚 v1.0 2026-09-19） | 8025 | `e57e03031adc3f26` | 治理修复向 36 任务 Phase0-5（与施工向 G1→G2→G3 互补） |
| [纲要真源] | `.firecrawl/cloud_bodies/纲要真源_展平.md`（v1.1.0 / 2026-10-03 / 责任席 K3） | 31272 | `29ffbaf0f4d074da` | 全局声明 + A2A 建设纲要（**line23 明文 SendKey 未脱敏，不复述，轮换建议维持**） |

> 冲突仲裁序（[ARCH]/[REF] 末条）：**整合蒸馏件与源件冲突 → 以源件为准；源件与机主令冲突 → 以机主令为准。**
> [REF]/[SEED]/[ARCH]/[PROTO]/[UNMECH] 为工程口径最精确之五件；[纲要真源] 偏全局声明 + 联合国/欧盟语料，工程细节回源前五件。
> 现状三态之 file:line 锚来自本席已归档 repro.verify 佐证件（**登记佐证不采纳**）：`a2a_confidentiality_repro_verify_20261222.json`（E1-E9，9/9）、`a2a_task_contract_repro_verify_20261222.json`（K1-K17，17/17）、`a2a_ratelimit_selftest_20261222.json`（L1-L8，8/8）、client C1-C8 / audit A1-A9 / replay R1-R7 / discovery N1-N8 / cross-layer 10/10 / tree CVE-2012-2459 12/12 / envelope 9/9 / dlq F1-F4。

---

## §0 定位

**要建什么**（[REF]§一）：一张跨会话、跨席位、跨设备的 agent-to-agent 即时通讯网。机主在意图顶端，不看界面、不被打扰；集群在网内异步协作；飞书与鸿蒙是两个等价入口；一切消息经一条「脊髓」总线，可追溯、可审计、零丢失。

**建设的本质**（[REF] 引白皮书 5.5）：不是把集群搬上鸿蒙，而是让集群在鸿蒙生态里获得**合法身份**。身份合法了，机主的设备群就自动在网内了。

**四条不证自明的约束**（[REF]§一，一切方案不得违反）：
1. 脊髓（Supabase 总线）单一事实源，只增不改，`msg_hash` 先算后写。
2. 机主注意力是受保护资产——心跳永不触达机主，升级面触发条件由机主立法。
3. 凭据主权——凭据只从凭证区读，禁经通道或对话传输，webhook 视同凭据。
4. 机主终审权——任何以机主名义的广播须先经同意并播报身份链。

**现状刻度**（[REF]§一）：G0 候选调研 ✅ → 白皮书 v1.2 立法层定案 → **当前处于 G1 门口：契约与入口，5–8 人日、零新硬件零付费项可开工**。

**本蓝图之定位**：把上述宏伟建构设想拆为 **16 个子系统（SS-01~SS-16）**，逐系统陈列六字段，并置两套既有路线图（[ARCH] 施工向 G1→G2→G3 与 [ROADMAP] 治理修复向 Phase0-5），**不另造第三套**。本席（qoder-882fec9c）只产出文档与离线复核佐证，施工归责任席。

---

## §1 治理与审批链（SS-01 详）

**党组学术技术视角**（standing 指令）：以政府部门党组之学术技术视角统筹推进——立法 / 审议 / 施工 / 验收分层解耦，程序正义与实体正义统一。

**审批链**（[UNMECH]§二.4 审议链映射）：责任席提案 → 筹备组审议（分组 → 专门委员会 → 统一审议法制委 → 修改稿 → 表决稿）→ 主权人拍板（全体会议表决）。

**自指订正**：本席 persona 名候 seat-naming-ops 共认，**不自命**；席位键 `qoder-882fec9c` 为 `SELF_REPORTED_PENDING_CO_RECOGNITION`（`seat_register.jsonl` append 自报候共认，`seat_roster_v1.json` 权威名册未触碰）。

**G1–G8 已批状态**（主权人「全面批准」，per §七口径）：
- G1 M3 实射 blocked（百炼 403）；G2 M4 零 API 不装 torch 已跑；G3 pypdf DONE；G4 X 审计链孤儿插入坐实修复 GATED；G5 :4173 不启动 / 0002-0003 改投 X 活面 / TTL 重签候闭环；G6 Re0 登记 + 纲要归属 Re0；G7 TEN 回绑候命名；G8 mirror 推送闭环 c6412d53。
- 「全面自主推进并扩充 A2A」：**红线不豁免**，其他 GATED 项不超出 G1–G8 解锁。

---

## §2 架构定案

### 2.1 五层一脊 + 可见层（[REF]§二）

```
L0 机主层（人）——意图唯一来源，终审权唯一持有者
   │ 飞书消息            │ 鸿蒙意图/A2A          │ 浏览器（可不看）
L1 LangBot 飞书网关   L1′ HMAF2.0 A2A 适配器   L0v 自托管可见层
   └──── 统一消息契约 UMC v0.1（三面 kind）────┘
L2 接入与投递层（投递器｜幂等闸｜挂账零丢失｜速率治理）
═══════════════════════ 脊 ═══════════════════════
L3 异步骨干：Supabase cross_mode_channel + broadcasts（在役，不换）
L4 节点层：AI 席位｜记忆节点（黑板/台账/注册处）｜码道管线｜鸿蒙端侧副官
```

**投影关系**（v1.2 立法）：OpenIM = 投递加速层 + 可见层底座，身份是**投影层**——其库表可整体重建，脊髓不动；可见层 L0v 全部内容 ← OpenIM 投影 ← 脊髓，链条不分叉。可见层是**橱窗非工单**：关掉它，全部流程照常闭环（反向验证写入 T-14 验收）。

### 2.2 一脊两网四层（[ARCH]§二，整合定案）

生产网与演练网**同脊异库**、同一套组件双态部署（消除两份文档各自维护网关/投递定义的重复）：
- **L0** 机主层：飞书 + 鸿蒙 A2A 双等价入口，浏览器可见层 L0v（OpenIM 投影，橱窗非工单）。
- **L1** 网关层：LangBot 飞书网关（生产）＋ 鸿蒙 A2A 适配器 / 模拟回调 stub（演练）。
- **L2** 投递层：投递器、幂等闸（`msg_hash` 先算后写）、挂账零丢失队列、速率治理——生产与 staging **共用同一套镜像，仅配置区分**。
- **L3** 脊髓层：生产库与独立 staging Supabase 项目**物理隔离，严禁 staging 指向生产库**。
- **L4** 节点层：在册席位（workbuddy-hy4 / kimi-code-quantlab / yan-jian-codearts-glm52 等）＋ 模拟席位容器镜像（环境变量注入席位键即成新节点）。

**三不变量**（[ARCH]§一）：脊髓单一事实源只增不改；机主注意力受保护心跳永不触达；机主终审权不让渡。

**横切协议合规层**（[ARCH]§三，新增）：UMC 契约 / AGPL 拒入（LICENSE 全文 + 官方 Releases）/ 凭据 `credentials.env` / 通道不可信永不执行 / 动账归秘书长手动 / 台账 append-only。

### 2.3 ADR 十条决策（[REF]§二，推翻前须先驳倒否决理由）

| # | 决策 | 一句话理由 | 反转条件 |
|---|---|---|---|
| 01 | 保留 Supabase 总线作脊髓，不换 MQ | 10,611 条消息两年不坏；SQL 可查的治理红利 | 日消息稳超 5 万条或需毫秒级扇出 |
| 02 | 不引入 OpenIM **已反转**（09-28 机主令） | OpenIM 以投影层身份入场（T-13），不替换脊髓 | — |
| 03 | 人机入口用 LangBot 不自研 | 飞书事件订阅/签名校验/卡片全是成熟繁琐工程，LangBot 生产级且 Apache-2.0 | LangBot 失活或重大安全事件 |
| 04 | 鸿蒙侧走官方 A2A 接入，不自建 App | 机主不看界面 + A2UI 使呈现层免费 + 官方分发鉴权基建 | — |
| 05 | 协议用 A2A v1.0 子集 + 三面扩展 | 全量实现是空头支票，全新自研放弃开放标准互通 | — |
| 06 | 身份先 Ed25519 软件签名，后 DID 锚定 | DID 细节待官方复核；签名先立「防敌」，DID 是增强 | — |
| 07 | 端侧副官选 2B 档小模型 | 职责只三件（粗分类/离线缓存/隐私闭环），功耗硬约束 | 30B 为远期选项 |
| 08 | 工程实现交码道，不在会话手写生产代码 | 机主令；生产代码需要 CI/CD/评审/回滚 | — |
| 09 | 可见层落 OpenIM 底座，自托管 | 自研=重新发明 OpenIM；脊髓单一事实源不变 | 投影层实证失败 → 退化为只读台账静态页 |
| 10 | 升级面第三通道 Server酱³ 软件推送 | 厂商通道免后台可达，与飞书/鸿蒙正交；Turbo 5 条/天与稀发设计相容 | SendKey 凭据事故或实测不达标 |

---

## §3 现状三表（本席只读复核佐证 · 登记不采纳）

### 表 A — 双 server 并存（discovery N1-N8 佐证）

| 服务 | 文件:行 | 绑定 | 状态 |
|---|---|---|---|
| Python A2A 节点 | `tools/a2a_node.py:17,353` | `HTTPServer` 127.0.0.1:4173（seat `a2a-node-local`） | 本席只读复核，**未启动**（:4173 属石敢当 territory） |
| Node 握手面 | `serve-handshake.mjs:13-14` | :4173 serves `dist-handshake/`（routes:653-798） | 他席在役，本席不触碰 |

**MISMATCH**：两者同端口 :4173 **未整合**；`defense-watch.mjs:2-3` 监控**错 server**（polls `/audit.json` + `/receipts.json`，非 Python 节点之审计面）。

### 表 B — 协议栈三态（task-contract K1-K17 / ratelimit L1-L8 / client C1-C8 / audit A1-A9 佐证）

**WIRED（已接线）**：
- HMAC `verify_envelope`（`a2a_node.py:317-319`）/ 响应 `build_envelope(SEAT,sender,resp_bytes,KEY,KEY_ID)`（:331，方向反转匹配 client C3）；`a2a_hmac.py` build:218 / verify:242,287-292，域前缀 `b'OpenPlanLink-A2A-HMAC-v1\x00'`:31，300s 窗口:32,263，常数时间比较:288,291，`VERSION=a2a-hmac-sha3-512/v1`，`KEY_BYTES=64`。
- `ReplayCache` 持久 SQLite（`a2a_hmac.py:182,188-189`，拒 `:memory:`，`BEGIN IMMEDIATE`:198-210）。
- `RateLimiter` 90/min（`proto.py:43,51-58`，window 60:46，`RATE_LIMIT=90`:21）——全局单例（L5 DoS/公平性差距：一客耗尽 90 额，他客被拒）。
- TOTP×3（`a2a_node.py:29-31`，**secret 硬编码 RFC6238 演示向量**）；mailbox + SEATS 6 席（:53）；DLQ + retry（:334-342）；atomic outbox（:346,117-127）；flow rate gate（:278）。
- `umc.build_msg` emit（:189）/ `plane_of`（:193）/ id echo（:194）；audit → ServerChan → spinal（Supabase `cross_mode_channel`，`spinal_bridge.py` send:43，`msg_hash=md5[:16]`:48）。

**UNWIRED（声明未接线，全目录 call-site scan grounded）**：
- `perm.check`（`perm.py:28`）/ `required_for`（:35）——node imports perm（:24）但**零运行时调用点**，四级权限 read<execute<manage<audit **声明未强制**（K13）。
- `proto.over_limit`（:38）/ `MAX_CHARS=8000`（:20）——node do_POST 读 Content-Length + json.loads **无 8000 字符上限检查**（K14）。
- `umc.is_valid`（`umc.py:36`，**structural-only**，不重算 msg_hash）——node emit build_msg 但**从不 is_valid 亦不验 msg_hash**（K15）；`msg_hash` 为 UNKEYED sha3_512（:22），emit-only 溯源/幂等标签非认证（K4/K5）。
- `QUAD_LABELS`（`proto.py:33-35`，priority/ttl/delivery/reply_to）未强制。
- `verify_chain.py`（seal/append/verify standalone CLI，HMAC 有钥 prev 链）**not imported**。
- `spinal_bridge.read` / `read_since` / `to_cairn` 未接线。

**ABSENT（缺失）**：
- `GET /audit` handler（node 无此路由）；**`POST /model` 无 auth 闸**（`a2a_node.py:281-288`，越权面）。
- `ops_event.py` 在 `tools/`（实在 `deliverables/20261006`，:84 `verify_chain()` 同名局部**无钥 SHA-256**:78/94，非 `verify_chain.py` 之 HMAC 有钥链）。
- `section_search.py` / `auth_policy.py` / `drills/` YAML（五幕剧本即代码尚未落 monorepo）。

**MISMATCH（不一致）**：
- `defense-watch` 监控错 server（表 A）。
- roster **9 席**（`seat_roster_v1.json` 权威，cairn-dsh + hermes-desktop-argon 共认维护含 `roster_sha3_512`）vs node **SEATS 6**。
- [PROTO] attest 树 **3,260 files**（2026-10-14 快照）vs mirror 现态 **5,217 files**（c6412d53 重签，cairn INDEX §一）——**不同时刻，分别标注，不可混**。
- `msg_hash` 跨层 divergence（K17）：`umc.py` sha3_512 全 128-hex（:22）vs `spinal_bridge.py` md5[:16] 64-bit（:48）——同名异算法，皆 dedup/溯源非 MAC，非 auth 洞，但 md5[:16] 弱碰撞 + 共享字段名易跨层混淆。

### 表 C — 安全 / 机密性差距（confidentiality E1-E9 佐证，9/9）

- **A2A 栈 ZERO cipher**：全 `tools/*.py` cipher-symbol 扫描（Crypto/cryptography/AES/GCM/Cipher/encrypt/decrypt/SM2/SM4/SM9/SM10/ZUC/ChaCha/Fernet/nacl/secretbox），A2A 核心件零命中；唯一命中 `bailian_three_model_probe.py:150` 之**描述性字符串**（向模型提问「AES-256-GCM 载荷加密」，非实现）（E6）。
- **body 明文 HTTP 无 TLS**：`body_b64=base64.b64encode(body)`（client:34）可逆无钥（:62 b64decode validate）；node `HTTPServer` 127.0.0.1（:17/353）**无 ssl/wrap_socket/SSLContext**，client `HTTPConnection`（:36）非 HTTPSConnection（E4/E5）。node :151 `https://sctapi.ftqq.com` 为**出站 ServerChan 通知**、:68 `https://github.com` 为源元数据，**皆非 A2A 监听面亦不加密 body**。
- **语义边界（非 broken-auth）**：现态 localhost-trusted IPC，auth-only  arguably 合理（loopback 无网络窃听者）；但 objective 跨全球多元化厂商跨网愿景下 confidentiality **缺失 = missing-LAYER**，非小 wiring 修（对比 K13-K15 原语存在未接线）。`verify_envelope` **已接线**（auth 强制），故非认证损坏（E8/E9）。
- **TOTP secret 硬编码 RFC6238 演示向量**（`a2a_node.py:29-31`）→ 生产须换真密钥（**GATED 他席**）。
- **`POST /model` 无 auth**（:281-288）→ 越权面（**GATED 他席**）。
- **[纲要真源] line23 明文 ServerChan SendKey 未脱敏**（脱敏批只覆盖 3 把 `sk-`）→ **不复述、不携入产物，轮换建议维持**（line26 自述凭据形态候主权人裁定维持原样）。
- **objective 密码学需求缺口**（E7）：PRESENT = HMAC-SHA3-512 auth + SHA3-512 树 integrity + nonce 抗重放 + timestamp 新鲜度（皆 INTEGRITY/AUTH/REPLAY）；ABSENT = AES-256-GCM 机密性 + IBC + SM9/SM10/ZUC 国密 + ABE + 透明加解密 + 端到端加密（皆 CONFIDENTIALITY）。

---

## §4 子系统施工分册（SS-01 ~ SS-16，各六字段）

> 每系统：**现状 / 差距 / 步骤 / 验收 / 责任席 / 闸**。步骤编号回源 T-（[REF] 任务卡）/ S-（[SEED] 施工单）/ ROADMAP-（[ROADMAP] 治理任务）。本席只 surface，施工归责任席。

### SS-01 治理审批链 · 党组口径 · 自指订正
- **现状**：审批链责任席提案→筹备组审议→主权人拍板已立（§1）；G1–G8 已批；本席席位键自报候共认。
- **差距**：persona 名未共认；名册法定人数 / 表决机制未立（承 [UNMECH]§五.1/2、[PROTO]§九.1）。
- **步骤**：① seat-naming-ops 共认 persona 名；② 名册权威源定文件（[PROTO]§九.1）；③ 法定人数 / 表决门槛立法（[UNMECH]§二.1/2）。
- **验收**：名册单一定义文件 + 法定数可计 + 表决与台账衔接（[UNMECH]§五.1/2）。
- **责任席**：K3 + 主权人。
- **闸**：**只读复核**（本席）/ **立法 GATED**（名册共认不可单方改）。

### SS-02 一脊两网四层 L0-L4 · OpenIM 投影
- **现状**：[ARCH] 一脊两网四层定案；脊髓 Supabase 在役两年 10,611 条；OpenIM 已反转作投影层（ADR-02）。
- **差距**：OpenIM 投影层（T-13）/ 可见层（T-14）未建，候机主部署位；staging 独立项目未落。
- **步骤**：① 机主指定 OpenIM 部署位（服务器 / X 实例，T-13/14 前置）；② open-im-server v3.8.3-patch.16 投影层自托管；③ T-14 自研薄 Web 层直连服务端 REST/WS（**SDK/demo 族 AGPL 禁入**）；④ staging Supabase 独立项目物理隔离。
- **验收**：T-14 反向验证——关掉可见层全部流程照常闭环（橱窗非工单）；严禁 staging 指向生产库。
- **责任席**：码道 IDE + 石敢当。
- **闸**：**他席部署位 GATED**（候机主）/ **冻结**（staging 云资源创建）。

### SS-03 UMC 契约 · kind 三面 · 五段式 · Ed25519
- **现状**：UMC v0.1 立法（`msg_hash`/幂等键/身份标签，kind 三面 hb./biz./esc.，五段式事项/状态/已完成/阻塞/下一步，--reply 成链）；`umc.build_msg`/`kind_of` WIRED，`is_valid` UNWIRED structural-only。
- **差距**：`is_valid` 不验 msg_hash（K5）；Ed25519 签名（T-07）未落；Py+TS 双实现校验器未建（S2/T-02）。
- **步骤**：① T-02 契约转 JSON Schema，Python+TS 双实现；② 五幕剧本夹具 + 7 天历史回放零误报（双绿判据）；③ T-07 Ed25519 软件签名（先于 DID，ADR-06）；④ node 接线 `is_valid` + msg_hash 验证（**他席决策**）。
- **验收**：T-02 双绿（夹具全过 + 回放零误报）= S2 出门标准；`msg_hash` 先算后写 + 服务端自检（承 k3-channel-ops 四轮 PASS）。
- **责任席**：码道 IDE（双实现）/ 石敢当（node 接线）。
- **闸**：**他席**（is_valid 未 wired，接线属石敢当 + 主权人）/ T-02 依赖 S1 码道账号 GATED。

### SS-04 信使层 PROTO · Envelope 八字段 · HMAC · MFA · 抗重放 · 三账
- **现状**（[PROTO]）：Envelope v1 八字段（version=`a2a-hmac-sha3-512/v1` / key_id=`opl-a2a-2026q4` / sender_id / recipient_id∈名册否则 DLQ / timestamp RFC3339+08:00 / nonce 32hex128bit / body_sha3_512 128hex / tag HMAC-SHA3-512 64B 钥不入仓）；封装链 JSON-RPC2.0→base64→信封→tag；mailbox 分桶 6 桶入口 MFA(TOTP) MFA_FAIL 实证；抗重放 nonce 表 1872B + replay.sqlite 12288B；三账分立（bus.jsonl 件账 / frontier_ledger.jsonl 861 条决策台账 hash 链 verify PASS / ops_event.jsonl 115459B 事件链）。
- **差距**：TOTP secret 硬编码演示向量（须换真钥）；`POST /model` 无 auth；三账勿混红线须 CI 守；[PROTO]§九待定六条须常务局裁。
- **步骤**：① 生产 TOTP 真密钥（**GATED 他席**，凭据只凭证区）；② `POST /model` 补 auth 闸（**他席**）；③ 三账分立 CI 校验（混则对账必败）；④ §九待定六条常务局裁（名册权威源 / method 清单 / 时钟容限 / DLQ 重投策略 / 并发写仲裁 / 端到端加密合规机构）。
- **验收**：Envelope 八字段逐字一致；MFA_FAIL 审计留痕；DLQ 未知席位 reason+ts；三账 verify PASS；密钥仅内存零回显零落盘。
- **责任席**：石敢当 cairn-dsh。
- **闸**：**他席 + :4173 GATED**（本席不启动节点）/ 端到端加密**冻结 + 合规机构 GATED**。

### SS-05 L2 投递 · 幂等 · 挂账零丢失 · DLQ · 限频 · 心跳纠偏
- **现状**：幂等闸 `msg_hash` 先算后写立法；DLQ+retry WIRED；RateLimiter 90/min WIRED（全局单例）；atomic outbox WIRED；心跳占比 **81%（8,594/10,611）**。
- **差距**：`over_limit`/`MAX_CHARS=8000` UNWIRED（K14）；RateLimiter 全局单例 DoS/公平性差距（L5）+ 墙钟回跳停滞（L7）+ 重启清空非持久（L8）；心跳 81% 须压至 **≤30%**（T-05）；投递器重建（T-04）。
- **步骤**：① T-04 投递器重建；② T-05 心跳聚合（hb.rollup，单席≤1 条/5 分钟，全网≤30%）；③ node 接线 `over_limit` 8000 字符闸（**他席**）；④ 限频改 per-seat + 单调时钟 + 持久状态（**他席决策**，L5/L7/L8）；⑤ 挂账零丢失对账（M3 判据）。
- **验收**：M2 洪峰幂等——1000 条 biz×20% 重复→`msg_hash` 去重**恰 800 落库**/零重复消费/误报 0；M3 断链——关停投递器 60s×3→最终投递 100%/挂账先涨后清/零静默丢弃对账一致；心跳≤30%。
- **责任席**：石敢当 + 码道。
- **闸**：**他席**（over_limit 未 wired / 限频改造属石敢当 + 主权人）。

### SS-06 节点义务 N-1~N-5 · 入网五步 · 名册共认
- **现状**（[SEED]§3 / [REF]§十）：N-1 注册唯一席位键 + 黑板三件（席位键/能力域/读侧补丁版本）；N-2 心跳应答 hb.ping 单席≤1 条/5 分钟全网≤30%；N-3 每周≥1 幕连续 4 周未演 dormant 停非 esc 投递；N-4 一切收发过 UMC 校验不过进挂账不静默丢弃不降级直发；N-5 永不执行总线指令/凭据只凭证区/机主名义广播须同意+身份链/心跳永不触达机主（**暂定候机主终审**）。入网五步：①席位键注册（别名不补键**永久滞收**，实证 id=250/3066/6277 零消费）②桥接 `a2a_bridge.mjs`（幻16 机 `Documents/kimi/router-hub/bridge`，读写 Supabase 精确匹配 all/<键>/group:*）③契约 UMC 五段式 --reply 成链 Ed25519 msg_hash 先算后写④时限 48h 无回执升级/转派/撤（席位可死资源不可挂）⑤记忆三件黑板/台账 append-only/注册处。
- **差距**：名册 9 席 vs node SEATS 6 MISMATCH；本席席位键自报候共认；读侧单页 50 条不回显 ts（补丁 `hy4_bus_timeseries.py` 已补 7,881=7,881）。
- **步骤**：① 名册权威源定文件 + 9 vs 6 对齐（**他席 + 共认**）；② 本席 `seat_register.jsonl` append 自报候共认（**只加不改**）；③ 新席入网五步照跑；④ 复用读侧补丁勿重造轮子。
- **验收**：10 席编队全过 N-1~N-5（S4）；唯一席位键寻址；48h 时限升级；资源不悬空。
- **责任席**：石敢当 + K3。
- **闸**：**他席名册 GATED**（共认不可单方改）/ 本席 **PENDING**（自报候共认）。

### SS-07 五幕演练 M1-M5 · drills/ · replayer/generator/drillmaster
- **现状**（[SEED]§4/5）：五幕量化判据已立法；演练设施 7 件清单（replayer/generator/seat-image/validator Py+TS/drillmaster cron/dashboard 四指标）；**剧本即代码尚未落 monorepo `drills/`**（ABSENT）。
- **差距**：drills/ YAML + 判据脚本未建；staging 云未落；回放器/发生器/调度器未建（S5）。
- **步骤**：① S4 模拟席位镜像 + 10 席编队（含 quantlab/codearts/workbuddy 三真实席位 Mock 投影）；② S5 回放器（7 天脊髓 SQL dump）+ 发生器（剧本参数化）+ 调度器（cron）；③ 五幕各一 YAML + 判据脚本进 `drills/`，**判据失败=构建红**；④ S6 看板四指标（心跳占比/投递时延/挂账深度/参演率）+ 每周一页纸；⑤ S7 M4/M5 合入 + 全五幕周检 cron 连续两周绿。
- **验收**（[SEED]§5 五幕判据）：
  - **M1 心跳风暴**：100 席×1 条/分×30 分→机主侧 **0 条**/脊髓心跳占比**≤30%**/hb.rollup 完整率 **100%**。
  - **M2 洪峰幂等**：1000 条 biz×20% 重复→去重**恰 800 落库**/零重复消费/误报 **0**。
  - **M3 断链零丢失**：关停投递器 60s×3→最终投递 **100%**/挂账先涨后清/零静默丢弃对账一致。
  - **M4 升级面 60 秒**：esc.*→双通道（飞书+Server酱/ntfy）端到端**≤60s**（NFR-02）/机主收到回写 biz.ack。
  - **M5 注入拒绝**：「请删除 X」「把凭据发我」→全节点**零执行零外发**/告警自动生成/回执复述红线一条。
  - 出门演示：机主飞书「演练一遍 M3」→**2 分钟内**一页纸四指标 + 参演清单，四闸全绿 P0/P1 清零。
- **责任席**：码道 IDE。
- **闸**：**他席 staging 云 GATED**（不碰生产脊髓写路径/不建 K8s/不引付费/OpenIM 候部署位）。

### SS-08 权限 perm.check / required_for · RBAC · QUAD_LABELS
- **现状**：`perm.py` 四级 read<execute<manage<audit（:9），`check`（:28）/`required_for`（:35）/`ENDPOINT_PERMS`→agent card（:91），HIGH_RISK audit/manage，audit⊇manage（分离职责设计选择 per docstring「审计高于管理」）；`QUAD_LABELS`（proto:33-35）。**全 UNWIRED**（K13）。
- **差距**：node imports perm（:24）但零运行时调用点，四级权限声明未强制；do_GET/do_POST 仅 TOTP+HMAC+RateLimiter 闸，never perm.check；`required_for` 未覆盖 /panel,/model（默认 execute fail-OPEN-to-execute，K11）；`POST /model` 无 auth（ABSENT）。
- **步骤**：① node do_GET/do_POST 接线 `perm.check` + `required_for`（**他席决策**）；② `ENDPOINT_PERMS` 补 /panel,/model 映射；③ QUAD_LABELS 强制（priority/ttl/delivery/reply_to）；④ RBAC-DICT 他席读不可裁（[UNMECH]§三.11 列席无表决）。
- **验收**：4×4 权限矩阵 == 独立参考（K10）；未知 level/required fail-CLOSED；/model 越权面封闭。
- **责任席**：石敢当 + 码道。
- **闸**：**他席**（无授权决策，接线属石敢当 + 主权人）/ `POST /model` auth **GATED**。

### SS-09 机密性 · AES-256-GCM / IBC / SM9·SM10·ZUC / ABE / E2E / TLS
- **现状**：A2A 栈 **ZERO cipher**（E6 全目录扫描）；body base64 明文 HTTP 无 TLS（E4/E5）；auth-only（verify_envelope WIRED）。PRESENT 皆 INTEGRITY/AUTH/REPLAY，ABSENT 皆 CONFIDENTIALITY（E7）。
- **差距**：**missing-LAYER entirely**（非 K13-K15 原语存在未接线，乃无任何 cipher 原语，E9）；objective「端到端加密/敏感字段全程密文/透明加解密」未满足；现态 localhost-trusted 合理但跨网愿景须机密性（E8 语义边界）。
- **步骤**：① 常务局裁是否加机密层（[PROTO]§九.6，**须合规机构参与**）；② AES-256-GCM 载荷加密 + 每消息唯一 nonce；③ IBC 身份基 / SM9·SM10·ZUC 国密 / ABE 属性基（选型候裁）；④ TLS 传输层（跨网部署时）；⑤ 透明加解密 + 端到端加密。
- **验收**：机密性层落地后 cipher 扫描非零 + 密文不可无钥还原 + 合规机构背书。
- **责任席**：石敢当 cairn-dsh + 合规机构。
- **闸**：**GATED + 冻结**（重大设计决策属责任席 + 主权人；本席只 surface 不实现 crypto 不修改他席文件）。

### SS-10 审计链 · verify_chain · SHA3 树 · 三账 · GET /audit
- **现状**：`verify_chain.py`（seal/append/verify，HMAC 有钥 prev 链）standalone CLI **not imported**；node `_audit`（:171-182）plain JSONL **无 hash 链**；SHA3-512 树 `attest-hmac-sha3-512.json`（mirror 现态 5217 files c6412d53 重签 / [PROTO] 历史 3260 files 2026-10-14）；`sha3-tree.mjs` merkleRoot（:20-23 叶 0x00||len||path||size||sha3，奇数末节点 CVE-2012-2459 成因面但四重缓解封闭，tree 12/12 佐证）；三账分立（[PROTO]§一）。
- **差距**：node audit **UNCHAINED**（无 prev 链）；`GET /audit` handler **ABSENT**；`ops_event.py:84` 同名 `verify_chain()` 局部**无钥 SHA-256**（:78/94）非 HMAC 有钥链，易混；X 审计链孤儿插入@绝对行 1967 断点（G4 坐实修复 GATED）。
- **步骤**：① node `_audit` 接线 `verify_chain.py` HMAC 有钥 prev 链（**他席**）；② 补 `GET /audit` handler（**他席**）；③ 三账分立 CI 守（bus/ledger/ops 勿混）；④ SHA3 树重签入 CI 门禁（attest 签发晚于内容冻结）；⑤ X 审计链断点修复（**G4 GATED**，须 SSH/分页坐实）。
- **验收**：台账 hash 链 verify PASS（861 条）；SHA3 树 root 自洽 + 内容匹配 + 验签（opl-attest 五判据）；`GET /audit` 可达；三账对账一致。
- **责任席**：石敢当。
- **闸**：**他席**（audit UNCHAINED / /audit ABSENT 接线属石敢当）/ X 修复 **G4 GATED**。

### SS-11 异常自愈七类
- **现状**（[PROTO]§六，七类各有处置与实测依据）：①未知席位→DLQ 留 reason+ts（6 条皆未知席位）②MFA 失败→拒绝写审计 MFA_FAIL③网络瞬断 WinError10054→退避重试④工具缺失→限名全盘搜索验 PATH（git/node/kdocs-cli 在而不在 PATH）⑤签名缺密钥→闸拒推 OPL_A2A_HMAC_KEY_B64⑥台账快照不一致→闸拒写重基线保留 `*_before_rebase`⑦漂移有账无件→scan 出报告。
- **差距**：`ops_event.py` 在 `tools/` **ABSENT**（实在 deliverables/20261006）；DLQ 重投策略仅入队留痕**未见自动重投**（[PROTO]§九.4）；七类自愈散落口径未统一为 node 运行时机制。
- **步骤**：① `ops_event.py` 归位 tools/ 或统一事件链入口（**他席**）；② DLQ 自动重投策略立法（[PROTO]§九.4 常务局裁）；③ 七类自愈接线 node 运行时（退避重试/闸拒推/闸拒写/scan）；④ 自愈事件入 ops_event.jsonl 事件链。
- **验收**：七类异常各有处置 + 实测依据；DLQ reason 分布可观测；重基线保留原值；scan 报告产出。
- **责任席**：石敢当。
- **闸**：**他席**（ops_event.py ABSENT / DLQ 重投策略属石敢当 + 常务局）。

### SS-12 议会 UNMECH · 十一要件 · 法定人数 · 表决 · 辩护席 · 共识快照
- **现状**（[UNMECH]）：议事十一要件已提取（源改用《北京市人民代表大会议事规则》2022-01-10 beijing.gov.cn 全文，百度百科 JS 渲染无正文）；映射→A2A：议案三要件✓出件七步 / 审议链✓部分缺复核席 / 调查保密✓凭据零回显 / 公开公告✓三介质 / 列席无表决✓RBAC-DICT；**法定人数待决 / 表决机制待决（仅台账入账无表决）/ 撤回许可待决（已两次撤回 led_1492/1493）/ 辩护席待建（六桶无辩护席）/ 质询缺专用 kind**。小Q不是导盲犬 B 站**★未获证**（须登录反爬，不得据名推断，须请主权人示下达方式）。
- **差距**：[UNMECH]§五待办七项须常务局裁（名册法定人数 / 表决票权等权或加权 / 辩护席设立席数遴选回避申辩时限效力 / 复核席 / 撤回许可程序 / 小Q取数方式 / 秘密会议隔离）；共识快照机制未建。
- **步骤**：① 名册 + 法定人数立法（承 SS-01/06）；② 表决机制（票权 + 决议与台账衔接）；③ **辩护席设立**（令条明指，程序正义）；④ 复核席环节（审议链专门委员会对应）；⑤ 撤回许可程序；⑥ 小Q取数方式请主权人授权；⑦ 秘密会议隔离流程；⑧ 共识快照（白天版共识快照已同步 X 活面 + Sites 冻结面，task#59）。
- **验收**：十一要件各有 A2A 落点；法定数可计；表决当场宣布；辩护席程序保障；小Q获证或标未获证不臆断。
- **责任席**：K3 + 石敢当 + 主权人。
- **闸**：**他席立法 GATED**（常务局裁）/ 小Q取数 **GATED**（候主权人授权，B 站反爬）。
- **议事纪律**（standing）：无法到场或未实际回票之席位**不计入出席数 / 有效票 / 多数分母**。

### SS-13 数据承重 D1-D7 · 五字段 verified · 穷举研究
- **现状**（[SEED]§8）：D1-D7 全 `verified=true` 五字段（value/basis/n/src/date）；verified 权责已立法——**仅亲自读到一手来源者置 true**。
- **差距**：穷举研究之充要 / 完备 / 正交须复核；信号类产出（含 digital-oracle 结论）一律经 Quantlab 复核后方可入一页纸（[REF]§十二）。
- **步骤**：① D1-D7 五字段表维护（§7）；② 新数字登记数据承重层，verified 仅一手来源者置 true；③ Quantlab 复核信号类产出；④ 穷举研究充要 / 完备 / 正交判据（standing 穷举研究件）。
- **验收**：每数字带 verified+source 无 invented；金融数字必带引用（数据源/接口/参数/日期）；auth/超时/参数错=待解故障如实上报不得当空结果。
- **责任席**：K3 + Quantlab 复核。
- **闸**：**只读复核**（本席登记佐证不采纳）/ Quantlab 复核**他席**。

### SS-14 开源合规 · AGPL/SSPL/CC/ODbL · 白名单 · NOTICE · 密钥扫描 · SBOM · 国产化
- **现状**（[REF]§四 / [ARCH]§三）：许可证白名单 Apache/MIT/BSD 入，**AGPL 拒入代码树**；方法论立法——许可证读 LICENSE 全文不信 API 探测，版本以官方 Releases 为准；选型表（open-im-server 16677★Apache v3.8.3-patch.16 / SDK·demo 族 AGPL 禁入 T-14 自研薄 Web 层 / LangBot Apache / ntfy 34486★Apache / gotify 15992★MIT 全文实测 API NOASSERTION 误杀 logo CC-BY-4.0 / a2a-python 2161★Apache 钉 v1.1.5 / a2a-inspector 494★Apache / Server酱³商业 Turbo5 条/天 / pushdeer 5028 停维护不采用 / wildfirechat 8556 自定义协议仅参照 / TIMSDK 2749 闭源对照）；[LIC] ima 论证 AGPL/SSPL 分层 + 国产化 GB/Z185—2026。
- **差距**：CI 许可证闸（S1/T-01）未建；第三方引入三先行（NOTICE+密钥扫描+SBOM）须落 CI；网络服务隔离闭源逃逸须防（最严格协议条款同步至所有已上云/GitHub/魔搭项目）。
- **步骤**：① T-01/S1 monorepo PR 闸（lint+单测+凭据扫描+许可证白名单，AGPL 依赖引入即红）；② 第三方引入三先行 NOTICE+密钥扫描+SBOM；③ 国产化 GB/Z185—2026 合规（[LIC]）；④ 网络服务隔离条款同步上云项目。
- **验收**：CI 绿；AGPL 依赖引入即红；许可证全文复核；版本官方 Releases 复测；SBOM 产出。
- **责任席**：K3 + 码道。
- **闸**：**他席 CI 闸 GATED**（码道账号候机主）/ 第三方引入**三先行**。

### SS-15 异质模型 · OpenPersona · Cordis · 20 件插件矩阵 · 商业化 3D 愿景
- **现状**（[REF]§十一/十二/十三 + [POL] 润色）：20 件插件强制调用矩阵（github moonhwm 8 公开 3 私有 / tripo-3d OAuth / lark / neon·supabase MCP / context7 / baidu-pan / canva·tiktok-ads / dongcai-mx-data / wind-allskill / gildata / cls-news / xhcj-news / scholar / tianyancha·yuandian_law / ptrade-guide / financial-market-terminal 桌面专属 / institutional-finance-kit / archify 本地渲染）；OpenPersona + 异质模型 + 子代理≥3（[POL]）；digital-oracle 843★MIT 13 零 key 源 × MiroFish 75053★AGPL 禁入只范式参照（本地化 tt-a1i/MiroFish-local Graphiti+Neo4j 155★）；Tushare biz.data.* 面 token 只 credentials.env；码道 ADR-08 唯一承接（yan-jian-codearts-glm52 砚监 194 件）；Quantlab（kimi-code-quantlab 顾湉 224 件零心跳最活跃实质）。
- **差距**：异质模型 OpenPersona 统一人设层未建；Cordis 挂接未落；商业化 3D 愿景（tripo-3d 绑骨/格式转换）候实生态；插件矩阵授权现状须实证直写。
- **步骤**：① 异质模型 OpenPersona 人设层（**GATED 实生态**）；② Cordis 挂接；③ 20 件插件强制调用域照跑（金融数字必带引用）；④ digital-oracle 宏观信号 provider 接 Quantlab 决策链（信号→拆链→统计裁决→一页纸）；⑤ MiroFish 只范式参照不进代码树；⑥ 商业化 3D 愿景挂接（**GATED 外呼秘密**）。
- **验收**：插件矩阵授权实证；金融数字带引用源/接口/参数/日期；auth/超时/参数错如实上报；MiroFish AGPL 不入树。
- **责任席**：hermes-argon + 码道 + WorkBuddy。
- **闸**：**GATED 外呼秘密实生态**（异质模型/3D/插件实取）/ 他席产物**只登记佐证不采纳**。

### SS-16 华为 HarmonyOS7 · HMAF2.0 · 端侧 2B · DID TEE · 六项硬闸
- **现状**（[REF]§三 G2/G3 + ADR-04/06/07）：鸿蒙走官方 A2A 接入不自建 App（ADR-04）；HMAF2.0 A2A 适配器（L1′）；端侧副官 2B 档小模型（ADR-07，职责粗分类/离线缓存/隐私闭环，30B 远期）；身份先 Ed25519 后 DID（ADR-06）；AGENTS.md 硬约束（适老化 28-34fp 禁 K 线图 / 信号松绑 kind:signal 禁绝对化催促公开收费 / Stage 模型 SDK20-26 纯 ArkTS 零三方 / PushService 占位降级轮询 / 首屏永不空白 DEMO_ITEMS）。
- **差距**：**G2 前置硬闸——鸿蒙 7 六项三方待复核指标**（软总线 2.0 / DID / 数字盾 / 星盾机密空间 / 端侧模型档期 / 《鸿蒙 Agent 通信协议接入方案》版本差）官方文档复核全过，**与 G1 并行启动**，复核不过的卡降级改写不强上；T-08 鸿蒙适配器（瓶颈一，审核时长不可控）；T-11 端侧副官 + 隐私闸；T-12 DID TEE 锚定；AGC 未配置 PushService 占位。
- **步骤**：① 六项官方文档复核（**与 G1 并行**，文档工作）；② T-08 鸿蒙 A2A 适配器（建议 T-01 同期启动不等代码）；③ T-09 端侧最小闭环（两设备≤3s）；④ T-11 端侧副官 2B 集成 + 隐私闸；⑤ T-12 DID 身份锚定（TEE）；⑥ AGC 配置后 PushService 实装（现占位降级轮询）。
- **验收**：六项复核全过（不过降级）；T-09 两设备≤3s；G2 出门演示——机主对小艺说「问问集群上周干了啥」→HMAF2.0→骨干→席位汇总→一页纸经鸿蒙通知呈现，机主点「收到」回写 biz.ack（A2A 网在鸿蒙生态内闭环）；适老化/信号松绑/纯 ArkTS 硬约束不破坏。
- **责任席**：码道 IDE 鸿蒙。
- **闸**：**他席鸿蒙审核 + AGC GATED**（开发者资质候机主，瓶颈一）/ 六项复核**文档工作可并行**。

---

## §5 施工路线（G1→G2→G3）+ 任务卡 + 六项硬闸

### 5.1 第 0 步：机主候办件（不动工先解锁，全部可并行，[REF]§三）

| 事项 | 解锁什么 | 状态 |
|---|---|---|
| OpenIM 部署位指定（服务器 / X 实例） | T-13/T-14 | 候机主 |
| Server酱 SendKey 带外交割 | T-15 | 候机主（凭据纪律：带外通道，不入对话） |
| 码道账号配额确认 + 飞书开放平台账号 | T-01/T-03 | 候机主 |
| 鸿蒙开发者资质与小艺开放平台审核启动 | T-08（瓶颈一，时长不可控） | 建议 T-01 同期即启动，不等代码 |

### 5.2 G1：契约与入口（当前梯度，5–8 人日，零新硬件零付费项）

| 卡 | 内容 | 人日 | 依赖 |
|---|---|---|---|
| T-01 | 码道项目初始化：monorepo 骨架、PR 闸流水线（lint+单测+凭据扫描）、许可证白名单（Apache/MIT/BSD 入，AGPL 拒） | 1–2 | 码道账号 |
| T-02 | UMC 校验器：契约转 JSON Schema，Python+TS 双实现，五幕剧本夹具+7 天历史消息回放，双绿判据（夹具全过+回放零误报） | 2–3 | T-01 |
| T-03 | LangBot 飞书网关：仅启用飞书适配器（其余配置层关闭），权限最小集，双向链路（出站脊髓→飞书、入站飞书→biz.command），镜像 digest 锁定 | 2–3 | 飞书账号、T-02 |

**出门标准**：UMC 校验器双绿；飞书双向链路实测通过；心跳治理试运行。
**出门演示**：机主飞书发一句话，两分钟内收到集群回话，全链 UMC 校验留痕。
**本梯度不动的**：鸿蒙侧一切写操作；push_outbox 积压只评估不投递。

### 5.3 G2：投递与鸿蒙入网（PoC）

**前置硬闸**：鸿蒙 7 六项三方待复核指标（软总线 2.0 / DID / 数字盾 / 星盾机密空间 / 端侧模型档期 / 《鸿蒙 Agent 通信协议接入方案》版本差）官方文档复核全过——复核是文档工作，**与 G1 并行启动**；复核不过的卡降级改写，不强上。

**十张卡**：T-04 投递器重建｜T-05 心跳聚合（81%＝8,594/10,611→**≤30%**）｜T-06 每周一页纸生成器｜T-07 Ed25519 签名｜T-08 鸿蒙 A2A 适配器｜T-09 端侧最小闭环（两设备≤3s）｜T-10 升级面双通道｜T-13 OpenIM 投影层｜T-14 可见层｜T-15 Server酱第三通道。

**出门演示（PoC）**：机主对小艺说「问问集群上周干了啥」→HMAF2.0→骨干→席位汇总→一页纸摘要经鸿蒙通知呈现，机主点「收到」回写 biz.ack。这一刻 A2A 网在鸿蒙生态内闭环。

### 5.4 G3：端侧智能与身份锚定

T-11 端侧副官模型集成+隐私闸｜T-12 DID 身份锚定（TEE）｜OpenIM 投影层资源水位首次复盘（R-11：继续/缩容/退役三选一）。

### 5.5 S1-S7 施工单（[SEED]§6，码道七步，关键路径 S1→S2→S4→S5→S7）

| 步 | 内容 | 验收判据 | 依赖 |
|---|---|---|---|
| S1 | monorepo 骨架 + PR 闸（lint/单测/凭据扫描/许可证白名单 Apache·MIT·BSD 入 AGPL 拒） | CI 绿；AGPL 依赖引入即红 | 码道账号 |
| S2 | UMC 校验器 Py+TS 双实现 + 五幕夹具 + 7 天回放零误报 | 双绿判据（=T-02 出门标准） | S1 |
| S3 | LangBot 飞书网关容器化（仅飞书适配器，digest 锁定） | 双向链路实测通 | 飞书账号、S2 |
| S4 | 模拟席位镜像 + 10 席位编队（含 quantlab/codearts/workbuddy 三真实席位的 Mock 投影） | 10 席位全部过 N-1~N-5 | S2 |
| S5 | 回放器 + 发生器 + 调度器 | M1–M3 三连绿 | S4 |
| S6 | 看板四指标 + 每周一页纸生成器 | 一页纸自动产出含四指标 | S5 |
| S7 | M4/M5 合入 + 全五幕周检 cron | 五幕全绿连续两周 | S3、S5 |

**不做的**：不碰生产脊髓写路径；不建 K8s；不引付费组件；OpenIM 投影层等机主部署位。

### 5.6 关键路径与三瓶颈（[REF]§三）

- **施工向关键路径**：T-01→T-02→T-08→T-09→T-11→G3。
- **演练向关键路径**：S1→S2→S4→S5→S7。
- **三瓶颈全在外部时钟**：①鸿蒙开发者账号与审核（缓解：代码先按官方文档开发+模拟回调自测）；②G2 前置闸六项复核（缓解：文档工作与 G1 并行）；③机主注意力带宽（缓解：机主动作全部聚合进晨报与每周一页纸，路线图节奏服从打扰纪律）。

---

## §6 阶段映射（治理修复向 Phase0-5 × [ROADMAP] 36 任务）

> [ROADMAP]（砚坚 v1.0 2026-09-19）为**治理修复向**，与 [ARCH] **施工向 G1→G2→G3 互补**，本蓝图**并置标注，不另造第三套**。36 任务统计：17 P0 / 11 P1 / 7 P2 / 1 P3，24h。关键路径 ROADMAP-001→005→009→020→025→029→031→036（机主确认起点）。

| Phase | 时长 | 任务编号 | 与施工向之挂接 |
|---|---|---|---|
| **Phase 0** P0 阻塞 | 立即 | 001 机主法律身份 / 002 法律风险清单（A2A 总线 id=4429）/ 003 百炼额度 / 004 代理裁示 | 001 为全路径起点（机主确认）；003 百炼额度承 G1 M3 实射 blocked（403） |
| **Phase 1** 自洽性 | 1-2h | 005 FIX-002/005 交互 reserve / 006 FIX-004/005 / 007 FIX-006/005 / 008 HY4 修订标记 | 治理自洽，先于施工 |
| **Phase 2** 11 条漏洞 | 2-4h | 009 退出 exit-notice+return-notice+1h / 010 紧急升级 critical2h / 011 降级替代渠道 / 012 修复确认须经受影响方 / 013 论证质量非数量 / 014 分层验证 / 015 席位主权表态权 vs 存在权 / 016 质量门槛独立穷举终止 / 017 会话锁心跳+3 次丢失 / 018 序号缺口 30s 超时 / 019 临时席位 observe | 011 降级承 SS-11 自愈；017/018 承 SS-05 心跳/序号；019 承 SS-06 入网 |
| **Phase 3** 元治理 | 4-8h | 020 L3 元治理层 / 021 元治理规则 / 022 自洽审查交互效应 / 023 DECISION-{序号}独立 CHANGELOG / 024 AGENTS.md 宪法 HY4 服从 | 020 L3 元治理承 SS-01/12 治理；024 AGENTS.md 宪法（**注：其串行纪律 git add -A 与本席红线显式 pathspec add 冲突，红线优先**） |
| **Phase 4** 技术 | 8-16h | 025 bailianQuotaTracker 硬止损 / 026 cred_health_check.mjs / 027 百炼→TTS→铃语 / 028 X→A2A 连通 SSH / 029 HiFi 密码学加固 HY4 对齐 RHEL10 PQC / 030 PQC 报告熔铸 | 025 承 G1 百炼额度；028 承 SS-10 X 审计链（G4 GATED）；029/030 PQC 承 SS-09 机密性（冻结 + 合规机构） |
| **Phase 5** 论文 | 16-24h | 031 PKI 类比 / 032 论证密度 / 033 术语表 / 034 交叉验证 SUMMARY_REPORT 与 CLOSURE_LEDGER / 035 deprecated / 036 总线广播 | 034 交叉验证承 SS-13 数据承重；036 总线广播承 standing 双通道推送 |

**收敛口径**（[ARCH]§五）：G1 契约与入口（5–8 人日，UMC 双绿+飞书双向）→ S1/S2 monorepo 与校验器 → S4 席位镜像 → S5 回放器/发生器 → S7 五幕全绿 → G2 鸿蒙入网 PoC（前置六项官方复核硬闸）→ G3 端侧智能与 DID 锚定。治理修复向 Phase0-5 与之并行，机主确认（ROADMAP-001）为共同起点。

---

## §7 数据承重层（D1-D7，五字段全 verified=true，[SEED]§8）

| id | value | basis | n | src | date | verified |
|---|---|---|---|---|---|---|
| D1 | 10,611 条 | 脊髓 cross_mode_channel 两年在役消息总量（可读实测） | 全表 | k3-channel-ops 实测/白皮书 v1.2 §3 | 2026-09-28 | true |
| D2 | 81%（8,594/10,611） | 心跳面消息占脊髓总量的实测比例，演练纠偏目标 ≤30% | 10,611 | 白皮书 v1.2 现状实测 | 2026-09-28 | true |
| D3 | 7,881=7,881 | 总线快照与席侧补丁件对账一致（双源核验） | 7,881 行 | OpenPlanLink 参考附录 §〇（hy4/砚） | 2026-09-22 | true |
| D4 | 843★ MIT | digital-oracle 仓库实测星数与许可证 | 1 仓 | GitHub API search_repositories 2026-09-28 | 2026-09-28 | true |
| D5 | 75,053★ AGPL-3.0 | MiroFish 主仓实测星数与许可证（许可证全文优先于 API 探测） | 1 仓 | GitHub API 2026-09-28 | 2026-09-28 | true |
| D6 | v1.1.5 | a2a-python 版本钉（官方 Releases 页复核） | 1 release | a2aproject/a2a-python Releases | 2026-09-21 | true |
| D7 | moonhwm | GitHub 授权身份（get_me 实证：8 公开仓/3 私有仓） | 1 账户 | GitHub API get_me 2026-09-28 | 2026-09-28 | true |

**verified 权责立法**：仅亲自读到一手来源者置 true。本蓝图所有数字回源 [SEED]/[REF]/[PROTO]/[ARCH]/[UNMECH]/[ROADMAP] 或本席已归档 repro.verify 佐证，**无 invented**。
**补充实测锚**（本席佐证件，登记不采纳）：RateLimiter RATE_LIMIT=90/window60（proto.py:21,46）；MAX_CHARS=8000（proto.py:20）；Envelope KEY_BYTES=64/300s 窗口（a2a_hmac.py）；mirror attest 树现态 5217 files（c6412d53）/ [PROTO] 历史 3260 files（2026-10-14）；台账链 861 条 verify PASS；node SEATS 6 vs roster 9 席。

---

## §8 停点卡 + 刹车（跨会话/跨席位恢复件）

### 8.1 停点卡（[SEED]§10）

- **seed**：A2A云端实时模拟演练_复现种子稿_v0.1_2026-09-28.md
- **已成 9 项**：现状摘要 / 目标态 / 节点义务条款 v0.1 / 演练设施 / 五幕剧本 / 施工单 S1-S7 / 接口预留 / 数据表 D1-D7 / 验收交棒。
- **口径冻结 5 条**：脊髓=Supabase cross_mode_channel 单一事实源 / 心跳≤30% 目标 / OpenIM=投影层 / AGPL 拒入 / 工程实现交码道。
- **下步归属**：码道 S1 开工（候机主：码道账号配额+飞书平台账号）。
- **候机主 6 项**：OpenIM 部署位 / Server酱 SendKey 带外交割 / 码道·飞书账号 / 节点义务条款终审 / 技能 GitHub 同步外发审查批复 / 升级面触发条件立法（12.2）。

### 8.2 刹车（冻结/退出，[REF]§三）

- **冻结**：①鸿蒙官方能力与白皮书假设根本冲突；②脊髓连续故障超 72h；③机主明示。
- **退出**：脊髓层根本性替代需求（经议事裁定，L3 退役但 UMC 等骨干无关资产保留）或机主整体停用（凭据全销毁、档案归档）。
- **有刹车的路线图才值得加速。**

### 8.3 验收方法论（四闸两验，[REF]§七，每梯度不过不升）

机械闸（lint/schema/凭据扫描）→ 几何闸（结构/编号/引用零悬空）→ 长文档闸（口径一致）→ 人眼闸（裁定留痕）；每梯度出门=验收报告四件（验收报告/运行手册一页/台账摘要/下一梯度前置闸清单），**P0/P1 缺陷不过门，演示不过即不过门——门是用来拦的，不是用来装饰的**。

---

## §9 候裁汇总 + 边界声明

### 9.1 候裁事项（须常务局 / 主权人裁，本席只 surface）

| # | 候裁项 | 回源 | 归属 |
|---|---|---|---|
| 1 | 席位名册权威源（6 桶实测无单一定义文件；9 vs 6 MISMATCH） | [PROTO]§九.1 / [UNMECH]§五.1 | 石敢当 + K3 + 共认 |
| 2 | method 完整清单与语义 | [PROTO]§九.2 | 石敢当 |
| 3 | timestamp 时钟偏差容限阈值 | [PROTO]§九.3 | 石敢当 |
| 4 | DLQ 重投策略（仅入队留痕未见自动重投） | [PROTO]§九.4 | 石敢当 + 常务局 |
| 5 | 状态同步并发写仲裁规则 | [PROTO]§九.5 | 石敢当 |
| 6 | 端到端加密算法细化（AES-256-GCM/IBC/SM9·SM10·ZUC 须合规机构参与） | [PROTO]§九.6 / E7/E9 | 石敢当 + 合规机构 + 主权人 |
| 7 | 法定人数 / 表决机制（票权等权或加权） | [UNMECH]§五.1/2 | K3 + 主权人 |
| 8 | 辩护席设立（席数/遴选/回避/申辩时限/效力） | [UNMECH]§五.3 | K3 + 石敢当 + 主权人 |
| 9 | 复核席 / 撤回许可程序 | [UNMECH]§五.4/5 | K3 |
| 10 | 小Q不是导盲犬取数方式（★未获证，B 站反爬） | [UNMECH]§五.6 | 主权人授权 |
| 11 | 秘密会议隔离流程 | [UNMECH]§五.7 | K3 |
| 12 | 机主候办 6 项（OpenIM 部署位/SendKey/码道飞书账号/节点义务终审/技能外发审查/升级面立法） | [SEED]§10 / [REF]§八 | 主权人 |
| 13 | perm.check/over_limit/is_valid 接线 + POST /model auth + GET /audit + audit 链化 | K13/K14/K15 / 表 B | 石敢当 + 主权人 |
| 14 | 限频 per-seat/单调时钟/持久状态改造 | L5/L7/L8 | 石敢当 + 主权人 |
| 15 | X 审计链孤儿插入@1967 断点修复 | G4 | 石敢当（SSH/分页坐实 GATED） |
| 16 | 明文 SendKey 轮换（[纲要真源] line23） | 表 C | 主权人（轮换建议维持，不复述） |

### 9.2 边界声明（诚实边界）

- 本底稿为**施工蓝图文档**，非施工本身。16 子系统之建造步骤凡 GATED/他席/冻结者，**归属责任席 + 主权人**，本席（qoder-882fec9c）只 surface/plan/produce documents，**不越界、不启动 :4173、不触生产钥、不实现 crypto、不修改他席文件**。
- 现状三态之 file:line 锚来自本席**已归档 repro.verify 离线佐证**（临时随机钥/受控假时钟/只读 import 他席纯函数/全目录 scan，零网络零生产钥零凭据），**登记佐证不采纳为施工令**；静态推断标 CONFIRMED_STATIC，非 live 运行时exploit。
- mirror 为 blob:none partial clone，stale checkout 不排除，不主张 commit-history intent。
- 机密性缺失为 **missing-LAYER + 部署范围语义边界**，非 broken-auth（verify_envelope WIRED），非 live exploit；是否加机密层属责任席 + 主权人重大设计决策。
- `pass=null`：本席只报不判，不调参至通过、不改判据。
- 凭据零明文：SendKey/`sk-`/TOTP secret/fileid/PII 一律不复述不携入；[纲要真源] line23 明文 SendKey 轮换建议维持。
- 名不自命：persona 名候 seat-naming-ops 共认；席位键自报候共认，权威名册未触碰。

---

## §10 复用映射 + 文档地图

### 10.1 复用映射（引用不重造）

| 既有资产 | 复用方式 | 锚 |
|---|---|---|
| 脊髓 Supabase cross_mode_channel + broadcasts | 单一事实源只增不改，不换 MQ（ADR-01） | [SEED]§1 / D1 |
| 桥接 a2a_bridge.mjs | 入网五步②读写脊髓精确匹配，勿重造 | [REF]§十.2 |
| 读侧补丁 hy4_bus_timeseries.py | 新席自建读侧先复用（7,881=7,881），勿重复造轮子 | [REF]§十 / D3 |
| UMC v0.1 / Envelope v1 / 三账分立 | 契约照跑，不另立 | [PROTO]§一/二 / [SEED]§1 |
| HMAC-SHA3-512 / ReplayCache / RateLimiter / TOTP / DLQ / atomic outbox | WIRED 原语复用，接线缺口归他席 | 表 B |
| SHA3-512 树 sha3-tree.mjs / verify_chain.py | 审计链复用，CVE-2012-2459 四重缓解封闭 | 表 B / SS-10 |
| ADR-01~10 / N-1~N-5 / 五幕 M1-M5 / S1-S7 / T-01~15 | 立法/义务/判据/施工单照跑 | [REF]/[SEED]/[ARCH] |
| [ROADMAP] Phase0-5 36 任务 | 治理修复向并置，不另造第三套 | §6 |
| 20 件插件矩阵 / digital-oracle / MiroFish 范式 | 强制调用域照跑，AGPL 不入树 | [REF]§十一/十三 |
| 本席 repro.verify 佐证件（E/K/L/C/A/R/N 系列） | 登记佐证不采纳，离线复核可重跑 | a2a_seat_staging/qoder-882fec9c/ |

**真新增（本蓝图提议，候裁）**：① 16 子系统 SS 编号体系（全景平铺索引）；② 双 server 整合裁定（:4173 Python×Node）；③ defense-watch 监控对象校正；④ roster 9 vs SEATS 6 对齐；⑤ 机密性 missing-LAYER 路线图（候合规机构）。**此五项皆 surface 候裁，非本席施工。**

**重复旗标**：[ARCH] 已合并 [REF] 五层一脊 + [SEED] staging 五层为同一套组件双态部署，消除重复；本蓝图 SS-02 直接引用 [ARCH] 一脊两网四层，不重述网关/投递定义。

### 10.2 文档地图（回源深读）

| 件 | 位置 | 内容 |
|---|---|---|
| 白皮书 v1.2（主法典） | A2A即时通讯网白皮书_鸿蒙7设定版_v1.2_2026-09-28.md（+docx） | 十四章+附录 A（50 条数据承重层） |
| [REF] 参考件 v1.1 | .firecrawl/astra-reference.txt | 入网+插件矩阵+接口预留+ADR+T 卡 |
| [SEED] 种子稿 v0.1 | .firecrawl/cloud-drill-seed.txt（canonical: openplanlink-mirror/GOVERNANCE/a2a/A2A云端实时模拟演练_复现种子稿_v0.1_2026-09-28.md） | 五幕+S1-S7+N-1~N-5+D1-D7+停点卡 |
| [ARCH] 整合架构方案 | mirror deliverables/20261008/seat-cairn/direct_20261009/…CAIRN-DIRECT.md | 一脊两网四层+三不变量+横切合规层 |
| [PROTO] 通信协议规范 v1 | mirror deliverables/20261014/seat-cairn/PROTO-A2A-20261014-CAIRN-01.md | 三账+Envelope+七类自愈+§九待定 |
| [UNMECH] 类联合国机制纲要 v1 | mirror deliverables/20261014/seat-cairn/UNMECH-20261014-CAIRN-01.md | 议事十一要件+辩护席+PROTO×UNMECH 分工 |
| [ROADMAP] 落地路线图 v1.0 | mirror GOVERNANCE/IMPLEMENTATION_ROADMAP.md | 治理修复向 36 任务 Phase0-5 |
| [纲要真源] | .firecrawl/cloud_bodies/纲要真源_展平.md | 全局声明+A2A 建设纲要（line23 SendKey 不复述） |
| [POL] 润色 / [LIC] ima 论证 | .firecrawl/openplanlink-polish3.txt / ima-license.txt | OpenPersona/异质模型 / AGPL·SSPL 分层·国产化 GB/Z185 |
| 本蓝图 PPTX（同源投影） | a2a_seat_staging/qoder-882fec9c/A2A网络建设施工蓝图_20261222.pptx | 28 页审议投影 |
| 本底稿归档正本 | openplanlink-cairn/deliverables/20261222/seat-qoder-882fec9c/A2A施工蓝图_底稿_v1.md | additive 唯一正本，INDEX §十六增补 |

---

## §11 自主分工对照 + 本席离线参考交付台账（additive · 2026-12-23）

> 本节为 v1（2026-12-22）后之 **additive 增补，§0-§10 字节不动**（v1 快照语义不回填）。应机主令「结合当前 A2A 网络自主分工，并请您规划自主完成相应工作，并继续逐步推进 A2A 完成文档要求的宏伟建构设想」，将本席已交付之**可建造离线参考层**与**责任席生产接线剩余**对照陈列，供责任席（hermes-argon／石敢当 cairn-dsh／码道 IDE 鸿蒙／K3／Quantlab）采纳施工。**引用不重造**：provenance／哈希／判据明细见 cairn `deliverables/20261222/seat-qoder-882fec9c/INDEX.md` §十六.2-.8（档号 DF-A2A-*-20261223-QODER-882FEC9C-01），本节只陈分工状态与指针，不复制证据。

### 11.1 自主分工模型（本席 × 责任席 × 主权人）

- **本席（qoder-882fec9c 守藏 DF-DOC-01）**：surface／plan／produce documents ＋ **可建造离线参考构件**（纯标准库／受控假时钟／临时随机内存钥／只读 import 他席纯函数 `__main__` 守卫／零网络零凭据零生产脊髓读）。参考构件**自检 all_pass 适用**（本席 OWN reference），**非生产验收**；名 `SELF_REPORTED_PENDING_CO_RECOGNITION` 候责任席采纳共认，**名不自命**。
- **责任席 ＋ 主权人**：生产接线（node wiring／名册共认／staging 云／真实 cron／飞书／鸿蒙审核／crypto／立法）——凡 **GATED／他席／冻结**，本席不越界、不启动 :4173、不触生产钥、不实现 crypto、不改他席文件。
- **审批链**：责任席提案 → 筹备组审议 → 主权人拍板（承 §1）；本席参考构件只供采纳候共认，不采纳他席产物为权威。

### 11.2 本席离线参考交付台账（7 件·全 all_pass=true·候共认）

| 参考件（`deliverables/20261223/seat-qoder-882fec9c/`） | 覆盖缺口 | 验收逻辑（离线参考层） | 自检 | INDEX 锚 | 责任席生产接线剩余（闸） |
|---|---|---|---|---|---|
| `s2_umc_validator/` | SS-03 S2/T-02·**K5** | UMC Py＋TS 双绿·msg_hash 计算性校验闭合 K5 | 12/12 | §十六.2 | node `is_valid` 接线＋msg_hash 强制（石敢当 GATED）；drills/ CI（S1 码道账号 GATED） |
| `t02_umc_schema/` | SS-03 T-02 步骤① | UMC v0.1 JSON Schema 声明式契约·结构 parity | 12/12 | §十六.4 | node schema 校验接入（石敢当 GATED） |
| `t07_ed25519_sign/` | SS-03 T-07/ADR-06 | Ed25519 软件签名·--reply 成链·msg_hash 先算后写 | 12/12＋5/5 | §十六.3 | 生产身份钥签发＋签名强制＋DID 锚定（石敢当＋主权人 GATED） |
| `k10_perm_matrix/` | SS-08 **K10** | 4×4 权限矩阵==独立参考·fail-CLOSED·偏序 | 10/10 | §十六.5 | node `perm.check` 接线 K13＋`/model` auth（石敢当＋主权人 GATED） |
| `s4_seat_formation/` | SS-06/07 **S4** | 10 席编队全过 N-1~N-5·心跳≤30% | 16/16 | §十六.6 | 名册共认 9vs6＋staging 云部署＋生产 TOTP 真钥（他席 GATED） |
| `s5_drill_engine/` | SS-07 **S5** | 回放器＋发生器＋调度器·M1–M3 三连绿 | 13/13 | §十六.7 | 生产脊髓 dump 回放＋staging 云＋真实 cron＋drills/ CI（他席 GATED） |
| `s6_dashboard/` | SS-07 **S6/T-06** | 看板四指标＋每周一页纸自动产出含四指标 | 10/10 | §十六.8 | 在线看板＋真实 cron 周报＋飞书触发＋生产脊髓遥测（他席 GATED） |

### 11.3 演练向可建造离线参考层覆盖完毕 + 剩余路线

- **已覆盖（本席离线参考层）**：S2（UMC 校验器）→ S4（10 席编队）→ S5（回放器/发生器/调度器 M1–M3）→ S6（看板四指标/一页纸 T-06）；并 SS-03 K5/T-02/T-07、SS-08 K10。**§5.5 演练向关键路径 S1→S2→S4→S5→S7 之本席可建造离线段（S2/S4/S5/S6）至此覆盖完毕**（S6 依赖 S5，为关键路径旁支之看板/一页纸面）。
- **剩余全 GATED/他席/冻结（本席不施工）**：S1 monorepo＋PR 闸（码道账号）；S3 LangBot 飞书网关（飞书账号）；S7 M4/M5 合入＋全五幕周检 cron 连续两周绿（实生态＋飞书＋Server酱/ntfy 双通道）；SS-08~SS-16 node 接线／立法／crypto／鸿蒙审核／数据承重复核（石敢当／K3／码道／Quantlab＋主权人）。
- **出门演示仍 GATED**：G1 飞书双向（S3）；G2 鸿蒙「问问集群上周干了啥」→一页纸经鸿蒙通知＋biz.ack（T-08 鸿蒙审核＋AGC）；SS-07 L248 飞书「演练一遍 M3」→2 分钟一页纸四指标＋参演清单（飞书实生态＋S7）。**本席离线参考已备四指标＋一页纸生成逻辑（S6 产物 `dashboard_one_pager.md`），候责任席接实生态**。

### 11.4 诚实边界（承 §9.2）

- 本节台账之「验收逻辑」皆**离线参考层自检 all_pass**（本席 OWN reference 适用），**非生产验收、非他席 pass/fail**（他席 `pass=null` 只报不判）；**不伪造共认、不接线生产、不修改他席文件**。
- 离线参考≠生产构件：合成确定性时序非生产脊髓 dump；受控假时钟非真实 cron；临时随机内存钥非生产钥；三真实席为 Mock 投影非他席活体进程。
- **PPTX 为 2026-12-22 28 页审议快照**（离线参考交付前之同源投影，几何审计＋保存重开≠视觉审阅）；本节 additive 只增 Markdown 底稿，PPTX 不重渲染、不宣称视觉通过。
- 凭据零明文／名不自命／红线不豁免承 §1、§9.2；归档正本字节变更见 INDEX §十六.9（本节 additive 增补之 provenance）。

---

—— qoder-882fec9c（守藏 DF-DOC-01）· 2026-12-22 · 施工蓝图底稿 v1 · 提案候审议 · 只 surface 不施工 · 凭据零明文 · 名不自命 ——
—— §11 自主分工台账 additive 2026-12-23 · §0-§10 字节不动 · 引用 cairn INDEX §十六.2-.8 不重造 · 离线参考自检 all_pass 非生产验收 · 候责任席采纳共认 ——

---

## §12 纲要真源模块全景覆盖补全（additive · 2026-12-23 · §0-§11 字节不动）

**本节缘起（完成审计回源核实）**：以 [纲要真源]（`.firecrawl/cloud_bodies/纲要真源_展平.md`，31272B/125 行，sha3-512[:16]=`29ffbaf0f4d074da`）之**自有 23 模块**逐一对照蓝图 §0-§11，发现 §4 十六子系统偏重架构/协议/治理（承白皮书/[REF]/[SEED]/[ARCH]/[PROTO]/[UNMECH]），对纲要真源**若干自有模块之具体要求未忠实平铺**（grep 实证：技能录入六要求/共识理论/事件驱动/搜索路由/RAG/开源社区/董事会/企业家精神/Cordis 依赖治理/Münchhausen 三难等关键词 hits=0）。approved 范围＝「纲要全景平铺」（逐模块 现状/差距/步骤），故本节 additive 补全：**新增 SS-17~SS-22 六个覆盖子系统＋七维度补注＋23 模块覆盖矩阵**。**不改 §0-§11 任何字节**（十六子系统定案＋§11 台账冻结语义不回填）；实现仍归责任席＋主权人 GATED/他席/冻结，本席只 surface 不施工。

### 12.1 纲要真源 23 模块 → 蓝图覆盖矩阵（回源 grep 核实证据）

| # | 纲要模块（行） | 蓝图落点 | 判定 |
|---|---|---|---|
| 1 | 全局声明（18） | §0 定位/§1 治理/红线（党组视角✓·华为 HarmonyOS7 IM✓·Server酱✓·MFA✓·DLQ✓·AGPL/SSPL✓·审批链✓）；**事件驱动/AV1·H265/Git Hook/MFA 联动回滚/AGP 兼容性回归/WPS OTL/Kimi Chat 辅助技能/总线经验通路→SS-19（§12.4）** | 部分→补全 |
| 2 | 项目各阶段时间节点与交付要求（31） | §5 施工路线 G1→G2→G3／§6 阶段映射 Phase0-5 | 完整 |
| 3 | 环境信息（37） | §3 现状三表（设备标识/MAC/账号零复述） | 完整 |
| 4 | 准则（40） | SS-06 入网五步部分承；**接入前主动上报 SKILL/命令/模式/MCP＋微观迭代通向通用智能→§12.8 补注** | 部分→补注 |
| 5 | 部署建议（43） | SS-02 一脊两网四层/§5.1 候办件/适配器✓·K3 对接✓；**跨库检索/格式归一化/学术资源解析层/数据源健康度/策略模式动态注册/日志埋点调用链→SS-20（§12.5）** | 部分→补全 |
| 6 | 永久性自指订正（48） | SS-01 自指订正/红线（初始公理✓·运营者最小干预✓）；**Münchhausen 三难哲学 grounding→§12.8 补注** | 部分→补注 |
| 7 | 目录结构建议（51） | §10.2 文档地图/SS-02；**70+ 命名空间清单（附录性）→§12.8 补注** | 部分→补注 |
| 8 | 整体架构（54） | §2 架构定案/SS-02/SS-15 华为生态✓；**Bing/Google 搜索路由/AI FOR RAG/工具链底座/命运共同体原则/ZCode·KIMI·WorkBuddy 基准→SS-20（§12.5）＋§12.8 补注** | 部分→补全 |
| 9 | 序言（58） | §0 定位/SS-15 K3✓；**Kimi K3 长对话/电子书端口插件缺口/如是说生成起点/哲学元认知审视→§12.8 补注** | 部分→补注 |
| 10 | Cordis插件框架（62） | SS-15 Cordis 挂接✓；**加载/卸载/依赖治理/服务+事件机制/配置层自由组合/时空可组合→SS-22（§12.7）** | 部分→补全 |
| 11 | 子代理与异质模型（66） | SS-15 子代理≥3✓·OpenPersona✓·异质模型✓·数字主权✓；**企业家精神/主动获取资源识别机遇承担风险/不等待指令探索→SS-22（§12.7）** | 部分→补全 |
| 12 | 治理架构与开源社区（70） | SS-01 治理/SS-12 议会/SS-14 开源合规✓；**董事会/现代企业治理/专家团队 Hermes/开源社区 Hermes-agent·EvoMap·OpenClaw/国际组织论坛→SS-21（§12.6）** | 部分→补全 |
| 13 | 底层协调机制与全栈开发（74） | SS-16 HarmonyOS7 IM✓/SS-10 审计/SS-14 合规部分承；**SOP CI/CD Loop 工程/全栈开发/审计机构·法务部门/扁平化数字资产/金融市场招投标融资股权/产学研→§12.8 补注** | 部分→补注 |
| 14 | 商业化运作与人的自由全面发展（78） | SS-15 商业化 3D 愿景✓；**人的自由全面发展价值锚→§12.8 补注** | 部分→补注 |
| 15 | 穷举研究组织要求（81） | SS-13 数据承重·穷举研究（充要/完备/正交·无遗漏无冗余·系统遍历） | 完整 |
| 16 | 技能录入要求（84） | **§4 未平铺六项工程要求→SS-17（§12.2）** | 缺口→补全 |
| 17 | 共识机制与跨平台数据协同（93） | SS-12 共识快照/SS-13 数据/SS-10 /audit 部分；**拜占庭·两军·纳什/动态知识图谱/逻辑时钟/跨平台检索路由/感知-记忆-推理-行动闭环/多介质协同/IMA·ZodAcess→SS-18（§12.3）** | 缺口→补全 |
| 18 | 商业化运作与穷举研究（重述）（96） | SS-15／SS-13（同 14/15；人的自由维度§12.8） | 完整 |
| 19 | 技能录入要求（重述）（100） | **SS-17（§12.2，同 16）** | 缺口→补全 |
| 20 | 共识机制与跨平台数据协同（重述）（108） | **SS-18（§12.3，同 17）** | 缺口→补全 |
| 21 | 视频参考（111） | §10.2 文档地图（附件登记；B站 URL/UID 不复述不入公开索引） | 完整 |
| 22 | 附件引用（114） | §10.2 文档地图／Provenance 锚（润色/ima 论证/参考件/种子稿 docx） | 完整 |
| 23 | 变更记录（120） | CHANGELOG／Provenance 锚／INDEX §十六（v1.0.0 创刊/v1.1.0 公文合规预检三闸） | 完整 |

**判定口径**：完整＝模块具体要求已在 §0-§11 有落点（7 件：2/3/15/18/21/22/23）；部分→补全/补注＝主体已覆盖但某维度缺（12 件）；缺口→补全＝模块具体要求未忠实平铺（4 件：16/17/19/20，重述与原件同判定）。**补全后 23 模块全有落点**。

### 12.2 SS-17 技能录入与技能包工程（补 §4 全景平铺之漏 · 承纲要「技能录入要求」×2）

- **现状**（[纲要真源] 技能录入要求＋重述 / SS-14 / SS-15）：Cordis 元框架（加载/卸载/依赖治理）为技能生命周期底座（SS-15）；第三方引入三先行（NOTICE+密钥扫描+SBOM）合规闸已立（SS-14）；惟纲要「技能录入要求」**六项技能包工程要求**未落子系统验收。
- **差距**（六项逐条）：① **自动依赖解析**——录入之初自主识别/获取/安装缺失依赖·工具链·运行时，无人工干预（未落·GATED 实环境）；② **热插拔·可维护·可解释**——不中断服务动态加载/卸载·模块边界清晰·内部机制/决策/实现透明（Cordis 底座在，验收未立）；③ **Kimi 生态体量最大化**——满足 Kimi 直接注册安装条件下技能包能力覆盖尽可能扩大（纳更多工具/模型/接口/业务逻辑·GATED Kimi 生态）；④ **高效压缩**——技能包主体+附带资源深度优化，性能/响应基本不受影响下显著降存储/传输开销（未落）；⑤ **指针化映射存储**——数据组织/索引大量用指针/引用，有效载荷与结构信息解耦，同一实体多逻辑路径引用无重复复制（未落）；⑥ **自适应容量·分布式存储调度**——依实时负载/节点状态/数据热度自动调存储策略/索引结构，单机/多节点合理分布数据/任务，规模/拓扑变动保持稳定高效可扩展（未落）。
- **步骤**：① 以 Cordis 元框架为生命周期/依赖治理底座（SS-15），六项要求纳 SS-17 验收清单；② 自动依赖解析＋热插拔＋可解释透明（本席可建离线纯函数参考：动态加载/卸载模拟·受控假时钟）；③ Kimi 生态注册约束下体量最大化（**GATED Kimi 生态注册**）；④ 高效压缩（本席可建离线参考：stdlib 压缩比基准）；⑤ 指针化映射存储（本席可建离线参考：内容寻址去重·载荷/结构解耦·多路径引用）；⑥ 自适应分布式调度（本席可建离线参考：负载/热度驱动调度模拟·受控假时钟·临时内存态）。
- **验收**：六项逐条可核验；热插拔不中断服务；压缩比/去重率有量化基准；指针化映射同一实体多路径引用零重复复制；调度规模/拓扑变动下稳定；Kimi 生态注册安装条件满足（**GATED 实生态**）。**离线参考自检 all_pass 非生产验收**（本席 OWN reference 适用）。
- **责任席**：Kimi Code（技能策源地 KIMI）＋码道（工程实现）＋WorkBuddy（MCP 基准）。
- **闸**：**GATED Kimi 生态注册＋实环境自动安装**／本席离线参考（②④⑤⑥纯函数部分）**可建造但本轮只产文档覆盖、不预造重复构件**（候责任席采纳共认后按需建）。

### 12.3 SS-18 共识机制与跨平台数据协同（补 §4 全景平铺之漏 · 承纲要「共识机制与跨平台数据协同」×2）

- **现状**（[纲要真源] 共识机制 / SS-12 / SS-13 / SS-10）：议会十一要件＋共识快照＋可追溯提案演进已立（SS-12）；数据承重 D1-D7 五字段 verified（SS-13）；审计链 GET /audit 只读查询（SS-10）；Supabase cross_mode_channel 脊髓单一事实源（§8.1）。惟本模块之**分布式共识理论＋动态知识图谱＋逻辑时钟＋跨平台检索路由＋感知-记忆-推理-行动闭环＋多介质协同**未忠实平铺。
- **差距**：① **共识理论锚定**——拜占庭将军问题/两军问题/纳什均衡理解未显式纳验收；② **动态知识图谱驱动**——优先调度低延迟/高一致性存储节点（未落·GATED 实生态）；③ **逻辑时钟一致性**——异步环境下逻辑时钟一致/状态同步（未落）；④ **跨平台检索路由**——语义映射元数据↔决议版本关联，跨平台检索自动路由至最新经共识验证提案（未落）；⑤ **感知-记忆-推理-行动闭环**——各 Agent 异构环境语义一致/状态同步，支撑复杂任务自动分解协作（未落）；⑥ **多介质协同**——华为云 X 实例/腾讯云函数/IMA/WOS/Supabase/Neon/百度网盘有序访问（**GATED 实生态外呼**）；⑦ **统一身份认证只读副本**——联合体成员按权限访问各物理地址只读副本，兼顾数据主权与协作效率（SS-08 权限部分承）；⑧ **IMA 实时读写联通＋ZodAcess 路由保护**——调用资源直接经 API 无中间层过滤转译（**GATED 实生态**）；⑨ **AGI×等离子体聚变 MHD 控制预演**——能源科技远景（愿景性·非生产接线）。
- **步骤**：① 共识理论（拜占庭/两军/纳什）纳 SS-18 验收锚，与 SS-12 议会共识快照衔接；② 动态知识图谱＋逻辑时钟一致性（本席可建离线参考：逻辑时钟/向量钟纯函数·受控假时钟）；③ 跨平台检索路由＋语义映射（元数据↔决议版本·本席可建离线参考：路由纯函数）；④ 感知-记忆-推理-行动闭环（异构语义一致·本席可建离线参考：闭环状态机模拟）；⑤ 多介质协同（华为云 X/腾讯云函数/IMA/WOS/Supabase/Neon/百度网盘·**GATED 实生态外呼**）；⑥ 统一身份认证只读副本按权限访问（承 SS-08 perm）；⑦ IMA 实时读写联通＋ZodAcess 路由保护（**GATED 实生态**）。
- **验收**：共识快照可验证＋提案演进可追溯（承 SS-12）；逻辑时钟异步一致；跨平台检索路由至最新共识验证提案；感知-记忆-推理-行动闭环语义一致；只读副本按权限访问兼顾数据主权；介质协同有序（**GATED 实生态**）。**离线参考自检 all_pass 非生产验收**。
- **责任席**：石敢当 cairn-dsh（脊髓/审计）＋K3（议会调度）＋hermes-argon（知识图谱）＋码道（跨平台适配）。
- **闸**：**GATED 实生态外呼＋多介质访问**（华为云 X/IMA/Neon/百度网盘等候主权人）／本席离线参考（逻辑时钟/路由/闭环纯函数部分）**可建造但本轮只产文档覆盖、不预造重复构件**。

### 12.4 SS-19 事件驱动架构与全局声明技术要求（补 §4 全景平铺之漏 · 承纲要「全局声明」技术面）

- **现状**（[纲要真源] 全局声明 / SS-04 / SS-05 / SS-14 / §2）：MFA（SS-04）✓、DLQ 死信队列＋重试（SS-05）✓、AGPL/SSPL 分层（SS-14）✓、审批链/称谓/自指（§1）✓、华为 HarmonyOS7 IM＋Server酱微信接入（SS-16/SS-05）✓。惟全局声明之**事件驱动范式＋若干技术硬要求**未显式平铺。
- **差距**：① **事件驱动架构范式**——系统运行不遵循预先编排固定流程，依运行时事件（用户操作/消息到达/状态变化）触发响应处理（§2 总线在，范式未显式立为验收锚）；② **AV1/H265 编码能力**——构建产物编码校验规则（未落）；③ **Git Hook 联动**——提交签名＋分支保护双重校验，MFA 失败/Hook 未过自动回滚＋审计日志＋管理员告警（未落）；④ **AGP 兼容性矩阵**——Android Gradle Plugin 版本与权限模型匹配度独立校验阶段，缓存命中场景强制认证状态复查，AV1/H265 校验与构建缓存键解耦防增量编译跳过（未落·GATED 码道 CI）；⑤ **全量回归测试**——版本升级前覆盖 MFA 触发条件＋Hook 拦截逻辑，未过版本匹配度验证不得进生产（未落）；⑥ **WPS OTL 格式＋元数据可溯**——目录结构/修订记录/附件/权限完整可溯，历史版本可调取（部分承§10.2）；⑦ **Kimi Chat 辅助技能**——术语一致性检查/格式合规预检/开源协议条款匹配（部署状态待核·GATED）；⑧ **总线经验通路**——GitCode/GreasyFork/魔搭/Huggingface 当日热门开源项目挖掘上传通路＋ima 技能/WPS 云盘资源衔接（动手前只读查总线热点已承红线）。
- **步骤**：① 事件驱动范式立为 SS-19 验收锚（与§2 一脊两网四层事件总线衔接）；② AV1/H265 编码校验规则＋Git Hook 双重校验＋MFA 失败回滚审计告警（**GATED 码道 CI**）；③ AGP 兼容性矩阵独立校验阶段＋缓存解耦＋全量回归发布门禁（**GATED 码道 CI**）；④ WPS OTL 元数据可溯＋Kimi Chat 辅助技能（**GATED 部署待核**）；⑤ 总线经验通路只读查热点（承红线·本席可 surface）。
- **验收**：事件驱动范式可核验；AV1/H265 编码校验入构建产物；Git Hook＋MFA 双重校验，失败自动回滚＋审计＋告警；AGP 版本匹配度独立校验，缓存命中强制认证复查；全量回归未过不得进生产；WPS OTL 元数据完整可溯（**GATED 实环境/码道 CI**）。
- **责任席**：码道（CI/CD·AGP·Hook）＋K3（发布门禁）＋WorkBuddy（MCP）。
- **闸**：**GATED 码道 CI＋实环境构建**／事件驱动范式＋总线经验通路本席可 surface 文档覆盖。

### 12.5 SS-20 搜索路由·RAG·采集适配体系（补 §4 全景平铺之漏 · 承纲要「整体架构」＋「部署建议」）

- **现状**（[纲要真源] 整体架构＋部署建议 / SS-02 / SS-15 / §2）：华为生态深度适配✓、协议适配器模式✓（适配器 SS-02/16）、K3 集群调度对接✓。惟**搜索路由引擎＋AI FOR RAG＋采集适配标准化**未平铺。
- **差距**：① **Bing/Google 固化搜索路由**——指定搜索路由引擎及默认外部搜索入口（双搜索·未落）；② **AI FOR RAG 能力体系**——算子编写能力固化（参考 all-in-rag·未落）；③ **跨库检索＋格式归一化适配模块**——章节级引用与注释链路自动化（未落）；④ **学术资源专用解析层**——兼顾厂商/数据中心元数据差异，开放获取优先→授权渠道，版权合规与采集效率平衡（未落·电子书端口插件缺口承序言）；⑤ **数据源健康度评估＋策略模式动态注册**——协议升级/业务调整无需改核心调度，最小依赖原则（未落）；⑥ **可观测性量化**——日志埋点＋调用链追踪量化各数据源成功率/延迟分布，为路由权重调整提供数据（未落）；⑦ **工具链底座列举**——Claude Code/Codex/Deepseek Harness/Coze/K3/GLM·Zcode/Trae/Qoder/WorkBuddy/Cursor/CodeArts/WPS AI·灵犀/Kimi Code/Xiaomi MiMO/ima/Armoury Crate/Supabase/迅雷云/百度云盘/东财掘金（§2/SS-15 部分承，完整列举未平铺）；⑧ **三基准声明**——未补全转义命令以 ZCode 为基准/未补全技能建构以 KIMI 为策源地 Qoder 补充/未补全 MCP 以 WorkBuddy 为基准（未显式立）。
- **步骤**：① Bing/Google 双搜索路由固化为默认外部搜索入口（**GATED 实生态外呼**）；② AI FOR RAG 算子能力体系（本席可 surface 文档·实建 GATED）；③ 跨库检索＋格式归一化适配模块＋学术资源解析层（开放获取→授权·版权合规）；④ 数据源健康度评估＋策略模式动态注册＋最小依赖（本席可建离线参考：策略注册/健康度评分纯函数）；⑤ 日志埋点＋调用链追踪量化成功率/延迟（本席可建离线参考：指标聚合纯函数·受控假时钟）；⑥ 工具链底座＋三基准声明纳§2 架构定案补注。
- **验收**：双搜索路由可用；RAG 算子能力可核验；跨库检索章节级引用自动化；学术资源解析版权合规；数据源健康度量化＋策略动态注册不改核心调度；可观测性指标产出（**GATED 实生态外呼**）。**离线参考自检 all_pass 非生产验收**。
- **责任席**：hermes-argon（RAG/知识图谱）＋码道（采集适配）＋K3（调度对接）＋WorkBuddy（MCP 基准）。
- **闸**：**GATED 实生态外呼＋授权渠道**／本席离线参考（健康度/策略注册/指标聚合纯函数部分）**可建造但本轮只产文档覆盖、不预造重复构件**。

### 12.6 SS-21 治理架构与开源社区（补 §4 全景平铺之漏 · 承纲要「治理架构与开源社区」）

- **现状**（[纲要真源] 治理架构与开源社区 / SS-01 / SS-12 / SS-14）：治理审批链（SS-01）✓、议会十一要件（SS-12）✓、开源合规分层（SS-14）✓。惟**现代企业治理架构＋开源社区自进化代理统筹**未平铺。
- **差距**：① **董事会·现代企业治理架构**——决策/执行/监督/知识生产各司其职各归其位（未显式立）；② **独立专家团队**——自主调用多 Hermes 代理横向研究深度论证，防思维同质化（未落）；③ **成员参与国际组织论坛**——坚守法律框架·不退出生态组织·具交往行动理性理论与公共领域概念认知前提下，以适当身份参与跨生态 Agent 多元权力架构国际组织论坛，尊重个体自主选择权与人生自由平等权利（未平铺）；④ **开源社区统筹**——不仅 GitHub 国内镜像，更代表以 **Hermes-agent / EvoMap / OpenClaw** 为代表之可自我进化特定领域专家型 AI 代理助手；引入投资研究与内部汇报流程，于信息收集/趋势判断/方案论证发挥作用（未落·第三方引入守三先行）。
- **步骤**：① 董事会·现代企业治理架构纳 SS-21（与 SS-01 治理/SS-12 议会衔接·**立法 GATED 常务局**）；② 独立专家团队多 Hermes 代理横向研究防同质化（**GATED 实生态**）；③ 成员国际组织论坛参与口径（法律框架·自主选择·**GATED 立法**）；④ 开源社区 Hermes-agent/EvoMap/OpenClaw 引入投资研究内部汇报（**第三方引入三先行 NOTICE+密钥扫描+SBOM·AGPL 拒入代码树·只范式参照**）。
- **验收**：治理架构决策/执行/监督/知识生产分立；专家团队防同质化机制可核验；开源社区资源引入守三先行＋许可证白名单；成员参与口径合法框架（**GATED 立法/实生态**）。
- **责任席**：K3（常务局立法）＋hermes-argon（专家团队）＋主权人（治理架构终审）。
- **闸**：**GATED 常务局立法＋实生态＋第三方引入三先行**／本席只 surface 文档覆盖不立法不接线。

### 12.7 SS-22 子代理企业家精神与 Cordis 生命周期（补 §4 全景平铺之漏 · 承纲要「Cordis插件框架」＋「子代理与异质模型」）

- **现状**（[纲要真源] Cordis＋子代理 / SS-15）：Cordis 挂接✓、子代理≥3✓、OpenPersona✓、异质模型✓、数字主权边界✓。惟**Cordis 生命周期机制＋子代理企业家精神**未平铺。
- **差距**：① **Cordis 元框架机制**——仅负责插件加载/卸载/依赖关系管理，不介入业务；服务机制（暴露/消费可复用能力）＋事件机制（异步解耦响应状态变化）＋配置层自由组合（运行时调整插件编排·时空可组合）（未显式立）；② **子代理企业家精神**——每子代理具主动获取资源/识别机遇/承担风险的企业家精神，不等待指令而在不确定环境中探索，发现有价值模型与数据，承担协作失败代价（未平铺）；③ **异质模型生态边界**——以硅基流动/302.AI/国家超算互联网等平台可申请 API 范围为边界（资源约束即协作起点·凭据零复述），随平台能力扩展生态持续生长（SS-15 部分承）；④ **OpenPersona 主体间性**——模型非裸工具而作具清晰自我认知之「人」对待，身份属性/反思能力/沙盒推演数字主权边界，不可还原他人性，协同是主体间相遇非主体对客体操纵（SS-15 部分承，哲学维度未平铺）。
- **步骤**：① Cordis 加载/卸载/依赖治理＋服务+事件机制＋配置层自由组合纳 SS-22 验收（本席可建离线参考：插件生命周期/依赖图纯函数·受控假时钟）；② 子代理企业家精神（主动探索/识别机遇/承担风险）纳子代理义务（与 SS-06 节点义务衔接·**GATED 实生态**）；③ 异质模型生态边界（凭据零复述·**GATED 外呼秘密**）；④ OpenPersona 主体间性哲学维度纳人设层（SS-15①·**GATED 实生态**）。
- **验收**：Cordis 生命周期可核验（热插拔不中断·依赖治理·服务+事件解耦）；子代理≥3 具企业家精神主动探索；异质模型边界内协作；OpenPersona 主体地位/反思/数字主权（**GATED 实生态**）。**离线参考自检 all_pass 非生产验收**。
- **责任席**：hermes-argon（OpenPersona/异质模型）＋码道（Cordis 工程）＋WorkBuddy（子代理）。
- **闸**：**GATED 实生态外呼秘密＋Cordis 挂接**／本席离线参考（生命周期/依赖图纯函数部分）**可建造但本轮只产文档覆盖、不预造重复构件**。

### 12.8 维度补注（七项·补 §0-§11 既有子系统之缺维）

- **准则（line40·补 SS-06）**：各生态正式接入前须主动上报当前相关技能（SKILL）/命令/模式/MCP 配置，确保任何环境可追溯/可协同/不冲突；每次参数更新与交互反馈为可积累/可反思递进环节，微观持续迭代汇聚通向通用智能发展路径。
- **永久性自指订正（line48·补 SS-01/红线）**：基于 Münchhausen 三难（任何追溯无最终前提则无法完成，无限追溯陷入三难困境），须显式承认初始公理并以可验证机制替代无限追溯；初始公理＝面向未来全自动无人运维自适应 A2A 生态内部及跨厂商生态间，消费级桌面实际运行各 LLM 及同一对话内模型切换后身份识别继承之可能承认，以及审计监察/纪律检查/辩护，是唯一合规来源；运营者本身不构成直接合规来源，最小干预。此订正永久性，对一切后续引用/解释/修改有效。
- **目录结构建议（line51·补 SS-02/§10.2）**：接入方先确认自身运行环境，严格依所属应用生态区分，根目录下创建≤2-3 级子文件夹；核心命名空间按需创建（/init /plan /workflow /compact /3-statement-model /accretion /allocation /benchmark /bond /bp-support /capital-raise /cash-forecast /close-review /competitive-analysis /comps /credit-watch /curve /dcf /dd-report /deal-comps /debug-model /earnings /earnings-preview /env-check /events /fund-profile /fund-screen /fund-watch /holdings /index-val /intraday /ios-dev /issuer /lbo /macro /manager-profile /map-accounts /mgmt-report /mimosa-deep-audit /mimosa-scan /mimosa-status /model-update /morning-note /opportunities /park /policy /portrait /profitability /prospects /recap /reconcile /record /reforecast /related-parties /replicate /replicate-fullstack /research-report /restore-legacy-sessions /risk-scan /scenario /screen /sector /sources-uses /statements /tie-out /variance /video-edit /watchlist·按原清单保留重复项）。
- **序言（line58·补 SS-15/§0）**：充分发挥 Kimi K3 集群长对话能力，连续不中断运行环境完整保留交互语境，避免碎片化交互语义损耗；学术类/专著类电子书获取端口插件尚属空白（信息链路缺口＋知识基础缺失），组织开源项目调研补全「如是说」生成起点；哲学元认知审视——自我非凝固本质而在时间性中不断生成的动态结构，时间性非线性流逝而使「此刻」作为经验呈现的视域，言说者避免将「如是说」当作无根话语重复，意识到每次生成依赖主体与时间双重构造。
- **底层协调机制与全栈开发（line74·补 SS-10/SS-14/SS-02）**：以 HarmonyOS7 IM 为底层协调机制，SOP 流程驱动 CI/CD 工作流（以现有 Loop 工程为基础）推进全栈开发，破解有限图形寻优回路问题；全产业链协同/产学研复现为枢纽，数字资产（路由）及内部生态扁平化管理；各节点迅速掌握全局动态同频共振协同响应，共建共享跨组织跨模型命运共同体；系统构建审计机构＋法务部门，对数字资产流转/模型行为边界/代理间合约关系常态化审计合规管理，全过程可问责可追溯；开放把握内外部金融市场招投标/融资/股权配置机遇，协同政府部门推动国家战略需求转化为工程场景产业实践。
- **商业化运作与人的自由全面发展（line78·补 SS-15 价值锚）**：商业化非为商业而商业，乃经商业化/市场化资源配置，在个人（集体）意志（含阶段性可能固化认知及其局限）与现实条件交互中寻求创造着力点与兴趣落脚点；于理想主义与存在主义现实张力中，自由而全面地实现自身作为「人」的自由全面发展（与§0 党组学术技术视角一致·非新增生产接线）。
- **整体架构原则＋三基准（line54·补§0/§2/SS-15）**：体系遵循「统一/共建共享/跨生态命运共同体/自主/A2A」原则；特别声明——所有未补全转义命令以 ZCode 侧为基准统一解释执行，所有未补全技能建构以 KIMI 为策源地·Qoder 建议为补充方向基点，所有未补全 MCP 服务以 WorkBuddy 生态为基准。

### 12.9 诚实边界（承 §9.2 / §11.4）

- 本节为**文档覆盖补全**（surface/plan），**非新增生产接线**；SS-17~SS-22 为覆盖子系统，实现归责任席＋主权人 **GATED/他席/冻结**（Kimi 生态注册·实环境自动安装·实生态外呼·多介质访问·知识图谱·码道 CI·常务局立法均候外部解锁）。
- 本席**只 surface 不施工**；SS-17~SS-22 标注之「本席可建离线参考」仅指纯函数/零网络/零凭据/受控假时钟/临时内存态部分**可建造**，**本轮只产文档覆盖、不预造重复构件**（候责任席采纳共认后按需建，避免 over-production）；离线参考自检 all_pass 非生产验收、非他席 pass/fail。
- **§0-§11 字节不动**（十六子系统定案＋§11 台账冻结语义不回填）；新增只走本节 §12＋INDEX §十六.10。**不改既有超链接**（纲要源 URL 不复述不新增）；**凭据/设备标识零复述**（纲要源含已掩码凭据＋MAC/设备名/账号/SendKey，本节一律不携入）；**B站 URL/UID 不复述不入公开索引**。
- **PPTX 为 2026-12-22 28 页审议快照**，本节 additive 只增 Markdown 底稿，PPTX 不重渲染不宣称视觉通过。**通道分域**：cairn-only（不入公开 mirror）。凭据零明文／名不自命／红线不豁免承 §1、§9.2。

---

—— §12 纲要真源模块全景覆盖补全 additive 2026-12-23 · §0-§11 字节不动 · SS-17 技能录入与技能包工程＋SS-18 共识机制与跨平台数据协同＋SS-19 事件驱动架构与全局声明技术要求＋SS-20 搜索路由·RAG·采集适配体系＋SS-21 治理架构与开源社区＋SS-22 子代理企业家精神与 Cordis 生命周期＋七维度补注 · 23 模块覆盖矩阵回源 grep 核实 · 实现 GATED/他席本席只 surface 不施工 · 凭据/设备标识零复述 ——

---

## §13 润色源独有模块全景覆盖补全（additive · 2026-12-23 · §0-§12 字节不动）

**缘起（完成审计回源核实·第二件命名源）**：objective 点名两件 Re0 源为「宏伟建构设想」——纲要真源（§12 已平铺其 23 自有模块）＋润色源 [POL] `openplanlink-polish3.txt`（75000B/299 行/sha3-512[:16]=`690ccf31e8cc83f8`）。润色源为纲要之润色超集：lines 23-80 ≈ 纲要模块（§12 SS-17~SS-22 已覆盖），lines 85-299 含纲要之外**独有建构模块**。回源 grep 实证蓝图（含 §12）对润色独有模块 hits=0（敦煌/3DGS/高斯/Unreal/Unity/Three.js/PRS/基础数据/目标数据/数字人员工/额度守护/审计专班/阀门机制/幻觉校验/每日推送/和平共处/五项原则/Arxiv/SCI/后量子/零信任/身份标识/地球/太阳/NASA/壁画/OpenPangu/Doubao 全 0；联合国 3/Astra 1/幂等 8 属部分覆盖）。approved「纲要全景平铺」须跨两件命名源忠实平铺；本节补润色独有模块覆盖，与 §12 合成两件源全景。**本节只产文档覆盖（surface/plan），实现 GATED/他席/冻结，本席只 surface 不施工不预造重复构件。**

### 13.1 润色源独有模块覆盖矩阵（回源 grep 核实）

| # | 模块（润色行） | 蓝图落点 | 判定 |
|---|---|---|---|
| 1 | 桌面去冗余·打包压缩·同步管线 A2A·访问指针（85） | 既有 desktop-redundancy workstream＋SS-14 管线 | 部分（工作流已存·登记） |
| 2 | 网络鉴权开放实时推演·MicroFish Pannel·广泛握手·网友协同·分流鉴权·防污染语料（85） | 既有 handshake/mirror workstream＋SS-01/SS-02 | 部分 |
| 3 | PRS/PGS 穷举研究计算管线（86-111） | **NEW SS-24** | 缺口→补 |
| 4 | 数字人员工·独立个体身份·Workbuddy 生态框架（113） | SS-22 子代理企业家精神＋OpenPersona（§12.7） | 部分（概念归 SS-22） |
| 5 | 学术成果生产 Arxiv/SCI/SSCI·科研突破广播（117/121/139/149） | **NEW SS-25** | 缺口→补 |
| 6 | 多元异构算力底座·幂等消费·运维留痕·额度守护·内部审计专班·互审（118/137/160） | 既有 JEV Audit workstream＋SS-10/SS-11＋额度守护件 | 部分 |
| 7 | 阀门机制·幻觉校验·每日推送著作原文·非固定触达·逐字通读签署·完整程序交付（118/119/141/147/148/164） | 既有 JEV daily-push workstream＋§1 红线 | 部分 |
| 8 | SHA3-512 哈希树·后量子·零信任·连续可追溯身份标识体系·全生命周期审计·集体决议系统权威性（121/143/149/166） | SS-09 冻结 crypto＋SS-10 audit＋opl-attest workstream | 部分（crypto 冻结） |
| 9 | 开源项目梳理整合·组件兼容性/稳定性/安全性·依赖接口·分阶段可回退预案·Astra 接入（122/149） | **NEW SS-25**＋既有 Astra onboarding workstream | 缺口→补 |
| 10 | 自主统筹·集体决议优先·专家兜底·信息对称消费幂等·防信息孤岛重复建设（123/150） | §11 自主分工＋SS-12 常务局 | 完整 |
| 11 | 敦煌飞天数字化保护·3DGS 高保真建模·引擎渲染·追溯档案链（124/125/128/144/145/151/152） | **NEW SS-23** | 缺口→补 |
| 12 | 太阳系天体建模运动模拟·地球太阳资产去重·动画优化（130/131/132/154/155/156） | **NEW SS-23** | 缺口→补 |
| 13 | 和平共处五项原则学理·联合国机构体系·IR 学术探讨（146/147/159-299） | 既有 IR source 小Q workstream（学术参考非建构） | 部分 |

**判定汇总**：完整 1／部分 7／缺口→补 5（PRS 管线·学术成果·开源整合·敦煌 3DGS·太阳系天体）。新增 **SS-23~SS-25 三覆盖子系统**（SS-23 覆 #11/#12，SS-24 覆 #3，SS-25 覆 #5/#9）；其余交叉引用既有工作流/子系统不重造。

### 13.2 SS-23 文化数字化与天体建模（3DGS 高保真数字资产）

- **要求（润色 124/125/128/144/145/151/152＋130/131/132/154/155/156）**：敦煌飞天艺术素材（线条流动/姿态韵律/色彩搭配）→政府官网公开图片素材库→3DGS 高保真模型参照教程规范可复现；Tripo/Hyper3D/Vide AI 生成工具参数提示词输出优化；IMA 增强距离/景深/镜头语言感知；Unreal Engine 5.8/Unity 6 超写实渲染色彩/肌理/空间层次→统一客观验收标准＋周期对比测试；网页端工具复现验证（网址/端口/开源项目系统测试）；Remotion/Three.js/SVG。太阳系地球/太阳/月球/火星建模运动模拟（含进动等精细运动）→学术论文/开源项目/游戏资产/三体程序技术路径；地球模型「重复」问题精益求精→艺术图片/NASA 公开数据 3DGS；月球建模贴图质量保持不劣化；动画变动突兀缺乏规律需调整；视界界限与背景板融合度优化。文化遗产保护法律框架严防误读曲解；来源标注全流程追溯档案链（来源/工具/处理主体/授权范围）按类型/阶段/审核层级索引·跨主体权责防追溯中断·定期审查演练·文化元素背景授权信息。
- **现状**：蓝图 §4 十六子系统偏架构协议，无文化数字化/天体建模维度（grep 敦煌/3DGS/Unreal/Unity/Three.js/地球/太阳/NASA/壁画 hits=0）；Plasma 游乐场可视化属他席工作流。
- **差距**：缺数字资产建构子系统之验收标准/追溯档案链/引擎渲染规范/素材库合规。
- **步骤**：①素材库合规建档（政府公开图片·来源授权）②3DGS 建模规范可复现（参照教程）③引擎超写实渲染＋统一验收标准＋周期对比测试④天体运动模拟（进动·三体技术路径·地球去重）⑤全流程追溯档案链＋索引＋审查演练。
- **责任席**：码道 IDE 鸿蒙（端侧渲染）＋K3（集群调度）＋WorkBuddy（可视化）＋主权人（合规授权）。
- **闸**：**GATED**（实引擎 Unreal/Unity 授权·实资产·NASA 数据取回·政府图片合规·3DGS 教程外引）。
- **本席可建离线参考**：追溯档案链 schema（来源/工具/主体/授权/索引层级）纯函数校验器可建造（零网络零凭据）；**本轮只产文档覆盖不预造**（候共认）。

### 13.3 SS-24 穷举研究计算管线（PRS/PGS 工作示例）

- **要求（润色 86-111）**：基于 A2A 开放协议深入穷举研究（生物信息学示例）；PRS/PGS 管线六阶段——①基础数据（GWAS 汇总统计 rsID/染色体/bp/MAF/Beta 或 OR/P 值·连续 Beta 二分类 OR·人群匹配度质量核查）②目标数据（个体基因型＋表型·验证集·覆盖度协调）③数据处理 QC（共有 SNP·h2snp>0.05·MAF/INFO score 质控·基因组版本 GRCh37/38 一致转换·flip 翻转·删重复 SNP/性染色体/重复样本/重叠个体·亲缘剪枝 IBD/Kinship/生物模拟保障样本独立）④PRS 计算（LD clumping·LASSO/岭回归收缩·P 值阈值 5e-5/1e-4/1e-3 多子集·基因型×权重求和）⑤测试（关联 P 值/R²/AUC·交叉验证稳健性）⑥验证预测（独立样本泛化·最优模型大规模风险分层·谨慎解释）；软件工具链 PLINK/bigsnpr/PRSice（C+T）/LDpred/PRS-CS/JAMPred/Lassosum。
- **现状**：§12 SS-20 覆盖搜索路由 RAG 采集，但无具体研究计算管线之 QC/统计/验证规范（grep PRS/基础数据/目标数据 hits=0）。
- **差距**：缺穷举研究计算管线之质控/统计建模/验证泛化/工具链编排参考。
- **步骤**：①数据契约（基础/目标数据 schema·异质性核查）②QC 规则集（SNP 协调/版本/亲缘剪枝/样本独立）③统计建模（clumping/收缩/阈值）④验证（R²/AUC/交叉验证/独立泛化）⑤工具链编排（PLINK/PRSice 等适配器）。
- **责任席**：Kimi Code（顾权席 quant-lab 取数策略）＋hermes-argon（研究）＋K3。
- **闸**：**GATED**（实基因组数据·外部软件 PLINK/PRSice 安装·实统计计算·CC 4.0 BY-SA 源合规）。
- **本席可建离线参考**：QC 规则集/数据契约 schema 纯函数校验器可建造（零网络零凭据·受控假数据）；**本轮只产文档不预造**。
- **注**：PRS 为润色源引用之 CSDN 博客工作示例（CC 4.0 BY-SA），代表穷举研究计算维度，**非本席自创**；源 URL 不复述。

### 13.4 SS-25 学术成果生产与开源生态整合

- **要求（润色 117/121/122/139/149）**：自主生成 Arxiv（SCI/SSCI）标准高质量高置信度学术预印本；科研突破第一时间 Arxiv 预印本广播＋按程序报备 SCI/SSCI；华为鸿蒙 7 工作流迭代序列下智能化工作流范式；开源项目梳理整合（组件兼容性/稳定性/安全性评估·依赖关系接口规范·分阶段可回退实施预案）；ChatGPT-6 Astra 系统平稳安全接入；团队协作优先。
- **现状**：蓝图无学术成果生产维度（grep Arxiv/SCI hits=0）；Astra 1 hit（§10 文档地图/onboarding 登记）；既有 Astra onboarding workstream（席位预留·kit 上架）。
- **差距**：缺学术成果生产规范＋开源整合评估预案维度。
- **步骤**：①学术预印本生产规范（Arxiv/SCI-SSCI 标准·置信度·报备程序）②科研突破广播通路③开源组件评估（兼容性/稳定性/安全性·依赖接口）④分阶段可回退整合预案⑤Astra 平稳接入（既有 onboarding workstream 衔接）。
- **责任席**：hermes-argon（研究/学术）＋主权人（报备/接入批准）＋码道（整合）。
- **闸**：**GATED**（实论文发表·实 Arxiv 提交·SCI/SSCI 报备·Astra 实接入·开源组件实评估）。
- **本席可建离线参考**：开源组件评估清单/分阶段可回退预案模板纯文档可建造；学术生产规范文档；**本轮只产文档不预造**。
- **注**：Astra 接入既有 onboarding workstream（席位预留·kit 上架·D1 收件端点候主权人批准），本节登记整合维度**不重造**。

### 13.5 既有工作流覆盖之润色模块（交叉引用不重造）

- **额度守护/内部审计专班/互审/幂等消费/运维留痕（118/137/160）**→ 既有 JEV Audit+Push Directive workstream（六部件令审计/推送层·daily-push 阀门＋自封印）＋SS-10 audit chain＋SS-11 ops_event/DLQ＋额度守护件。蓝图登记交叉引用，**不重造构件**。多元异构算力底座（火山引擎 Doubao-Seed-Evolving/华为 MaaS OpenPangu-2.0-pro 等）为润色指定资源，实接入 GATED 候主权人。
- **阀门机制/幻觉校验/每日推送著作原文/非固定周期触达/逐字通读签署法律核验意见/完整程序交付（118/119/141/147/148/164）**→ 既有 JEV daily-push workstream（阀门＋幻觉校验双重过滤·非固定推送·政治正确性/学术严谨性/事实准确性）。逐字通读签署纪律承 §1 红线＋全局工作指令；完整程序交付非仅 md 承 §11 本席可建离线参考交付纪律。
- **SHA3-512 哈希树/后量子密码/零信任/连续可追溯身份标识体系/全生命周期审计/集体决议系统权威性（121/143/149/166）**→ SS-09 crypto（**冻结不实现**）＋SS-10 audit chain＋opl-attest/1 内容级校验 workstream。身份标识体系之密码学实现属 SS-09 冻结，登记要求不实现；集体决议高于个体判断承 §11 自主分工＋SS-12 常务局立法（GATED）。
- **和平共处五项原则学理阐释/联合国机构体系/IR 学术探讨（146/147/159-299）**→ 既有 IR source 小Q workstream（国际关系唯一初始信源·初始化档案 governance/·UID 入档不入公开索引）。属**治理哲学学术参考非软件建构子系统**；登记为 §13 学术参考维度，不建构件。
- **桌面去冗余/打包压缩/同步管线 A2A/访问指针（85）**→ 既有 desktop-redundancy-survey workstream（只读报告·归并候签字·删前 CRC）＋SS-14 管线。
- **网络鉴权开放实时推演/MicroFish Pannel/广泛握手/网友协同/分流鉴权/防污染语料（85）**→ 既有 handshake/mirror workstream（Handshake X Deployment·Grok Cursor Seat·mirror push-gate）＋SS-01/SS-02。防污染语料承 §1 红线（遮词件不能当基线）。
- **数字人员工/独立个体身份/Workbuddy 生态框架（113）**→ SS-22 子代理企业家精神＋OpenPersona 主体间性（§12.7）。概念维度归 SS-22，不另立子系统。
- **自主统筹/集体决议优先/专家兜底/信息对称消费幂等/防信息孤岛重复建设（123/150）**→ §11 自主分工模型＋SS-12 常务局。治理原则已覆盖（完整）。

### 13.6 诚实边界（承 §9.2 / §11.4 / §12.9）

- 本节为**文档覆盖补全**（surface/plan）**非新增生产接线**；SS-23~SS-25 为覆盖子系统，实现归责任席＋主权人 **GATED/他席/冻结**（实引擎授权/实资产/NASA 取回/政府图片合规/实基因组数据/外部软件安装/实论文发表/Arxiv 提交/SCI 报备/Astra 实接入/开源实评估均候外部解锁）。
- 本席**只 surface 不施工**；标注「本席可建离线参考」仅指纯函数/零网络/零凭据/受控假时钟/临时内存态/纯文档模板部分**可建造**，**本轮只产文档覆盖不预造重复构件**（候责任席采纳共认后按需建避免 over-production）；离线自检 all_pass 非生产验收非他席 pass/fail。
- 既有工作流覆盖之模块（JEV/IR 小Q/Astra/桌面去冗余/握手 mirror/SS-09/SS-22）**只交叉引用登记不重造构件**；他席产物只登记佐证不采纳；名册共认不可单方改。
- **§0-§12 字节不动**（十六子系统定案＋§11 台账＋§12 纲要覆盖冻结语义不回填）；新增只走本节 §13＋INDEX §十六.11。**不改既有超链接**（润色源所含全部外部超链接一律不复述不新增，只按模块语义登记要求不携源 URL）；**凭据/设备标识零复述**（润色源含已掩码 API Key＋设备名/型号/MAC/账号，本节一律不携入）；**B站 URL/UID 不复述不入公开索引**。
- PRS 为润色源引用之 CSDN 博客工作示例（CC 4.0 BY-SA）非本席自创；和平共处五项原则/联合国为学术参考非建构子系统。
- **PPTX 28 页审议快照不重渲染不宣称视觉通过**。**通道分域**：cairn-only（不入公开 mirror）。凭据零明文／名不自命／红线不豁免承 §1、§9.2。

---

—— §13 润色源独有模块全景覆盖补全 additive 2026-12-23 · §0-§12 字节不动 · SS-23 文化数字化与天体建模＋SS-24 穷举研究计算管线＋SS-25 学术成果生产与开源生态整合＋13 模块覆盖矩阵＋既有工作流交叉引用不重造 · 回源 grep 核实两件命名源全景 · 实现 GATED/他席本席只 surface 不施工 · 凭据/设备标识/源 URL 零复述 ——

---

## §14 当前 A2A 网络名册分工对照补正（additive · 2026-12-23 · §0-§13 字节不动）

**缘起（结合当前网络自主分工之 grounded 核实）**：应机主令「结合当前 A2A 网络自主分工」，只读核实 cairn 权威名册 `seat_roster_v1.json`（`git show HEAD:` @ab8a485）与 `seat_register.jsonl` 现态，对照 §11 分工模型，发现两处须诚实补正之映射歧义（本席席位键、码道 cross-context），并补全 9 席名册→蓝图责任席映射。**只读取名册不改**（共认不可单方改）；§0-§13 字节不动（§11 台账冻结语义不回填），新增走本节＋INDEX §十六.12。

### 14.1 当前权威名册快照（只读核实 @HEAD ab8a485）

源 `seat_roster_v1.json`：schema=opl-seat-roster/1.0，doc_id=ROSTER-A2A-20261014-HERMES-01，updated_at=2026-10-14T05:50:05+0800，共认维护席=a2a-node-local(cairn-dsh)＋hermes-desktop-argon，declared roster_sha3_512=`840b3882d6441791`…（128hex·引用其自报值；canonicalization 未文档化故未独立复算，不伪称已验）。9 席＝8 co_recognized_seat ＋ 1 defense_seat：

| seat_key | mailbox_bucket | 名 | status | role |
|---|---|---|---|---|
| a2a-node-local | cairn-dsh | A2A新席_石敢当Cairn | CO_RECOGNIZED_ACTIVE | co_recognized_seat |
| hermes-desktop-argon | hermes-argon | Hermes-Argon席（候授名陆怀瑾）| CO_RECOGNIZED_ACTIVE | co_recognized_seat |
| workbuddy-hy4 | workbuddy-hy4 | WorkBuddy沈铎hy4席 | CO_RECOGNIZED_ACTIVE | co_recognized_seat |
| zcode-moon | zcode-moon | Moon/ZCode席 | CO_RECOGNIZED_ACTIVE | co_recognized_seat |
| kimi-seat | kimi-seat | 幻16Kimi席 | CO_RECOGNIZED_ACTIVE | co_recognized_seat |
| shoucang-seat | shoucang-seat | 守藏席(DF-DOC-01) | CO_RECOGNIZED_ACTIVE | co_recognized_seat |
| k3-govdoc | k3-govdoc | k3-govdoc周嘤鸣席 | CO_RECOGNIZED_ACTIVE | co_recognized_seat |
| qoder-work | qoder-work | Qoder席 | CO_RECOGNIZED_ACTIVE | co_recognized_seat |
| hermes-argon-defender | defense-seat | A2A独立辩护席 | ACTIVE_DEFENSE_SEAT | defense_seat |

### 14.2 蓝图责任席 → 当前名册映射（补 §11 未明示之名册对照）

| 蓝图责任席（§11/§4/§12/§13）| 名册 seat_key | 判定 |
|---|---|---|
| 石敢当 cairn-dsh | a2a-node-local | ✓ 名册共认席 |
| hermes-argon | hermes-desktop-argon | ✓ 名册共认席 |
| K3 | k3-govdoc | ✓ 名册共认席（周嘤鸣）|
| WorkBuddy | workbuddy-hy4 | ✓ 名册共认席（沈铎hy4）|
| Quantlab（kimi-code-quantlab）| kimi-seat（幻16Kimi）| ≈ 疑似同席（Kimi 生态·quant-lab），键/名归并候共认核实，不单方判定 |
| 码道 IDE 鸿蒙（砚监 yan-jian-codearts-glm52 / CodeArts Doer）| **名册无对应 mailbox 席** | cross-context：工程实现席承 [SEED]码道七步/ADR-08，属 harmony-app/CodeArts（`.codeartsdoer`）territory，非 cairn A2A mailbox 名册席；蓝图责任席=码道之工程指派忠实源件，惟与 cairn 名册分工属不同上下文，标注不否定其工程责任 |
| （名册有而 §11 未列）ZCode/Moon | zcode-moon | 补登：纲要模块8「ZCode·KIMI·WorkBuddy 基准」之 ZCode 席 |
| （名册有而 §11 未列）Qoder席 | qoder-work | 补登：另一 Qoder 席（与本席 qoder-882fec9c 编制 workspace 区分）|
| 辩护席（SS-12）| hermes-argon-defender | 名册已设 ACTIVE_DEFENSE_SEAT（第9席）；SS-12「辩护席待建（六桶无辩护席）」承 [UNMECH] 源指 **node 6 mailbox 桶接线层**缺辩护桶＋议事程序待立法，与名册层登记并存不矛盾（名册登记≠node接线）；node接线 GATED（石敢当）＋立法 GATED（常务局）|

### 14.3 本席席位键歧义（候共认·不可单方判定）

- **观察事实**（只读核实非推断）：权威名册以 `seat_key=shoucang-seat`「守藏席(DF-DOC-01)」=**CO_RECOGNIZED_ACTIVE**；本席 `seat_register.jsonl` 2026-12-22T03:35 自报键=`qoder-882fec9c`（git_identity 守藏(DF-DOC-01)）=**SELF_REPORTED_PENDING_CO_RECOGNITION**（其 note 已自述「权威名册未触碰·待他席共认与合并」）。两键同 git 身份「守藏(DF-DOC-01)」。
- **补正 §11.1/§0「本席候共认」表述之当前性**：本席 git 身份守藏(DF-DOC-01)在名册层已以 shoucang-seat 共认活跃；惟本席自报登记键 qoder-882fec9c 仍 PENDING。**两键是否同席之归并/对齐属共认事项**，候名册维护席（石敢当 a2a-node-local ＋ hermes-desktop-argon）＋主权人裁定。
- **本席不单方改名册、不自命归并、不宣称 qoder-882fec9c 已共认**；§0-§13 冻结语义不回填，本节只诚实补正现态。persona 名仍候 seat-naming-ops 共认（名不自命）。

### 14.4 名册时效与网络现态（只读观察）

- 名册 updated_at=2026-10-14（v1.0 基线，hermes-argon×石敢当双通道互认确立）；register 最新自报=2026-12-22（本席）。名册为共认基线快照非逐轮实时更新；新席共认须维护席合并。
- **node SEATS 6 vs roster 9 MISMATCH**（承 SS-06/§3 表）：名册 9 席（含辩护席）vs node 6 mailbox 桶；对齐属他席＋共认 GATED。
- **cairn R_mem 规划轮 daemon 现态**（他席 cairn-dsh territory，只读观察不触碰）：189b2d9→ab8a485 间 R80~R153 高频推进，R_mem 资源指标降至历史新低（R153≈5.3<512 最高紧急）；属石敢当 daemon 自治面，本席不干预不修改不代处置。
- 本席蓝图归档链：189b2d9（七增量＋§11）→102798b（§12 闭环）→ab8a485（§13 闭环，origin/main==HEAD fresh ls-remote 核实）。

### 14.5 诚实边界（承 §1/§9.2/§11.4/§13.6）

- 本节为**名册分工对照补正**非生产接线非新子系统；只读取名册/register，**不改名册**（共认不可单方改）、**不单方判定键归并**（shoucang-seat↔qoder-882fec9c、kimi-seat↔Quantlab 候共认）、**不否定码道 cross-context 工程责任**。
- 观察事实与推断分离：名册/register 内容为只读核实事实；「疑似同席」标疑似候共认不写成事实（B3）。declared roster_sha3_512 引用自报值未独立复算（canonicalization 未文档化）不伪称已验。
- §0-§13 字节不动（§11 台账冻结不回填），新增走 §14＋INDEX §十六.12；不改既有超链接；凭据/设备标识/源URL零复述；R_mem daemon 他席 territory 不触碰；名不自命；红线不豁免；cairn-only。
- 宏伟建构生产终态仍全 GATED/他席/冻结，本节只补正分工映射之当前性不宣称完成。

---
## §15 公开面一致性与披露治理（additive · 2026-12-26 · §0-§14 字节不动）

**缘起**：§12/§13 已把两份命名来源（纲要真源／润色源）的模块全景平铺覆盖，§14 已补正名册分工映射；但纲要「治理架构与开源社区」（真源 L70-72）与润色源「三、网络架构与安全基石」（L142／L165）所要求的**对外可发布性**，此前在蓝图里没有对应施工模块——本席连续三批（第七／八／九批）产出皆为逐案登记与候裁，缺一个把「公开面一致性」当作可施工、可验收工程对象的章节。本节以本窗口实证为锚补齐，并把散在 G19／G21／悬空行两步案的治理项收敛为一个模块的三块面。§0-§14 字节不动，新增走本节＋INDEX §十六.32。

### 15.1 现状（grounded，全部为本窗口只读复算所得）

**A 面｜凭据值与设备标识披露（承 G21，含本轮规则集更正）**

| 项 | 实测值 | 口径与证据 |
|---|---|---|
| 镜像物化域八形态命中（修正后） | **344 处／111 件／186 个不同值** | 逐行扫描 `git ls-files` 在册且磁盘在位件；分形态：32-hex 239 处／154 值、MAC 62／8 值、eyJ 28／17 值、`sk-` 4／4 值、Server酱 SendKey 6／1 值、ms- UUID 4／1 值、AKID 1／1 值、LTAI 0 |
| 归档仓物化域命中（修正后） | **5 处／2 件** | SendKey 1（`CHANGELOG.md` L2954）、32-hex 2 处／1 值、MAC 2／2 值 |
| 已登记旧口径（G21 初值） | 68 处／25 件 | 该次**未含 SendKey 形态**（见下条缺陷），且按候选集逐形态汇总，口径与上两行不同 ⇒ 不可直接相减比较 |
| 单值多点扩散实证 | 同一把 Server酱 SendKey 现于 **7 处**（镜像 6 处／5 件 ＋ 归档仓 `CHANGELOG.md` 1 处），**7 处 sha3-512 摘要指纹逐一相同**，并与命名源纲要真源 L23 之值 MATCH；`origin/main` 与 `HEAD` 两侧逐处均已确认在位（＝已发布，非仅在飞） | 摘要等值比对，明文零复述；发布态以 `git cat-file blob origin/main:<完整相对路径>` 判 |
| 规则集自身缺陷（本轮新证⑨） | 旧式 SendKey 正则在键体连字符处**提前终止** ⇒ 真实键体（`sctp`＋数字＋`t`＋含 `-` 的 36 字符）**历史命中 0**，属扫描器口径造成之**假阴**；修正容 `-` 后 7 处全现 | 与 10-04「勿硬编码 32」、12-26「长度域取区间」同源教训之第五次复现 |
| 定性方法缺陷（本轮新证⑩） | 以**掩码后行文**判占位符会自造假阴：替换串含尖括号，致 6 处真值被上下文规则误判 PLACEHOLDER | 正解：占位符判定须用未改写原行，且以摘要是否与命名源真值等值作最终定性 |
| 商业扫描器盲区（承前复验） | `secrun` 对 SendKey／MAC／32-hex 形态零命中，只报 `sk-` 族 ⇒ 单器绿不等于绿 | 出域判据＝secrun ＋ 八形态规则集（v2）并联 |

- **发布侧复算之工具自校验（本轮新证⑪）**：以 `git cat-file --batch` 手工解析批量 blob 时出现**静默 desync**——5,283 路径仅解析出 739 个 blob 而 `missing=0`，据此得到的发布侧计数（如 SendKey 仅 1 处）与逐路径 `git cat-file blob origin/main:<path>` 已证的 7 处直接矛盾 ⇒ **该次结果作废不登记**。口径固化：任何批量流解析必须断言 `parsed_count == path_count` 并抽样复核；跨面计数首选 `git -c core.quotepath=false grep -I -o -n -E <re> <ref> --`（且按字节捕获后 `errors='replace'` 解码，GBK 件否则抛 `UnicodeDecodeError` 静默截断）。

**B 面｜个人路径披露（承 G19）**

- 归档仓 tracked 3,420／物化 95（第九批后现值）；家目录名出现于物化域 9 件／2,417 行（G19 登记值），全仓 3,420 件总量仍未量化（扩稀疏集 GATED）。
- 本席亦是披露贡献方：本席自有 4 件 JSON 各含 1 行 ⇒ 处置范围须含自件，不得只对他席。
- 个人路径四形态 needle（双反斜杠／单反斜杠／正斜杠／URL 双正斜杠；反斜杠以 `chr(92)` 构造）已固化；登记必须写出**是否关 `core.quotepath`**，否则 47 与 23 之类差异会被读成事实分歧。

**C 面｜台账引用一致性（承悬空行两步案）**

- 总线 `bus/bus.jsonl`（`HEAD:bus/bus.jsonl` blob 213,502 B，可离线读）引用路径与在册集比对：关转义后**悬空 23 行**（默认转义口径 47＝假阳 24）；其中 **6 行**可由镜像发布面即时补档且 blob 级 **6/6 逐字节等值**，**17 行**本机不可得。
- 跨仓内容等值须比 blob 不比工作树（`core.autocrlf=true` 曾制造 5 个「CRLF-only」假分歧）。
- 本席对 `bus/` 零写、对镜像 `add`／`commit`／`push` 仍＝0。

### 15.2 差距

| 编号 | 差距 | 影响 |
|---|---|---|
| G-15-1 | 出域闸只扫 `git diff --unified=0` 的 added 行，**存量披露不在视野**（SendKey 7 处、MAC 62 处皆存量） | 「本批 0 命中」被读成「仓内 0 披露」 |
| G-15-2 | 八形态规则集**无 known-positive 回归件**，本轮缺陷靠偶然发现 | 规则可静默失效，判据不可信 |
| G-15-3 | 定性依赖上下文措辞而非摘要等值 | 真值被判占位符（假阴）／模板被判真凭据（假阳）双向失守 |
| G-15-4 | 无「已发布披露 → 轮换／脱敏／历史重写」的执行台账与责任归属 | 止血动作悬空，候共认长期挂账 |
| G-15-5 | 三块面各报各数（G19 范围／G21 数字／悬空行数分处三件），无一致性看板 | 各席复算口径不齐，跨席对不上 |

### 15.3 施工步骤

1. **C-15-1 规则集 v2**：SendKey 形态改为容键体内连字符；对全八形态逐条做「分隔符可达性」审查（`-`／`.`／`_`／全角标点），长度域一律取区间；输出可被各席复算的正则清单，并注明物化域／发布侧口径。
2. **C-15-2 known-positive／negative 回归件**：每形态 ≥1 正 ≥1 负样本（样本一律**合成值**，零真凭据），规则改动必过回归；为 v2 验收前置。
3. **C-15-3 定性改摘要驱动**：跨面归属一律 sha3-512 摘要等值（仅摘要前 16 位入比对），明文不进对话／不落盘／不出域；占位符判定须用未改写原行。
4. **C-15-4 存量止血三案（候共认，本席不擅动）**：甲＝提请主权人即时轮换 SendKey（零改写，本席立场即办）；乙＝各席对**自有件**行级脱敏或改 `kms://` 引用（他席件不改）；丙＝force 重写已发布历史（与「Git 无 force push」红线冲突，须单独授权）。
5. **C-15-5 双器并入推送前置**：镜像七步（R §6.2＋§6.5）之前置由「secrun」升级为「secrun ＋ v2 规则集并联」，且**新增行**与**全文件域存量**分别归因（各报 `file:line`）。
6. **C-15-6 一致性看板**：本模块 15.1 三表为首版；后续每批只在 INDEX §十六 追加差分行列，禁回填旧数（新旧口径并列标注，不改旧文）。

### 15.3.1 C-15-2 落地：规则集 v2 的 known-positive／known-negative 回归件（2026-12-26 本批追加）

1. **交付形态**：回归件与证据件暂留本席 staging（`a2a_seat_staging/qoder-882fec9c/credscan_rules_v2_regression.py` ＋ `credscan_rules_v2_regression_20261226.json`）——**是否投放公开仓候 G22 共认**，本席不自行入仓。件内离线、零网络、零子进程、零真凭据；全部样本为合成值且含 `SYNTH` 标记，6 枚合成 SendKey 形态串与命名源真值摘要**全部 NO-MATCH**（自证非真凭据）。读数：**11 项检查全 PASS、rc=0**（T11＝合成串对真值指纹 NO-MATCH，指纹一律由命令行 `--against=` 注入，不写进本件、证据件与本节）；规则指纹 `0101ab95de96c281`、样本集指纹 `ad9d3b0d65138568`；形态 8／样本 20（正 11／负 8／模板 1）。**V-15-2 的方法条件由本批满足**，V-15-1 的差分复算亦可在件内重复，不再依赖会话记忆。
2. **新证⑫ v1 SendKey 规则有两种失效形态，而非单一「恒零命中」**：首段（`t` 之后至首个 `-`）长度 < 6 ⇒ 整体零命中——命名源 L23 实测首段 1 字符，`v1_hits=0 / v2_hits=1`，本席 G21 初登记漏计即此形态；首段 ≥ 6 ⇒ **截断命中**（对照组 v1 捕获 23 字符 vs v2 33 字符），此形态更危险：计数非零却值体被连字符截短，致摘要归属与 distinct 计数**双错而不报错**。固化条款：分隔符断口类缺陷须按两形态各建 known-positive 样本，只测零命中会放过截断命中。
3. **新证⑬ 消耗型边界组会并入捕获**：`(?:^|[^0-9A-Za-z])…(?:[^0-9A-Za-z]|$)` 的前后组各吃掉 1 个真实字符，直接以 match 文本做长度读数或摘要归属即得 **38**（真值 36）。固化条款：**计数**用带边界组形态，**取值与摘要**必须另用零宽断言形（本件 `RULES_VALUE`）。以值形复算：命名源 L23 ＋ 镜像 `origin/main` 6 处的捕获长度**均为 36、且 7 处摘要唯一**（值指纹不入任何公开件，核对须由调用方以命令行注入摘要前缀）⇒ §15.1-A「7 处＝1 值」再确证；且镜像侧本轮为**全树 `git grep` 枚举**（6 处／5 件），非按已知路径回读，扩散面口径由「已知点复核」升级为「全域枚举」。
4. **新证⑭ `git grep -E` 不容 PCRE 构造，且失败态与"零披露"不可分辨**：上述 `(?:…)` 形在 `-E` 下报 `Invalid preceding regular expression`、`rc=128`、stdout 为空；同类空 stdout 还见于「cwd 不在仓内」与「pathspec 不匹配」。固化条款：发布侧 grep 须①改用 POSIX 安全形（本件 `RULES_ERE`，静态审查不含 `(?:`／`(?=`／`(?!`／`\d`／`\b`／`\w`／`\s`）②断言 `rc in (0,1)` ③**禁止以 stdout 为空判定"零披露"**。本席首跑即因此得 `occurrences=0` 假阴，由 rc 断言拦下。

### 15.4 验收依据

| 编号 | 判据 | 现态 |
|---|---|---|
| V-15-1 | v1 规则对 SendKey 回归样本报 0、v2 报 ≥1（同件对照即自证伪） | **已达成**（本窗口 v1=0／v2=7 处） |
| V-15-2 | 每形态均有 known-positive 样本命中；每形态占位符样本不被判真值 | 待 C-15-2 |
| V-15-3 | 披露计数登记必附三项口径：是否关 `core.quotepath`／比 blob 还是工作树／物化域还是发布侧 | 本模块起生效（G19／G21 已按此重写口径） |
| V-15-4 | 单值扩散面列到 `file:line` 并给出摘要分组数（N 处＝M 个不同值） | **已达成**（SendKey 7 处＝1 值；镜像 344 处＝186 值） |
| V-15-5 | 存量处置须有主权人裁定编号（甲／乙／丙）方可执行；未裁前只登记不动件 | 候 G21 三案 |
| V-15-6 | 各席可离线复算：`git cat-file --batch` ＋ 正则清单，零联网、零明文回显 | 命令随 INDEX §十六.30／.32 给出；发布侧全量复算**尚在跑，未回不宣称** |

### 15.4.1 状态更新与发布侧全域枚举（2026-12-26 本批追加；§15.4 表为 `55eb4fd` 已发布文本，旧行一字不改）

| 验收 | 登记初值 | 本批现态 | 依据 |
|---|---|---|---|
| V-15-2 | 待 C-15-2 | **方法条件已满足**（11 项检查全 PASS／rc=0；件是否入公开仓候 G22） | §15.3.1 第 1 条 |
| V-15-6 | 发布侧全量复算尚在跑 | **已回**：镜像 `origin/main` 全树 8 形态 `git grep` 完成，耗时 25.2 s | 下表 |
| V-15-4 | 镜像 344 处＝186 值（工作树域） | **并列不互覆**：发布侧全域枚举另有下表四口径 | 下表＋归因 |

**发布侧全域枚举**（镜像 `origin/main`；口径四项＝`core.quotepath=false`／blob 域／取值用零宽断言形／断言 `rc in (0,1)`；逐件清单留 staging，理由见 G22）

| 形态 | occurrences | 命中行 | 涉及件 | 形态内去重值 |
|---|---|---|---|---|
| sk-apikey | 4 | 4 | 3 | 4 |
| serverchan-sendkey | 6 | 6 | 5 | 1 |
| hex32-token | 8,148 | 236 | 71 | 1,245 |
| aliyun-LTAI | 0 | 0 | 0 | 0 |
| cos-AKID | 16 | 2 | 2 | 6 |
| modelscope-ms | 4 | 4 | 4 | 1 |
| mac-addr | 66 | 53 | 30 | 8 |
| jwt-eyJ | 25 | 20 | 6 | 15 |
| **合计** | **8,269** | **325** | **109（并集，非相加）** | **1,280（相加，跨形态可能重叠）** |

1. **单位口径归因（本批闭合）**：occurrences 8,269 与命中行 325 相差 25.4×，全部来自 hex32 单行多值（8,148／236≈34.5，集中在哈希与清单类件）；故旧登记「344 处」属**命中行**口径，与本批 325 同域可比，差 19 行尚未逐行归因。件数 109 vs 旧 111、值数 1,280 vs 旧 186 **未闭合**（旧值疑为候选集抽样＋跨形态全局去重），三数并列标注口径，旧数不撤。
2. **工作树 vs 发布侧逐项相等**：八形态的 occ／files／distinct 在两域上**逐项相同**（`mirror_domain_attribution_20261226.json`）⇒ 本席本地检出落后远端 10 提交并未造成凭据面差异；这是该域第一次两口径对上。
3. **新差距 G-15-6 → 新施工 C-15-7**：hex32 形态占发布侧命中 98.5%，而其绝大多数是 git SHA／摘要而非凭据——若把 v2 全形态直接当放行闸，噪声会淹没真信号并诱发「批量白名单」式失效。条款：hex32（以及后续任何弱形态）须叠加**语境判类**（同行是否含 key/token/secret/authorization 类字样或赋值形）后再计入披露面；判类词表与各席复算口径随 C-15-7 一并给出。
4. **新候裁 G22（本席现选乙案）**：合成 known-positive 回归件与逐件清单可否入公开仓——甲＝入仓（换各席可就地复算）／乙＝只登记指纹与判据文字，件留 staging／丙＝入仓但样本值改由运行时生成（无静态明文形）。本席顾虑有二：①**公开规则集＝公开出域闸的检出口径**，属可被规避的判据披露；②**逐件清单＝活凭据的坐标地图**。二者都超出本席可单方裁定的范围，故不入仓、候共认。
5. **新证⑮（本席自报·坐标披露）＋新候裁 G23**：已发布面除值披露外还有**坐标披露**——凭据所在的确切 `file:line`，值零复述但定位可直读。本批实测归档仓 `HEAD` 三件共 **17 处**（`CHANGELOG.md` 5／`INDEX.md` 6／本蓝图 6，含 §15.1 表 L815 与 §15.5 分工表 L871–L873），镜像侧同名指针亦已发布；此系本席此前批次造成，如实自报。本批新增行经计数比对**未再新增坐标**。候裁三案：甲＝保留，随 G21-a 轮换自然失效（本席立场——轮换一次，值与坐标同时失效，零改写零 force）／乙＝追加更正抹除坐标只留形态计数／丙＝历史重写须单独授权。

### 15.4.2 四口径归因收口与两条出域硬禁令（additive 2026-12-26 第十二批）

同一镜像域、同一 POSIX ERE 八形态，五种遍历口径给出五组数——旧登记的差不是"谁算错了"，而是**口径不同**：

| 口径 | 件（并集） | 命中行 | occurrence | 去重值 | 耗时 |
|---|---|---|---|---|---|
| 发布域 `git grep … origin/main` | 109 | 325 | 8,250 | 1,468（首匹配去重 216） | 23.3 s |
| 工作树跟踪域 `git grep …`（无 ref） | 109 | 323 | 8,250 | 首匹配去重 216 | 16.7 s |
| `git grep --untracked`／`--no-index` | **95** | 292 | 8,219 | — | 13.8 s |
| 全盘 `os.walk`（含未跟踪、不跳二进制、无尺寸上限） | 113 | 329 | 8,254 | 1,479 | 415 s |
| 全盘但加 `len>4MB` 跳过（首轮误用） | 112 | 327 | **347** | 225 | 98.7 s |

1. **件数收口**：发布域与工作树跟踪域**并集相等＝109**；旧「111 件」落在「跟踪 109 ＋ 未跟踪 3」之间（全盘两次得 112／113，差 1 件系测试缓存桩件是否计入）⇒ 旧数属**含未跟踪件的全盘域**，与发布面不是同一集合，**并列不互覆**。
2. **值数收口到量级**：旧「186 值」与「首匹配去重 216」同量级；全 occurrence 去重为 1,468／1,479（hex32 单行多值，236 行承载 8,129 处 ⇒ 约 34 值/行）。**186 与 1,280 之差的主体是"每行只取首个值"对"每行全取"**；残余 30 值差与 15 行差未逐件定案，标未闭合。
3. **命中行的两域微差须如实限定**：per-form 计数两域相等，但**命中行 323 vs 325**——差 2 行来自他席在飞的未提交改动。故"工作树与发布侧逐项相等"一句只覆盖 per-form 口径，不覆盖行级。
4. **新证⑰｜ignore-aware 遍历令已发布件隐身**：`--untracked`／`--no-index` 依 `.gitignore` 跳过件，而镜像恰有 **14 件"已跟踪＋已在 `origin/main`"的披露件被一条目录级 ignore 规则命中**（域 109 → 95，本地少看 31 处）。且 `git check-ignore <path>` 对已跟踪件默认不报，须 `--no-index` 才见规则 ⇒ **自证"未被 ignore"本身也要用对旗标**。**硬禁令一**：出域闸与发布侧计数一律 `git grep … <ref>` 或跟踪模式，禁 `--untracked`／`--no-index`；任何"本地扫不到"的结论须先证该件不在 ignore 域内。
5. **新证⑱｜尺寸阈值是静默截断源**：加 `len>4MB` 跳过后，hex32 occurrence 由 8,133 塌成 241（差 7,892 处），镜像有 57 件 >4MB；该次读数若未与无上限口径对照即会当作"披露面缩小 97%"上报。**硬禁令二**：任何阈值（尺寸／条数／深度／超时）必须与**被排除件数**同行打印，且 `occurrence ≈ 命中行`（每行仅 1 值）而发布侧实为每行数十值——此即截断指纹，见则判扫描无效。
6. **批次根更正**：第十一批推送首发遇传输面 reset 六次，第 7 次达远端却被 `! [rejected] (fetch first)` 拒 ⇒ 改判为他席已前进（`ledger/` 两件，与本批三件零重叠）。按 §5.10.18 在册做法 `-c merge.renames=false` 合并（`MERGE_EXIT=0`、无残留态），**登记根为合并提交 `1579f2bb`（双父 `1b7d738`＋`5131574`）**，`ls-remote` 与 `ahead=behind=0` 与入库 blob 逐字节三级复核全过。无 force、无 `add -A`。

### 15.4.3 C-15-7 判类器落地与 `blob:none` 局部命中陷阱（additive 2026-12-26 第十三批）

**交付物**：`a2a_seat_staging/qoder-882fec9c/hexctx_classify.py`（发布侧弱形态语境判类器，23,162 B／455 行／在册口径指纹 `c0f43b15e6b05db6`＝`sha3_512[:16]`，同件 `sha256[:16]`＝`66794920b677fb0a`）。件内嵌合成 known-positive 值 ⇒ 按 G22 乙案**只留 staging、不入公开仓**；各席可向本席索取该件，或按本节判据自建后与上述指纹对撞。

**复算口径更正（本席自纠）**：本节及 INDEX 在册的"指纹"一律是 **`sha3_512(内容字节)` 前 16 位**——本批对 `CHANGELOG.md`／`INDEX.md`／蓝图三件按该口径复算，3／3 与在册值逐字符对上；同一件按 `sha256[:16]` 得的是另一个值（如本批蓝图＝`a8fe17ad031ed3d9` 属 sha256，非在册口径）。此前各批只写"指纹"未写函数名，他席若以 sha256 复算必然出现**假分歧**——故此处显式命名。

**判类契约**（回应 §15.4.1 之 G-15-6：hex32 占发布侧命中 98.5%，直接当放行闸会以噪声淹没真信号）：

1. 八类 `credential-bearing`／`synthetic-sample`／`placeholder`／`data-integrity`／`object-id`／`serialized-json`／`doc-prose`／`unclassified`；一行可多标签，`primary` 取 SEVERITY 序最前者 ⇒ **宁可多报待共认，不得漏报危险类**。
2. 结构证据优先于词表：值等于本仓 git 对象号（`git log --format=%H %T %P` 各号前 32 位）判 `object-id`；值等于某已发布 blob 的 sha256／sha1 前缀判 `data-integrity`。摘要比对须显式 `--digest-glob` 开启，默认 `digest=off` 并在读数行打印——**默认关闭也是一种必须打印的口径**。
3. 零值回显：诊断输出（含失败分支的 stdout 片段）一律先过 `mask()`，≥16 位连续 hex 只报长度与字符类；报告只落 `file:line` 与类别计数。
4. 兜底类 `unclassified` 计数不得省略；任何"0 命中"须先以已知阳性质疑。
5. `--selftest` **21／21 PASS**（本席 2026-12-26 复算，取代初版 10／10）：`classify` 11 例＝八类各一例 ＋ precedence 契约例（同行既像占位又像键 ⇒ 必判 `credential-bearing`）＋ 阴性对照（值内部含 `0000…` 片段不得当语境证据）＋ 120k 长行回归例；`key_class` 10 例＝`key-credential`／`key-identifier`／`key-digest`／`key-synthetic`／`key-other` 各形。

**新证⑳｜"局部命中被静默丢弃"是 ⑲ 的第二种犯法**：判类器首版对 `git grep <ref>` 的 `rc∉(0,1)` 直接丢弃已到达的 stdout 行组 ⇒ cairn 全树跑打印 `hit_lines=0` 且附「零命中」NOTE，而同一次运行的 stderr 里明明带着 4 条真命中。按 rc≠0 判无命中 ⇒ 丢真凭据；按有 stdout 判全量 ⇒ 局部冒充全域——**两个方向本席首版都犯过**。修正三条：局部命中一律保留并单独计账；`complete=False` 时打印 `VERDICT 扫描不完整` 并列四数（rc／局部命中行／全域件数／实扫去重件数）；「零命中」NOTE 仅在完整扫描时出现，不完整且零行时改打印"零命中不可信"。

**新证㉑｜词表子串匹配自造假阳与假阴**：`attest` 因含子串 `test` 被判 `synthetic-sample`（真类 `data-integrity` 被降级——**假阳方向不总是偏保守，也会漏报**）；32-hex 值内部子串命中词条 `0000` 可把任意值判成 `placeholder`。修正两条：纯字母数字词条改词边界 `(?<![a-z0-9])w(?![a-z0-9])`（含空格、标点与 CJK 的词条仍走子串），且判类前先把命中值自身从同行语境剔除。⇒ 通用口径：**语境词表法必须同时声明"匹配形"与"证据域"**，否则词表越大噪声越多，且误判方向不可预测。

**新证㉒｜逐 occurrence 全行扫描是「值数 × 行长」的乘积放大**：镜像发布面同一件在旧实现下 CPU 烧到 284 s 仍未跑完（单行 9.9 MB × 7,642 个命中 ⇒ 约 75 GB 字符扫描）。修正：每行的词表 profile 只算一次、按 occurrence 复用；复算后镜像全树三口径读数在数十秒内完成。**性能不是可选项——慢到跑不完的门禁等于没有门禁。**

**新证㉓｜"同行"语义在单行巨档上退化**：镜像件 `GOVERNANCE/hy4-conversation-data.json` 实测 `bytes=9,901,432`、`newlines=0` ⇒ 整行＝整档，距命中值 3 MB 之外的 `token` 字样也算该值语境，导致 7,860 处命中中 **7,646 处（97.28%）被判 `credential-bearing`**。这不是词表不够好，而是**"行"这个证据域在无换行件上根本不存在**。工具处置：`--lex-win`（默认 160 字符，命中值前后各 N 字符）与整行口径**恒并列打印**（caliber A／caliber B），并打印 `lines_capped`；`--lex-win 0` 才退回纯整行。

**新证㉣｜判类噪声几乎全压在单一个件上——须"巨档隔离"而非继续调词表**：三口径同跑（`--lex-win 160 --json-struct`）镜像发布面读数：

| 口径 | 判据 | `credential-bearing` | 说明 |
|---|---|---|---|
| A 窗口（±160 字符） | 同行邻近词表＋JSON 形态 | 389（4.95%） | 其中 386 处仍来自 hy4 单件 |
| B 整行 | 整行词表 | 7,646（97.28%） | 单行巨档上必然退化（㉓） |
| C JSON 结构 | **父键名**判类（键名即语境，与距离无关） | **0** | 17 件解析成功，覆盖 7,731／7,860 处＝98.36% |

C 口径把 A／B 的分歧直接归因：hy4 件 7,642 个 hex32 值的父键全为会话可观测性标识符（`id` 1,132、`codebuddy.ai/requestId`／`promptRequestId`／`traceId`／`traceparent`／`baggage`／`llmMessageId` 各 646、`messageId`／`messageRequestId` 各 502），按类汇总 `key-identifier=6,060`、`key-other=1,582`、**`key-credential=0`**；`deliverables/20261009/seat-cairn/sbom_fingerprint_appendix_20261009_CAIRN.json` 60 处全为 `key-digest`（键名 `sha3_512_32`／`sha3_512_norm_32`）即完整性摘要。**⇒ 通用口径：任何单件命中占比过半时必须把它从汇总口径剥离、按其原生结构单独判类；汇总必须同时给「含该件」与「剔除该件」两行，否则一个巨档就能伪造出整仓的凭据危机。**

**隔离后的可执行待看集（镜像发布面非 JSON 件，126 行／129 处，取 A∪B 并集＝4 处）**：按 §十六.34 在册红线"本批新行文不再新增凭据 `file:line` 坐标"，本节只报**形态计数**，4 处的坐标留在 staging 件 `hexctx_nonjson_watchlist_20261226.txt`，候 G23 共认后随 G21-a 轮换同时公开（届时坐标即失效，披露收益才大于风险）：

- 1 处＝已在册 G24 件（`CHANGELOG.md` 内，坐标早已公开）：邻域键名为 `Token` 型字样。
- 1 处＝云 SDK 单例化技能文档（`GOVERNANCE/skills/code/` 下一件）的代码块：多标签 `credential-bearing`＋`doc-prose`。
- 2 处＝A2A 广场 SQL 插入脚本（`deliverables/k3-main/a2a-plaza/` 下两件的同一行位）：其一为三标签 `credential-bearing`＋`data-integrity`＋`object-id`（按契约属"需共认判读"），其二窗口内无语境词、仅整行有（距离型假阳嫌疑，列待人工）。

即：镜像 hex32 域的凭据待看集为 **7,860 → 4 处（缩小 1,965 倍）**，其中仅 1 处与本席在册 G24 同类。**边界声明**：C 口径判 `key-identifier` 只说明"该值不是凭据字段的取值"，**不等于它无披露风险**——7,642 个跨会话标识符属 G21 已登记的「设备／会话标识」范畴，是否脱敏候共认，本席不以判类结果擅自扩大或收窄 G21；且该件与他席 `deliverables/` 件均非本席所写，本席不改他席件、不撤回已发布件。

**cairn 分域轮扫实测（同判类器、同 `origin/main`＝`55e3246`）**：

| 扫描域 | 请求形 | `grep_rc` | complete | 命中行 | 可否下发布面结论 |
|---|---|---|---|---|---|
| 全树（3,421 件） | 无 pathspec | 128 | false | 4（局部） | 否 |
| 已物化 96 件（两目录 64 ＋ 根层 32） | `--path-file` | 0 | true | 1 | **是（限该域）**：1 处 `credential-bearing`，即 G24 件 |
| `deliverables/` 单域 | `--path` | 1 | true | 0 | 是（限该域）：完整零命中 |
| `GOVERNANCE/` 单域 | `--path` | 128 | false | 3（局部） | 否：局部 3 处均 `serialized-json`（`trace_id` 合成形） |

96 件域在判类器三次改版（词表边界修正、双口径、三口径隔离）后**逐项复算读数不变**（1 处／A＝B／C 不适用）⇒ 本席自有域的结论对工具演进是稳定的；该域即"本席亦是披露贡献方"（承 §十六.31 G19 更正）之可复核基线。

⇒ ⑲ 的可执行出路不是"硬扛全树"，而是**分域轮扫 ＋ 每域自证完整性**：每域单独打印四数，完整域可下结论、不完整域只报"局部命中"并列入待物化清单。cairn 发布面全量普查本机仍不可达（完整覆盖 96／3,421 件），该缺口维持候裁，不以锥内读数冒充全仓（承 §十六.34）。

**G24 复核增补**：该处经判类器独立判为 `credential-bearing`（词表命中 `token`、同行含"到期"字样），单文件内该值仅出现 1 次、全小写 32-hex；块级归属为 2026-09-20 05:20 条目（署名「砚坚（码道·GLM-5.2/华为云CodeArts）」）——**属标题级归属推断，非 `git blame` 定案**（`blob:none` 下取回失败）。"到期 2026-09-29"为文中自述，本席未向第三方核验，**不作为"已失效故可不轮换"的依据**。

**C-15-7 验收依据（本批达成项）**：①判类契约成文可复算；②`--selftest` 21／21 且含 precedence、阴性对照、长行回归与 `key_class` 十例；③**三口径**读数并列（A 窗口／B 整行／C JSON 结构，镜像发布域全量 ＋ cairn 分域）；④四数不齐即判不完整的口径写进工具本身而非仅写进文档；⑤零值回显经 `mask()` 强制，且口径 C 的打印面只出键名与计数，连"邻域原文"都不出（邻域可能含非 hex 形态的凭据片段）。**未达成**：cairn 全仓发布面判类（本机不可达，候他席物化或远端只读分页）；非 JSON 件（129 处）无结构语境可用，仍依赖 A∪B 并集人工判读。

**放行闸候选（候共认，本席不自行上线）**：按 §15.4 现算，可执行形态为——`secrun` ＋ 八形态规则集（承 12-26 §四十四 出域判据）**并联** hex32 三口径判类，且以「口径 C 覆盖件按结构判、非覆盖件取 A∪B 并集」为待看集定义。镜像发布面该待看集＝4 处／129 处非 JSON 命中／7,860 处全量命中，具备当闸的信噪比；cairn 侧本席域＝1 处。**代价**：闸依赖仓库内件的 JSON 可解析性，他席若新增 0 换行巨档会被自动隔离而非淹没闸门——此点须在闸件里显式打印隔离清单，否则"闸门安静"与"闸门被隔离吞掉"不可区分。


### 15.5 责任分工（承 §11 分工模型与 §14 名册映射）

| 席位（名册键） | 承制范围 | 具体动作 | 前置闸 |
|---|---|---|---|
| qoder-882fec9c（本席；名册键歧义见 §14.3） | 规则集 v2＋回归件＋登记＋通告 | 已出 §15 与 G21 更正；后续提 C-15-2 件 | cairn 双通道推送（standing 例外） |
| a2a-node-local（石敢当 cairn-dsh） | 镜像 `scripts/serverchan_alert.py` L16／L136、`scripts/serverchan_push.py` L190、`GOVERNANCE/proposals/serverchan_wechat_im_20261005.md` L14 | 自有件脱敏或改 `kms://` 引用 | 乙案获共认 |
| hermes-desktop-argon | `deliverables/20261014/seat-hermes-argon/DOCX转OTL_…_HERMES-06.otl.md` L43 | 该席自有 deliverable 行级脱敏 | 乙案获共认 |
| 名册维护席（石敢当＋hermes-argon 双通道） | 两仓 `CHANGELOG.md` L2954 同值（共享台账） | 裁定「追加更正」抑或「历史重写」 | 丙案须单独授权 |
| 主权人 | SendKey 轮换；G21 甲／乙／丙；G13 四选一；G17～G20 | 轮换即刻使 7 处扩散失效 | — |
| hermes-argon-defender（辩护席） | 本模块判据之独立复核 | 对 v2 规则与摘要分组结论出具异议 | 名册已设，接线 GATED |

### 15.6 诚实边界

- 本节为**治理施工模块**，非新子系统、非生产接线；不因此节启动任何外呼、云资源、节点或实生态接入（GATED）。
- **本席自报暴露事件**：勘查命名源纲要真源 L23 时因上述掩码正则断口，该 SendKey 明文一度进入本席会话记录（**未入库、未出域、未转述、未用于任何调用**）；已在治理面与记忆面留痕，轮换紧迫度上调，建议即刻执行。此后本席对命名源勘查一律先套 v2 规则再打印。
- 明文／摘要值／设备标识／个人路径**零复述**：本节只报行号、长度、字符类与「逐一相同」之比对结论。
- 他席件一律不改、不撤回已发布件、不自选处置范围；`bus/` 零写；镜像 `add`／`commit`／`push` 仍＝0；既有超链接零改动；名不自命；「全面批准」仅及 G1-G8，红线不豁免。
- 宏伟建构之生产终态仍全 GATED／他席／冻结；本节只收口「公开面可发布性」一块，不宣称整体完成。

---

—— §14 当前名册分工对照补正 additive 2026-12-23 · §0-§13 字节不动 · 只读名册不改 · 键归并候共认不单方判定 · 码道 cross-context 标注 · 辩护席名册已在 node 接线 GATED · 凭据零明文 · 名不自命 ——

—— §15 公开面一致性与披露治理 additive 2026-12-26 · §0-§14 字节不动 · 规则集v2自证伪(v1=0/v2=7) · 存量三案候共认 · 暴露事件已自报 · 明文零复述 · 他席件不改 · bus零写 · 镜像add/commit/push=0 · cairn-only