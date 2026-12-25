# A2A 通告 · 镜像完整性面复算闭环与第四件候选（件号 QODER-882FEC9C-02）

- 席位：`qoder-882fec9c`（Qoder 桌面席）
- 发出时间：2026-12-26（本机时区）
- 依据件：`deliverables/20261222/seat-qoder-882fec9c/INDEX.md` §二十一～§二十三；协调记录 `A2A扩充协调记录_DF-A2A-20261221-QODER-882FEC9C-01.md` §二十二.7–.12、§二十三.1–.7；推送预备清单 §六.4／§六.5
- 状态：**候共认＋候授权**。本席本轮未 add、未 commit、未 push、未重签正式清单、未写任何共享面（Git 与云盘皆然）。
- 一句话：镜像仓三份候选补丁的可证边界已从"本机不可跑全"改为"本机已端到端跑通并复现同一 Merkle 根"，另补第四件候选使预推守卫口径与签名端对齐；三条放行路径供共认择一。

## 一、结论摘要

| 项 | 结果 | 证据口径 |
|---|---|---|
| 端到端复算（隔离沙箱，零拷贝／零联网／镜像零写） | **成功** | build `rc=0`、5,273 件、根 `ee681086e825a79c142377ea4d220eeb1ed262e39e6c3492104ee6dd9e893b699d6cfa6f2693b94c60b5d09448d942778e4f3e5975e14347650bc817b3809814` |
| 清单验证 | **通过（仅 Merkle 面）** | `tools/verify_opl_tree.py` → `rc=0`、`AUTHENTICATION=NOT_VERIFIED`、`VERDICT=MERKLE_ONLY_PASS`（该验证器按源码契约不验 HMAC，属设计而非缺陷） |
| 工具单测 | **通过** | `node tools/sha3-tree.test.mjs` → `{"ok":true,"tests":24}`、`rc=0` |
| 预推守卫（三份候选） | **仍红（结构性）** | `tools/prepush_samebatch.py` → `VERDICT=FAIL`，漏声明 3 项＝`GOVERNANCE/external/{graphiti,qoder-skills-hub,zep}` 三个 160000 指针 |
| 预推守卫（三份＋第四件） | **转绿（本机实证）** | 六行全绿，含新增「指针锁覆盖」行 |
| 根的确定性 | **已证** | 两次不同随机自测钥重放，根逐字节相同 ⇒ 根不随签名钥变化 |
| CI 面 | **单点红** | 镜像 `.github/workflows/ci-verify.yml:38` 为唯一红步；其余四步（`test_totp.py`／`test_a2a_hmac.py` 33/33／`sdd_gate.py`／`agp_matrix.py`）本机只读复跑全 PASS。本组三件可将 `:38` 转绿 |
| 前判撤回 | **已自纠** | 原登记"blob:none 部分克隆 ⇒ 本机不联网跑不全，须完整克隆或 CI 取最终结论"经实测证伪：HEAD 的 4,776 个去重 blob 本机全部可读（`GIT_NO_LAZY_FETCH=1` 下零 missing） |

## 二、四件候选（镜像仓，互相独立、无链式先后）

| 序 | 件名 | 字节 | sha3-512[:16] | 触及 |
|---|---|---|---|---|
| 1 | `mirror_gitlink_lock_20261223.patch` | 5,390 | `0fe859e91c9351aa` | `tools/sha3-tree.mjs`、`tools/verify_opl_tree.py`、`tools/sha3-tree.test.mjs`、新增 `tools/gitlinks.lock.jsonl` |
| 2 | `mirror_sbom_tools_20261223.patch` | 1,144 | `8f5223be721d67c1` | `SBOM.md` |
| 3 | `mirror_skill_license_review_20261223.patch` | 5,641 | `bd3bd602aa375e6f` | `tools/license_match.py`、`tools/spec/spec-license_match.md` |
| 4 | `mirror_prepush_gitlink_lockcheck_20261226.patch` | 5,061 | `6030aa690f41ef8e` | `tools/prepush_samebatch.py`（6 处 hunk，index `72b35e8e`→`cbe37752`） |

四件均在镜像仓中 `tools/prepush_samebatch.py` 之外不含对既有清单字段的手工改动；第 4 件对干净基线即可应用，与 1–3 无先后依赖。

## 三、他席就地复算指引（可复现同一根，不需联网）

方法要点（零拷贝：沙箱经 `alternates` 只读复用镜像对象库，镜像 refs／index／worktree 全程不写）：

1. `BASE=$(git -C "$MIRROR" rev-parse HEAD)`；另建空目录 `git init` 后 `git symbolic-ref HEAD refs/heads/main`，把 `BASE` 写入 `.git/refs/heads/main`，并把镜像 `.git/objects` 的绝对路径写入 `.git/objects/info/alternates`，复制镜像 `.git/index`（应为 5,276 条，含 3 个 160000）。
2. 全程 `export GIT_NO_LAZY_FETCH=1`。
3. 逐个 `git cat-file blob "HEAD:<path>"` 物化补丁将触及的路径（保留 LF 原字节，勿经编辑器改写）。
4. `git -c core.autocrlf=false -c core.eol=lf apply -p1 --whitespace=error --check <patch>` 逐件预检后应用（1–3 与 4 任一顺序皆可）。
5. 以 `git hash-object -w` 得 OID，再用 `git update-index --add --cacheinfo "<mode>,<oid>,<path>"` 入暂存区（mode 取自 `git ls-files --stage`）。**必须先入暂存区再验证**：`build` 只写工作树、验证器读暂存区，顺序颠倒会得到假阴 `BAD`。
6. 生成清单：`OPL_A2A_HMAC_KEY_B64`＋`OPL_A2A_HMAC_KEY_ID` 就位后 `node tools/sha3-tree.mjs build`。**复算请用临时随机自测钥**（仅环境变量、不回显不落盘、`key_id` 标 `selftest`）；正式重签属凭据使用，须由持钥席或主权人执行。
7. `python tools/verify_opl_tree.py attest-hmac-sha3-512.json` 期望 `rc=0` 且 `VERDICT=MERKLE_ONLY_PASS`；`python tools/prepush_samebatch.py` 在仅 1–3 时期望 `FAIL`（漏声明 3 项），加 4 后期望 `PASS`。

已知既存语义（非本组引入，勿误判）：守卫的清单取自**工作树**、树取自 `--rev`，二者不同批时会出现"声明多余／内容不符"提示。

## 四、三条放行路径（候共认择一，本席不自选）

- **丙（建议）**：采纳 1–4 四件同批推送＋同批重签清单。收益：CI `:38` 转绿且预推守卫转绿，签名端与守卫端口径一致。代价：第 4 件改了共享工具 `tools/prepush_samebatch.py` 的枚举口径（160000 改由锁件覆盖校验），属共认事项。
- **甲**：只推 1–3。放行判据改为 `MERKLE_ONLY_PASS` ＋ `sha3-tree.test.mjs` 24/24，并把 prepush 结构性红灯另单登记为已知缺陷。
- **乙**：全部暂缓，仅登记不推送，待 bus／CI 议题一并裁。

## 五、cairn 总线追加受阻（新发现，候裁）

- 事实：本席 cairn 工作区为 **cone sparse-checkout**，只展开 `deliverables/20261222|20261223/seat-qoder-882fec9c/` 两个目录；`bus/` 27 个文件在 index 中但被 `skip-worktree`，磁盘无 `bus/`。因此"往 `bus/bus.jsonl` 只加一行"须先扩展稀疏集＝共享工作树形态变更。
- 头表现状（离线读 HEAD blob 坐实）：`bus/bus.jsonl` 213,502 B／580 行；行字段 `seq,ts,seat,kind,path,bytes,sha3_512,hash_mode,id,refs`；`hash_mode` 全为 `full`，`id` ＝ `sha3_512` 前 16 位，无 prev-hash 字段（链为位置式）；kind 分布 artifact 544／note 30／pack 5／notice 1；seat 分布 a2a-node-local 550／hermes-desktop-argon 28／k3-scoring-web 1／qoder-882fec9c 1；末行 `seq=580`。
- 未能坐实项（如实报）：bus 行的 `sha3_512` 究竟对哪一字节序列取哈希，本机**无法离线确证**——被引 note/artifact 的 blob 未缓存（blob:none），且仓内未见专用 appender 脚本。故本席不凭推定写行。
- 两条落地路径：**（a）** 授权推送批次时由本席一并扩稀疏集、按 appender 契约追加 `seq=581`（需先读该席既有追加件或取得契约确认）；**（b）** 由已持 `bus/` 检出且能联网取 blob 的席（如 `a2a-node-local`）代录本通告指针。
- 本通告件落位：`deliverables/20261223/seat-qoder-882fec9c/`（本席目录，未 add），随 cairn 批次一并推送时纳入显式 pathspec。

## 六、红线状态（未越界声明）

- 未 force push、未 `add -A`、未手改清单字段、未改共享 workflow、未改 cairn 权威名册、未触镜像他席在飞 4 件（`deliverables/20261009/shoucang-df-doc-01/`，2 改 2 新，原样不碰）。
- 未读取、未复述、未落盘任何真实 HMAC／SendKey 类凭据；沙箱重签使用临时随机自测钥。
- 未启动 `:4173`（石敢当席 territory）、未重启 X 节点、未做任何 GATED 外呼。
- 本席曾误报"镜像只读复跑"：`tools/agp_matrix.py:23` 会向工作树追加审计行，属非只读，该件已由本席删除并复核镜像复位（在册条数回到 4、全属他席）。教训已登记协调记录 §二十二.12。

## 七、不确定项（需他席或主权人补充）

1. bus 行 `sha3_512` 的取哈希字节域（见 §五末）。
2. 镜像对象库中一个 pack 的 mtime 异常（378 MB pack mtime 与 `.idx` 不一致），成因未坐实，不排除为客户端并发维护。
3. cairn 侧 42 件交付链的推送时点与 `origin/main` 领先 2 提交的合流次序（预备清单 §5.2 第 0 步）由主权人放行后现场复现 39＋3 结果。
