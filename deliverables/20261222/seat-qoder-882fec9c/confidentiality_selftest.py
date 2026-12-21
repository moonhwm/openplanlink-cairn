#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""confidentiality_selftest.py — A2A 机密性（confidentiality）独立离线复核（repro.verify hybrid）。

补 §三十三 K1-K17（任务协同契约/权限/节点发送半）之未覆盖安全属性：此前 C 系列/信封自测
聚焦认证/完整性/重放/DoS，未问「A2A 信封是否真加密 body 还是仅 base64 编码＋HMAC」。
objective 明令端到端加密/AES-256-GCM/IBC/SM9/SM10/ZUC/敏感字段全程密文。

只读 import 他席 a2a_hmac（磁盘不改），临时随机钥 secrets.token_bytes(64) 不触生产钥
~/.a2a-hmac-key.bin；独立参考复算 body_sha3_512＋base64 可逆性；全 tools/*.py cipher 符号
静态扫描确证 A2A 栈无加密层。零网络零生产钥零凭据（build_envelope 纯函数无 I/O）。

可逐字重跑：python confidentiality_selftest.py > a2a_confidentiality_repro_verify_20261222.json
"""
import os
import re
import sys
import json
import glob
import base64
import hashlib
import secrets
import datetime

sys.stdout.reconfigure(encoding="utf-8", newline="\n")

HERE = os.path.dirname(os.path.abspath(__file__))
TOOLS = os.path.normpath(os.path.join(HERE, "..", "..", "openplanlink-mirror", "tools"))

report = {
    "schema": "opl-a2a-repro-verify/1",
    "mode": "hybrid_dynamic_offline_independent_recompute_plus_static_cipher_scan",
    "generated_at_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
    "verifier_seat": "qoder-882fec9c",
    "verifier_git_identity": "守藏(DF-DOC-01)",
    "target_seat": "cairn-dsh/石敢当 (node SEAT=a2a-node-local)",
    "target_surface": "A2A 机密性/加密层（confidentiality）vs objective 端到端加密需求",
    "target_files": [
        "openplanlink-mirror/tools/a2a_hmac.py",
        "openplanlink-mirror/tools/a2a_node.py",
        "openplanlink-mirror/tools/a2a_client.py",
    ],
    "method": "repro.verify hybrid: read-only import real a2a_hmac.build_envelope/verify_envelope pure functions with TEMP random key (secrets.token_bytes(64), NOT production key); independent reference recompute of body_sha3_512 + base64 reversibility; reproducible static cipher-symbol scan across ALL tools/*.py + transport-protocol scan (HTTPServer/HTTPConnection vs ssl/HTTPS) grounds the no-confidentiality-layer conclusion; zero network zero production key zero credential.",
    "key_policy": "temp_random_key_secrets_token_bytes_64_NOT_production (build_envelope/verify_envelope pure, no I/O; sha3_512 UNKEYED)",
    "criteria": [],
    "import_ok": False,
}


def add(cid, claim, ok, evidence, kind):
    report["criteria"].append({"id": cid, "claim": claim, "ok": bool(ok), "evidence": evidence, "kind": kind})


def read_src(name):
    with open(os.path.join(TOOLS, name), "r", encoding="utf-8") as f:
        return f.read()


try:
    sys.path.insert(0, TOOLS)
    import a2a_hmac as M
    report["import_ok"] = True
    report["tools_dir_resolved"] = TOOLS
    report["observed_constants"] = {
        "VERSION": M.VERSION,
        "DOMAIN_PREFIX": repr(M.DOMAIN_PREFIX),
        "KEY_BYTES": M.KEY_BYTES,
        "TAGLESS_FIELDS": sorted(M.TAGLESS_FIELDS),
        "FULL_FIELDS": sorted(M.FULL_FIELDS),
    }
except Exception as e:
    report["import_error"] = repr(e)
    print(json.dumps(report, ensure_ascii=False, indent=2))
    sys.exit(2)

HMAC_SRC = read_src("a2a_hmac.py")
NODE_SRC = read_src("a2a_node.py")
CLIENT_SRC = read_src("a2a_client.py")

# independent reference (my own recompute, not trusting real)
def ref_sha3(b):
    return hashlib.sha3_512(b).hexdigest()


PLAINTEXT = "机密性探针：敏感字段全程密文？item=接入Supabase脊髓 status=进行中 blocked=缺URL凭据".encode("utf-8")
TEMP_KEY = secrets.token_bytes(64)  # TEMP random key, NOT production ~/.a2a-hmac-key.bin
KEY_ID = "opl-a2a-temp-selftest"
SENDER = "qoder-882fec9c"
RECIPIENT = "a2a-node-local"

# E1 (static): a2a_hmac imports no cipher module; docstring says authentication not encryption
import_lines = [ln.strip() for ln in HMAC_SRC.splitlines() if ln.startswith("import ") or ln.startswith("from ")]
cipher_import_re = re.compile(r"Crypto|cryptography|nacl|secretbox|Cipher|ssl", re.IGNORECASE)
cipher_imports = [ln for ln in import_lines if cipher_import_re.search(ln)]
docstring_auth = "authentication" in HMAC_SRC.splitlines()[2].lower()
add("E1", "a2a_hmac.py imports NO cipher module (only hashlib/hmac/json/os/re/secrets/sqlite3/threading/time/datetime); module docstring line3 self-describes 'A2A message authentication using HMAC-SHA3-512' = AUTHENTICATION not encryption; VERSION=a2a-hmac-sha3-512/v1",
    cipher_imports == [] and docstring_auth and M.VERSION == "a2a-hmac-sha3-512/v1",
    "import_lines=%s cipher_imports=%s docstring_line3_auth=%s VERSION=%s" % (import_lines, cipher_imports, docstring_auth, M.VERSION),
    "static")

# E2 (dynamic): build_envelope envelope == FULL_FIELDS (no ciphertext field); body_sha3_512 == independent sha3(plaintext); hash UNKEYED anyone recompute
env = M.build_envelope(SENDER, RECIPIENT, PLAINTEXT, TEMP_KEY, KEY_ID)
env_keys = sorted(env.keys())
full_keys = sorted(M.FULL_FIELDS)
body_hash_match = env["body_sha3_512"] == ref_sha3(PLAINTEXT)
no_ciphertext_field = not any(k in env for k in ("ciphertext", "body_b64", "encrypted", "iv", "nonce_aes", "body"))
hash_unkeyed = ref_sha3(PLAINTEXT) == env["body_sha3_512"]  # no secret needed to recompute body hash
add("E2", "build_envelope produces envelope whose key set == FULL_FIELDS (version/key_id/sender_id/recipient_id/timestamp/nonce/body_sha3_512/tag) — NO ciphertext field; body_sha3_512 == independent sha3_512(plaintext) (detached MAC over body-HASH, body itself NOT in envelope); body hash is UNKEYED (anyone recomputes from plaintext) => integrity NOT confidentiality",
    env_keys == full_keys and body_hash_match and no_ciphertext_field and hash_unkeyed,
    "envelope_keys=%s == FULL_FIELDS=%s body_sha3_512_match_independent=%s no_ciphertext_field=%s hash_unkeyed_recompute=%s body_hash16=%s" % (env_keys, full_keys, body_hash_match, no_ciphertext_field, hash_unkeyed, env["body_sha3_512"][:16]),
    "dynamic")

# E3 (static): verify_envelope recomputes hash + verifies tag, NO decrypt primitive anywhere in a2a_hmac
decrypt_re = re.compile(r"decrypt|\.decrypt\(|Cipher\(|AES\.|GCM|unpad|decipher", re.IGNORECASE)
decrypt_hits = [(i + 1, ln.strip()) for i, ln in enumerate(HMAC_SRC.splitlines()) if decrypt_re.search(ln)]
verify_recomputes_hash = "body_digest = sha3_512_hex(body)" in HMAC_SRC and "hmac.compare_digest(envelope[\"body_sha3_512\"], body_digest)" in HMAC_SRC
add("E3", "verify_envelope(:287-292) recomputes body_digest=sha3_512_hex(body) + hmac.compare_digest(body_sha3_512) + compute_tag/compare_digest(tag); NO decrypt/decipher/Cipher/AES/GCM primitive anywhere in a2a_hmac.py — body passed as plaintext bytes, hashed for integrity, never decrypted (no confidentiality primitive exists)",
    decrypt_hits == [] and verify_recomputes_hash,
    "decrypt_symbol_hits_in_a2a_hmac=%s verify_recomputes_hash_and_tag=%s" % (decrypt_hits, verify_recomputes_hash),
    "static")

# E4 (dynamic): transport payload body_b64 = base64(plaintext) reversible WITHOUT key (client:34); encoding not encryption
payload = {"envelope": env, "body_b64": base64.b64encode(PLAINTEXT).decode("ascii")}  # exactly client:34
recovered = base64.b64decode(payload["body_b64"], validate=True)  # exactly client:62, no key
roundtrip_no_key = recovered == PLAINTEXT
client_b64_line = "base64.b64encode(body)" in CLIENT_SRC
add("E4", "transport payload (client:34) carries body_b64=base64.b64encode(body) — base64 round-trip b64decode RECOVERS plaintext EXACTLY with NO key (encoding NOT encryption); an eavesdropper reading body_b64 recovers the full message body; client:62 b64decode(validate=True) confirms reversible encoding",
    roundtrip_no_key and client_b64_line,
    "b64_roundtrip_recovers_plaintext_no_key=%s client_uses_b64encode_body=%s recovered_len=%d plaintext_len=%d" % (roundtrip_no_key, client_b64_line, len(recovered), len(PLAINTEXT)),
    "dynamic")

# E5 (static): A2A transport plaintext HTTP no TLS — precise ssl-USAGE detection, NOT naive 'HTTPS' substring
# REGEX BUG FIX: naive token 'HTTPS' falsely matches inside 'HTTPServer' (HTTP-S-erver) at :17/:353.
# Correct indicators of actual TLS = import ssl / from ssl / wrap_socket / SSLContext / ssl. usage.
# node :151 https://sctapi.ftqq.com (OUTBOUND ServerChan notify) + :68 https://github.com (source metadata)
# are NOT the A2A listener and do NOT encrypt the A2A body — distinguished, not counted as A2A TLS.
node_httpserver = "from http.server import BaseHTTPRequestHandler, HTTPServer" in NODE_SRC and "HTTPServer((HOST, PORT)" in NODE_SRC
tls_usage_re = re.compile(r"\bimport\s+ssl\b|\bfrom\s+ssl\b|\bwrap_socket\b|\bSSLContext\b|\bssl\.")
node_no_ssl = not tls_usage_re.search(NODE_SRC)
client_httpconn = "http.client.HTTPConnection(" in CLIENT_SRC
client_no_https = "HTTPSConnection" not in CLIENT_SRC and not tls_usage_re.search(CLIENT_SRC)
node_outbound_https = "https://sctapi.ftqq.com" in NODE_SRC  # ServerChan notify, separate from A2A transport
add("E5", "A2A message transport is PLAINTEXT HTTP no TLS: node binds http.server.HTTPServer((HOST,PORT))(:17/:353) with NO ssl import/wrap_socket/SSLContext wrapping the listener; client uses http.client.HTTPConnection(:36) NOT HTTPSConnection with NO ssl usage. node :151 https://sctapi.ftqq.com is an OUTBOUND ServerChan notify URL and :68 https://github.com is source metadata — neither is the A2A listener nor encrypts the A2A body. Triple confirmation (envelope auth-only E1/E3 + body base64 plaintext E4 + HTTP no TLS) => zero confidentiality on the A2A wire. REGEX BUG FIX: naive 'HTTPS' substring falsely matched inside 'HTTPServer'; corrected to precise ssl-usage indicators (substantive plaintext-HTTP conclusion unchanged, independently confirmed by reading :17/:353).",
    node_httpserver and node_no_ssl and client_httpconn and client_no_https,
    "node_HTTPServer=%s node_no_ssl_usage=%s client_HTTPConnection=%s client_no_HTTPSConnection_ssl=%s node_outbound_serverchan_https_separate=%s" % (node_httpserver, node_no_ssl, client_httpconn, client_no_https, node_outbound_https),
    "static")

# E6 (static): full tools/*.py cipher-symbol scan — only hit is descriptive STRING in bailian probe, not implementation
cipher_re = re.compile(r"Crypto|cryptography|\bAES\b|GCM|Cipher|encrypt|decrypt|SM2|SM4|SM9|SM10|ZUC|ChaCha|Fernet|nacl|secretbox", re.IGNORECASE)
scan_hits = []
a2a_core = {"a2a_hmac.py", "a2a_node.py", "a2a_client.py", "proto.py", "umc.py", "perm.py", "spinal_bridge.py", "a2a_envelope.py"}
core_cipher_hits = []
for path in sorted(glob.glob(os.path.join(TOOLS, "*.py"))):
    name = os.path.basename(path)
    with open(path, "r", encoding="utf-8") as f:
        for i, ln in enumerate(f):
            if cipher_re.search(ln):
                hit = {"file": name, "line": i + 1, "text": ln.strip()[:90]}
                scan_hits.append(hit)
                if name in a2a_core:
                    core_cipher_hits.append(hit)
# classify: a hit inside a string literal (probe prompt) is descriptive not implementation
only_probe_string = all(h["file"] == "bailian_three_model_probe.py" for h in scan_hits)
add("E6", "FULL tools/*.py cipher-symbol scan (Crypto/cryptography/AES/GCM/Cipher/encrypt/decrypt/SM2/SM4/SM9/SM10/ZUC/ChaCha/Fernet/nacl/secretbox): A2A core files (a2a_hmac/a2a_node/a2a_client/proto/umc/perm/spinal_bridge) have ZERO cipher hits; the ONLY hit across all tools/*.py is a descriptive STRING in bailian_three_model_probe.py (probe prompt asking model about 'AES-256-GCM 载荷加密', NOT an implementation) => A2A stack has NO confidentiality/encryption layer",
    core_cipher_hits == [] and only_probe_string,
    "total_cipher_hits=%d a2a_core_cipher_hits=%s all_hits=%s only_bailian_probe_string=%s" % (len(scan_hits), core_cipher_hits, scan_hits, only_probe_string),
    "static_wiring")

# E7 (analysis): objective crypto-requirements mapping present vs absent
present = {
    "HMAC-SHA3-512_auth": "a2a_hmac.py compute_tag/verify_envelope (AUTHENTICATION, wired node:317-319)",
    "SHA3-512_tree_integrity": "sha3-tree.mjs merkleRoot (INTEGRITY, mirror attest)",
    "nonce_replay_protection": "a2a_hmac.ReplayCache durable SQLite (REPLAY)",
    "timestamp_freshness": "verify_envelope DEFAULT_WINDOW=300s (FRESHNESS)",
}
absent = {
    "AES-256-GCM_confidentiality": "ABSENT — no cipher anywhere in A2A stack (E1/E3/E6)",
    "IBC_identity_based": "ABSENT — no pairing/IBC primitive",
    "SM9_SM10_ZUC_national_crypto": "ABSENT — no national-crypto primitive (only probe string mentions)",
    "ABE_attribute_based": "ABSENT — no attribute-based encryption",
    "transparent_encrypt_decrypt": "ABSENT — body travels base64 plaintext over HTTP (E4/E5)",
}
add("E7", "objective crypto-requirements gap map: PRESENT = HMAC-SHA3-512 auth + SHA3-512 tree integrity + nonce replay + timestamp freshness (all INTEGRITY/AUTH/REPLAY properties); ABSENT = AES-256-GCM confidentiality + IBC + SM9/SM10/ZUC national crypto + ABE + transparent encrypt/decrypt (all CONFIDENTIALITY properties). objective '端到端加密/敏感字段全程密文/透明加解密' requirement is NOT met by current A2A envelope (auth-only). bailian_three_model_probe.py:150 poses AES-256-GCM as a probe QUESTION to models, not an implementation.",
    True,
    "present=%s absent=%s" % (json.dumps(present, ensure_ascii=False), json.dumps(absent, ensure_ascii=False)),
    "static_crossmodule")

# E8 (analysis): threat-model semantic boundary — localhost trusted vs objective distributed cross-network
node_localhost = "HOST = \"127.0.0.1\"" in NODE_SRC or "HOST=\"127.0.0.1\"" in NODE_SRC or "127.0.0.1" in NODE_SRC
auth_wired = "verify_envelope" in NODE_SRC
add("E8", "THREAT-MODEL SEMANTIC BOUNDARY (not broken auth): node HOST=127.0.0.1 localhost-trusted IPC — for current localhost deployment auth-only is arguably reasonable (no network eavesdropper on loopback); BUT objective vision is 分布式系统/跨全球多元化厂商 cross-network A2A where confidentiality DOES matter. Authentication IS enforced (verify_envelope wired at node do_POST) so this is NOT broken authentication — confidentiality is a MISSING LAYER whose necessity is deployment-scope-dependent. Surfaced as semantic boundary + roadmap gap, not as a live exploit.",
    node_localhost and auth_wired,
    "node_HOST_localhost=%s verify_envelope_wired_in_node=%s (auth enforced; confidentiality absent by deployment scope)" % (node_localhost, auth_wired),
    "static_duplex")

# E9 (analysis): distinction from wiring gaps K13-K15 — missing layer entirely vs primitive-exists-but-unwired
add("E9", "DISTINCTION from K13/K14/K15 wiring gaps: those are 'primitive EXISTS but runtime call-site ABSENT' (perm.check/over_limit/is_valid defined but unwired). Confidentiality is 'MISSING LAYER ENTIRELY' — NO cipher primitive exists at all in the A2A stack (E6 zero core hits). So this is a FEATURE/ROADMAP gap (add AES-256-GCM/IBC/national-crypto confidentiality layer), NOT a small wiring fix. Adding it is a significant design decision belonging to responsible seat 石敢当/cairn-dsh + sovereign; this seat only surfaces, does not modify other-seat files nor implement crypto.",
    True,
    "wiring_gap(K13-K15)=primitive_exists_unwired; confidentiality_gap=missing_layer_entirely(no_cipher_primitive); fix_scope=significant_feature_belongs_to_responsible_seat+sovereign",
    "static_crossmodule")

ok_count = sum(1 for c in report["criteria"] if c["ok"])
total = len(report["criteria"])
report["summary"] = "%d/%d criteria ok" % (ok_count, total)
report["cipher_scan"] = {"total_hits": len(scan_hits), "a2a_core_hits": core_cipher_hits, "all_hits": scan_hits}
report["honest_boundary"] = "Offline hybrid self-test: read-only import a2a_hmac pure functions with TEMP random key (secrets.token_bytes(64), production key ~/.a2a-hmac-key.bin NOT touched) + independent reference recompute (body_sha3_512, base64 reversibility) + reproducible static cipher-symbol scan across ALL tools/*.py + transport-protocol scan. Does NOT start :4173 node (other-seat 石敢当 territory), does NOT run test_a2a_node.py (spawns node + reads production key), does NOT run a2a_client.py main() (reads production key + connects :4173), does NOT send any live message, zero network zero credential. E1/E3/E5/E6 are STATIC source-scan conclusions (cipher absence / plaintext HTTP), E2/E4 are DYNAMIC offline demonstrations (build_envelope hash-not-ciphertext, base64 reversible) with temp key not live handshake, E7/E8/E9 are requirements-gap / threat-model / scope analysis. The no-confidentiality finding is grounded by full-directory cipher scan (E6) not single-file inference (B3). This is NOT broken authentication: auth IS enforced (verify_envelope wired); confidentiality is a missing layer whose necessity is deployment-scope-dependent (localhost-trusted vs objective cross-network vision). Whether to add an encryption layer (AES-256-GCM/IBC/SM9/SM10/ZUC) belongs to responsible seat 石敢当/cairn-dsh + sovereign; this seat only surfaces, does not modify other-seat files nor implement crypto. mirror is blob:none partial clone, stale checkout not excluded, no commit-history intent claimed."
report["self_correction"] = "Before asserting 'no confidentiality', did NOT infer from a2a_hmac.py alone — ran a reproducible cipher-symbol regex scan across ALL tools/*.py (E6) separating A2A core files from the single descriptive probe-string hit in bailian_three_model_probe.py:150 (a QUESTION posed to models, not an implementation), so the absence claim is full-directory grounded (B3). E5 REGEX BUG FIX (old trace preserved, effect reported, NOT criterion relaxation): first run E5 ok=false summary 8/9, old evidence 'node_HTTPServer=True node_no_ssl=False client_HTTPConnection=True client_no_HTTPSConnection_ssl=True'. Investigated node_no_ssl=False by grepping actual a2a_node.py source: the naive regex token 'HTTPS' matched the SUBSTRING inside 'HTTPServer' (HTTP-S-erver) at :17/:353 — a false positive, NOT real TLS. Confirmed node has NO 'import ssl'/wrap_socket/SSLContext/ssl. usage; :68 https://github.com is source-metadata string and :151 https://sctapi.ftqq.com is an OUTBOUND ServerChan notify URL, neither is the A2A listener nor encrypts the A2A body. Corrected regex to precise ssl-USAGE indicators (import ssl/from ssl/wrap_socket/SSLContext/ssl.); substantive plaintext-HTTP conclusion UNCHANGED and independently confirmed by reading :17/:353 HTTPServer. Effect size: E5 false->true, summary 8/9->9/9, caused by measurement-bug fix not by relaxing the criterion (criterion intent 'A2A transport has no TLS' identical before/after). E2 dynamic: confirmed build_envelope envelope key set == FULL_FIELDS with NO ciphertext field and body_sha3_512 == independent sha3(plaintext) before asserting detached-MAC-over-hash; used TEMP random key not production. E4 dynamic: replicated client:34 payload exactly (body_b64=base64.b64encode(body)) and client:62 b64decode to demonstrate reversibility without key, not assumed. E8: distinguished missing-confidentiality from broken-auth by confirming verify_envelope IS wired in node (auth enforced) and HOST=127.0.0.1 (localhost scope), labeling deployment-scope-dependent semantic boundary not live exploit. E9: explicitly distinguished this missing-LAYER gap from K13-K15 primitive-exists-but-unwired gaps so the fix scope (significant feature vs small wiring) is not overclaimed. Import safety: a2a_hmac module level only stdlib imports + constants + _SCHEMA_LOCK + defs + class definition (no instantiation), build_envelope/verify_envelope pure no I/O, so import + temp-key call triggers no network/key/file side effect."
report["red_lines_observed"] = [
    "read-only import a2a_hmac no other-seat file modified",
    "TEMP random key secrets.token_bytes(64) production key ~/.a2a-hmac-key.bin NOT touched",
    ":4173 node not started test_a2a_node.py not run a2a_client.py main() not run no live message sent",
    "zero network zero credential",
    "other-seat territory not crossed no impersonation",
    "delivered reported reusable self-test tool not throwaway scratch",
    "additive zero touch authoritative roster and SEATS",
    "B3 full-directory cipher scan + transport-protocol source read before asserting no-confidentiality; independent reference recompute before asserting agreement",
    "no-confidentiality labeled missing-layer + deployment-scope semantic boundary NOT broken auth (verify_envelope wired) NOT live exploit; pass=null only report not judge (encryption roadmap belongs to responsible seat + sovereign)",
]
report["pass"] = None

print(json.dumps(report, ensure_ascii=False, indent=2))