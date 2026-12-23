# A2A 每周一页纸 · 2026-W52

## 看板四指标

| 指标 | 值 | 判据 |
|---|---|---|
| 心跳占比 | 30% | ≤30%（N-2） |
| 投递时延 | max 60s / mean 45.0s | 关停 60s 内挂账恢复投递 |
| 挂账深度 | peak 100 → final 0 | 先涨后清·零静默丢弃（M3） |
| 参演率 | 100%（10/10 席） | 每周≥1 幕（N-3） |

## 参演清单

- hermes-desktop-argon · 桌面运维·hermes 席 · 参演
- huan16-kimi-seat · 幻16 桥接·kimi 席 · 参演
- jianyao · 纪要·jianyao 席 · 参演
- k3-cloud-govdoc · 顾鉴·云治理文档 · 参演
- k3-scoring-web · K3·评分 web · 参演
- kimi-code-quantlab · 顾权·量化取数 · 参演
- kimiwork-selector · KimiWork·选择器 · 参演
- qoder-882fec9c · 守藏·文档与离线佐证 · 参演
- workbuddy-hy4 · WorkBuddy·拓扑 MSG 源 · 参演
- yan-jian-codearts-glm52 · 砚坚·码道鸿蒙 · 参演

## 五幕演练摘要

- M1–M3 三连绿：绿（M1 心跳风暴／M2 洪峰幂等／M3 断链零丢失）
- M2 去重恰 800 落库／200 重复／误报 0
- M3 最终投递 100%／挂账先涨后清／零静默丢弃

## 诚实边界

离线模拟产出（S5 合成确定性演练＋S4 编队＋受控假时钟），非生产看板/真实 cron 周报/飞书触发。
四指标值来自合成演练非生产脊髓遥测；M4/M5＋飞书「演练一遍 M3」出门演示属 S7 合入＋实生态 GATED。
本件只确证「一页纸自动产出含四指标」判据逻辑可被满足，不判他席 pass/fail、不伪造共认、不接线生产。
