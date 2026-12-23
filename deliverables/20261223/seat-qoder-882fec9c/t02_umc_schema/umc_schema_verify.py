#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""umc_schema_verify.py —— T-02/S2 步骤①「契约转 JSON Schema」交叉核验 runner（本席 qoder-882fec9c）。

定位与红线：
- 纯标准库（json/re/hashlib 经 S2）＋只读 import 本席 S2 参考；零网络零凭据零生产钥；不改他席文件；不接线生产。
- 不引入第三方 JSON Schema 引擎（零三方依赖红线）：内置最小子集求值器，仅覆盖本 schema 所用关键字
  （type/required/properties/const/enum/pattern/additionalProperties），非通用引擎。
- 诚实边界：JSON Schema 是声明式结构契约，无法重算 sha3_512 验 msg_hash 正确性（K5）。
  故 schema 与 S2 validate 在 tampered_hash（128hex 结构合法但哈希错）上必然分歧——
  schema 接受 / S2 拒。此分歧是预期边界（证 K5 须计算性校验器补全），非 parity 失败。
- 名不自命：SELF_REPORTED_PENDING_CO_RECOGNITION 候责任席采纳共认。
"""
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
S2 = os.path.abspath(os.path.join(HERE, "..", "s2_umc_validator"))
sys.path.insert(0, S2)
import umc_validator as ref  # 本席 S2 Py 参考（契约常量 + validate）
from umc_validator_verify import build_fixtures  # 复用 S2 同一夹具（DRY，确保比对基准一致）

SCHEMA_PATH = os.path.join(HERE, "umc_v0.1.schema.json")


def sv(inst, sch):
    """最小 JSON Schema 子集求值器：返回错误列表（空=接受）。仅覆盖本 schema 所用关键字。"""
    errs = []
    t = sch.get("type")
    if t == "object":
        if not isinstance(inst, dict):
            return ["type:object"]
        for r in sch.get("required", []):
            if r not in inst:
                errs.append("required:" + r)
        props = sch.get("properties", {})
        addl = sch.get("additionalProperties", True)
        for k in inst:
            if k in props:
                errs += [k + ":" + e for e in sv(inst[k], props[k])]
            elif addl is False:
                errs.append("additionalProperty:" + k)
        return errs
    if t == "string":
        if not isinstance(inst, str):
            return ["type:string"]
        if "const" in sch and inst != sch["const"]:
            errs.append("const")
        if "enum" in sch and inst not in sch["enum"]:
            errs.append("enum")
        if "pattern" in sch and re.fullmatch(sch["pattern"], inst) is None:
            errs.append("pattern")
        return errs
    if "const" in sch and inst != sch["const"]:
        errs.append("const")
    if "enum" in sch and inst not in sch["enum"]:
        errs.append("enum")
    return errs


def schema_ok(inst, schema):
    return len(sv(inst, schema)) == 0


def run():
    schema = json.load(open(SCHEMA_PATH, encoding="utf-8"))
    fx = build_fixtures()
    checks = {}
    detail = {}

    # 1) schema 良构
    checks["schema_wellformed"] = (
        schema.get("$schema") == "https://json-schema.org/draft/2020-12/schema"
        and schema.get("type") == "object"
        and isinstance(schema.get("properties"), dict)
    )
    detail["schema_id"] = schema.get("$id")

    # 2) 结构 parity：schema 约束 == S2 契约常量
    props = schema["properties"]
    checks["parity_required_9keys"] = set(schema["required"]) == set(ref.REQUIRED_KEYS)
    checks["parity_kind_enum"] = props["kind"]["enum"] == list(ref.KINDS)
    checks["parity_version_const"] = props["umc"]["const"] == ref.UMC_VERSION
    checks["parity_hash_pattern_128hex"] = (
        props["msg_hash"]["pattern"] == "^[0-9a-f]{128}$" and ref.HASH_LEN == 128
    )
    checks["parity_content_fields_string"] = all(
        props[f]["type"] == "string" for f in ref.CONTENT_FIELDS
    )
    detail["required"] = schema["required"]
    detail["kind_enum"] = props["kind"]["enum"]

    # 3) valid 夹具：schema 接受 ∧ S2 接受
    valid = [c for c in fx["cases"] if c["expect_ok"]]
    v_ok = all(schema_ok(c["msg"], schema) and ref.validate(c["msg"])[0] for c in valid)
    checks["valid_both_accept"] = v_ok
    detail["valid_count"] = len(valid)

    # 4) 结构性 invalid 夹具（除 tampered_hash）：schema 拒 ∧ S2 拒
    inv = [c for c in fx["cases"] if not c["expect_ok"] and c["id"] != "tampered_hash"]
    i_ok = all(not schema_ok(c["msg"], schema) and not ref.validate(c["msg"])[0] for c in inv)
    checks["invalid_structural_both_reject"] = i_ok
    detail["invalid_structural_count"] = len(inv)
    detail["invalid_ids"] = [c["id"] for c in inv]

    # 5) tampered_hash 预期分歧：schema 接受（结构合法）∧ S2 拒（哈希错）——证 K5 须计算性校验
    tam = next(c for c in fx["cases"] if c["id"] == "tampered_hash")
    tam_schema = schema_ok(tam["msg"], schema)
    tam_s2 = ref.validate(tam["msg"])[0]
    checks["tampered_hash_divergence_expected"] = (tam_schema is True and tam_s2 is False)
    detail["tampered_hash"] = {"schema_accept": tam_schema, "s2_accept": tam_s2,
                               "s2_reasons": ref.validate(tam["msg"])[1],
                               "boundary": "JSON Schema 结构契约不验哈希正确性；K5 须 S2 validate 重算比对补全"}

    # 6) M2 洪峰 + 7 天回放：schema 接受 ∧ S2 接受（全量）
    flood_replay = fx["m2_flood"] + fx["replay"]
    fr_ok = all(schema_ok(m, schema) and ref.validate(m)[0] for m in flood_replay)
    checks["flood_replay_both_accept"] = fr_ok
    detail["flood_replay_count"] = len(flood_replay)

    # 7) reply_to 可选链指针：schema 接受（additionalProperties=false 但 reply_to 已定义）
    parent = ref.build_msg_ref("biz", "父样本", "done", "d", "", "n", "qoder-882fec9c")
    child = ref.build_msg_ref("biz", "回执样本", "done", "成链", "", "父链", "qoder-882fec9c")
    child["reply_to"] = parent["msg_hash"]
    checks["reply_to_allowed"] = schema_ok(child, schema) and ref.validate(child)[0]

    # 8) 未知键拒（additionalProperties=false 强制）
    unknown = dict(parent); unknown["evil_extra"] = "x"
    checks["unknown_key_rejected"] = not schema_ok(unknown, schema)

    scored = [v for v in checks.values() if v is not None]
    all_pass = bool(scored) and all(scored)
    evidence = {
        "schema": "umc-schema-crosscheck-evidence/1",
        "seat": "qoder-882fec9c",
        "status": "SELF_REPORTED_PENDING_CO_RECOGNITION",
        "artifact": "umc_v0.1.schema.json",
        "all_pass": all_pass,
        "checks": checks,
        "detail": detail,
        "honest_boundary": "JSON Schema 声明式结构契约（键/类型/枚举/常量/128hex 形状）；msg_hash 重算比对（K5）属计算性校验超出 schema 能力，须 S2 validate 补全。tampered_hash 分歧为预期边界非 parity 失败。最小子集求值器仅覆盖本 schema 关键字，非通用引擎，零三方依赖。",
        "red_lines": "零网络/零凭据/零生产钥；只读 import 本席 S2 参考；不改他席文件；不接线生产；名不自命",
    }
    out = os.path.join(HERE, "umc_schema_evidence.json")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        json.dump(evidence, f, ensure_ascii=False, indent=2)

    print("=== T-02/S2 步骤① UMC v0.1 JSON Schema 交叉核验 ===")
    for k, v in checks.items():
        print("  %-32s %s" % (k, "PASS" if v is True else "FAIL"))
    print("all_pass =", all_pass)
    print("tampered_hash 预期分歧: schema_accept =", tam_schema, "/ s2_accept =", tam_s2,
          "(K5 须计算性校验器)")
    print("evidence ->", out)
    return 0 if all_pass else 1


if __name__ == "__main__":
    sys.exit(run())