# -*- coding: utf-8 -*-
"""gcm_smoke.py - AES-256-GCM envelope with versioned key derivation (smoke tool).
Layer: software code => AGPL-3.0. Self-test uses NIST GCM vector (empty PT/AAD, zero key/IV)."""
import argparse, os, sys

try:
    from cryptography.hazmat.primitives.ciphers.aead import AESGCM
    from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    from cryptography.hazmat.primitives import hashes
    HAVE = True
except Exception:
    HAVE = False

NIST_KEY = bytes.fromhex('00' * 32)
NIST_IV = bytes.fromhex('00' * 12)
NIST_TAG = '530f8afbc74536b9a963b4f1c4cb738b'
HDR = b'OPL-A2A-GCM|'


def self_test():
    if not HAVE:
        return 'SKIP(no lib)'
    g = AESGCM(NIST_KEY)
    ct = g.encrypt(NIST_IV, b'', b'')
    tag = ct[-16:].hex()
    return 'OK' if tag == NIST_TAG else 'FAIL:' + tag


def derive(root, ver, info):
    hk = HKDF(algorithm=hashes.SHA3_512(), length=32, salt=None,
              info=b'A2A-GCM-v' + ver.encode() + b'|' + info)
    return hk.derive(root)


def seal(root, ver, plain, aad):
    key = derive(root, ver, b'enc')
    nonce = os.urandom(12)
    g = AESGCM(key)
    ct = g.encrypt(nonce, plain, aad)
    return HDR + ver.encode() + b'|' + nonce + ct


def open_(root, blob, aad):
    assert blob.startswith(HDR)
    ver, body = blob[len(HDR):].split(b'|', 1)
    nonce, ct = body[:12], body[12:]
    key = derive(root, ver.decode(), b'enc')
    g = AESGCM(key)
    return g.decrypt(nonce, ct, aad)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--smoke', action='store_true')
    ap.add_argument('--roundtrip', action='store_true')
    a = ap.parse_args()
    print('lib', HAVE)
    st = self_test()
    print('self_test', st)
    if a.smoke:
        return 0 if st == 'OK' else 1
    if a.roundtrip:
        root = os.urandom(32)
        msg = os.urandom(4096)
        blob = seal(root, 'v1', msg, b'ctx')
        ok = open_(root, blob, b'ctx') == msg
        blob2 = seal(root, 'v2', msg, b'ctx')
        ok2 = open_(root, blob2, b'ctx') == msg
        diff = derive(root, 'v1', b'enc') != derive(root, 'v2', b'enc')
        print('roundtrip_v1', 'OK' if ok else 'FAIL')
        print('rotation_v2', 'OK' if ok2 else 'FAIL')
        print('versioned_keys_differ', bool(diff))
        print('blob_len', len(blob))
        # tamper => must fail
        bad = bytearray(blob); bad[-1] ^= 1
        try:
            open_(root, bytes(bad), b'ctx')
            print('tamper_detected', 'FAIL')
            return 1
        except Exception:
            print('tamper_detected', 'OK')
        return 0 if (ok and ok2 and diff) else 1
    return 0


if __name__ == '__main__':
    sys.exit(main())
