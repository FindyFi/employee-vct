#!/usr/bin/env python3
"""Generate the signed example files in examples/.

For each examples/sd-jwt-vc/<name>-claims.json (the credential as flat
claims), makes every claim that may be hidden selectively disclosable, signs
the result with a fresh ES256 issuer key and writes:

    sd-jwt-vc/<name>.sd-jwt            the issued SD-JWT (JWT~disclosure~...~)
    sd-jwt-vc/<name>-header.json       decoded JWT header, naming the key with kid
    sd-jwt-vc/<name>-payload.json      decoded JWT payload (with _sd digests)
    sd-jwt-vc/<name>-disclosures.json  decoded disclosures
    <name>.svg                         the card template filled with the claims
    jwt-vc-issuer.json                 the issuer's public key

Run:  python3 scripts/generate_examples.py
Requires: pip install cryptography
"""

import base64
import hashlib
import json
import secrets
from pathlib import Path
from xml.sax.saxutils import escape

from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import ec
from cryptography.hazmat.primitives.asymmetric.utils import decode_dss_signature

ROOT = Path(__file__).resolve().parent.parent
EXAMPLES = ROOT / "examples"
OUT = EXAMPLES / "sd-jwt-vc"
SITE = "https://employee.digicredential.eu/"
ISSUER = "https://issuer.example.org"
KID = "employee-signing-key-1"
# The claims that SD-JWT VC keeps visible, and the two the rulebook adds (iat, fed).
VISIBLE = {"iss", "iat", "nbf", "exp", "vct", "vct#integrity", "cnf", "status", "fed"}


def b64url(data: bytes) -> str:
    return base64.urlsafe_b64encode(data).rstrip(b"=").decode()


def b64url_json(obj) -> str:
    return b64url(json.dumps(obj, separators=(",", ":"), ensure_ascii=False).encode())


def public_jwk(key, **extra) -> dict:
    n = key.public_key().public_numbers()
    return {"kty": "EC", "crv": "P-256", "x": b64url(n.x.to_bytes(32, "big")), "y": b64url(n.y.to_bytes(32, "big")), **extra}


def jws(key, header: dict, payload: dict) -> str:
    signing_input = f"{b64url_json(header)}.{b64url_json(payload)}"
    r, s = decode_dss_signature(key.sign(signing_input.encode(), ec.ECDSA(hashes.SHA256())))
    return f"{signing_input}.{b64url(r.to_bytes(32, 'big') + s.to_bytes(32, 'big'))}"


def write(path: Path, content) -> None:
    path.write_text(content if isinstance(content, str) else json.dumps(content, indent=2, ensure_ascii=False) + "\n")
    print(f"wrote {path.relative_to(ROOT)}")


def preview(claims: dict, name: str) -> None:
    metadata = json.loads((ROOT / claims["vct"][len(SITE):]).read_text())
    template = metadata["display"][0]["rendering"]["svg_templates"][0]["uri"]
    svg = (ROOT / template[len(SITE):]).read_text()
    for claim in metadata["claims"]:
        if "svg_id" in claim:
            svg = svg.replace("{{" + claim["svg_id"] + "}}", escape(str(claims.get(claim["path"][0], ""))))
    write(EXAMPLES / f"{name}.svg", svg)


def issue(name: str, issuer_key) -> None:
    claims = json.loads((OUT / f"{name}-claims.json").read_text())
    payload = {"iss": ISSUER, "fed": ISSUER, **{k: v for k, v in claims.items() if k in VISIBLE}}
    payload["cnf"] = {"jwk": public_jwk(ec.generate_private_key(ec.SECP256R1()))}
    decoded = []
    for claim, value in claims.items():
        if claim in VISIBLE:
            continue
        contents = [b64url(secrets.token_bytes(16)), claim, value]
        encoded = b64url_json(contents)
        decoded.append({"digest": b64url(hashlib.sha256(encoded.encode("ascii")).digest()), "disclosure": encoded, "contents": contents})
    payload["_sd"] = sorted(d["digest"] for d in decoded)
    payload["_sd_alg"] = "sha-256"
    header = {"alg": "ES256", "typ": "dc+sd-jwt", "kid": KID}
    write(OUT / f"{name}.sd-jwt", jws(issuer_key, header, payload) + "".join(f"~{d['disclosure']}" for d in decoded) + "~\n")
    write(OUT / f"{name}-header.json", header)
    write(OUT / f"{name}-payload.json", payload)
    write(OUT / f"{name}-disclosures.json", decoded)
    preview(claims, name)


def main():
    issuer_key = ec.generate_private_key(ec.SECP256R1())
    for path in sorted(OUT.glob("*-claims.json")):
        issue(path.name.removesuffix("-claims.json"), issuer_key)
    write(EXAMPLES / "jwt-vc-issuer.json", {"issuer": ISSUER, "jwks": {"keys": [public_jwk(issuer_key, kid=KID, use="sig", alg="ES256")]}})


if __name__ == "__main__":
    main()
