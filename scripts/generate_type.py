#!/usr/bin/env python3
"""Generate the employee credential's type metadata and the files that repeat it.

Reads scripts/translations.json (names, descriptions and claim labels) and the
card template in templates/svg/, and writes:

    credentials/<VERSION>/EmployeeCredentialVCT.json
        the SD-JWT VC Type Metadata, pinning the template with uri#integrity
    examples/openid-credential-issuer.json
        OpenID4VCI issuer metadata for this type, with the same labels

and updates vct#integrity in the example claims. Run generate_examples.py
afterwards to sign the examples again.

Run it only for a version that isn't released yet. A released version is
frozen (see the README): change VERSION first.

Run:  python3 scripts/generate_type.py
"""

import base64
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://employee.digicredential.eu/"
VERSION = "0.1.0"
TEMPLATE = "templates/svg/EmployeeCredential_v1.svg"
VCT = f"{SITE}credentials/{VERSION}/EmployeeCredentialVCT.json"
BACKGROUND = "#0d0342"
TEXT = "#ffffff"

# Claims in display order: (name, mandatory, shown on the card). Every one is
# "sd": "always": the issuer must make it selectively disclosable.
CLAIMS = [
    ("given_name", False, True),
    ("family_name", False, True),
    ("job_title", False, True),
    ("employer_legal_name", True, True),
    ("employer_verification", True, True),
    ("email", False, False),
    ("phone_number", False, False),
    ("employment_start_date", False, False),
    ("employment_end_date", False, False),
    ("position_start_date", False, False),
    ("position_end_date", False, False),
    ("employer_registration_number", False, True),
    ("employer_vat_number", False, False),
    ("employer_euid", False, False),
    ("employer_lei", False, False),
    ("employer_eori", False, False),
    ("employer_excise_number", False, False),
    ("employer_tax_reference", False, False),
    ("employer_other_ids", False, False),
    ("employer_trade_names", False, False),
    ("employer_uri", False, False),
    ("employer_address", False, False),
    ("employer_email", False, False),
    ("employer_phone", False, False),
]


def sri(data: bytes) -> str:
    return "sha256-" + base64.b64encode(hashlib.sha256(data).digest()).decode()


def write_json(path: Path, obj) -> bytes:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, indent=2, ensure_ascii=False) + "\n")
    print(f"wrote {path.relative_to(ROOT)}")
    return path.read_bytes()


def type_metadata(translations: dict) -> dict:
    template = {"uri": SITE + TEMPLATE, "uri#integrity": sri((ROOT / TEMPLATE).read_bytes())}
    claims = []
    for name, mandatory, on_card in CLAIMS:
        claims.append({
            "path": [name],
            "display": [{"locale": loc, "label": tr["labels"][name]} for loc, tr in translations.items()],
            **({"mandatory": True} if mandatory else {}),
            "sd": "always",
            **({"svg_id": name} if on_card else {}),
        })
    return {
        "vct": VCT,
        "name": translations["en"]["name"],
        "description": (
            "An employee credential as an IETF SD-JWT VC: the holder is employed by the employer "
            "named in it, according to the employer's own records. Every claim is selectively "
            "disclosable. Draft."
        ),
        "display": [{
            "locale": locale,
            "name": tr["name"],
            "description": tr["description"],
            "rendering": {
                "simple": {"background_color": BACKGROUND, "text_color": TEXT},
                "svg_templates": [template],
            },
        } for locale, tr in translations.items()],
        "claims": claims,
    }


def issuer_metadata(translations: dict, integrity: str) -> dict:
    issuer = "https://issuer.example.org"
    return {
        "credential_issuer": issuer,
        "credential_endpoint": f"{issuer}/credential",
        "nonce_endpoint": f"{issuer}/nonce",
        "display": [{"locale": "en", "name": "Example Employee Credential Service"}],
        "credential_configurations_supported": {
            "EmployeeCredential": {
                "format": "dc+sd-jwt",
                "vct": VCT,
                "vct#integrity": integrity,
                "cryptographic_binding_methods_supported": ["jwk"],
                "credential_signing_alg_values_supported": ["ES256"],
                "proof_types_supported": {"jwt": {"proof_signing_alg_values_supported": ["ES256"]}},
                "credential_metadata": {
                    "display": [{
                        "locale": locale, "name": tr["name"], "description": tr["description"],
                        "background_color": BACKGROUND, "text_color": TEXT,
                    } for locale, tr in translations.items()],
                    "claims": [{
                        "path": [name],
                        **({"mandatory": True} if mandatory else {}),
                        "display": [{"locale": loc, "name": tr["labels"][name]} for loc, tr in translations.items()],
                    } for name, mandatory, _ in CLAIMS],
                },
            },
        },
    }


def main():
    translations = json.loads((ROOT / "scripts" / "translations.json").read_text())
    content = write_json(ROOT / "credentials" / VERSION / "EmployeeCredentialVCT.json", type_metadata(translations))
    integrity = sri(content)
    print(f"vct#integrity {integrity}")
    write_json(ROOT / "examples" / "openid-credential-issuer.json", issuer_metadata(translations, integrity))
    for path in sorted((ROOT / "examples" / "sd-jwt-vc").glob("*-claims.json")):
        claims = json.loads(path.read_text())
        if claims.get("vct") == VCT and claims.get("vct#integrity") != integrity:
            claims["vct#integrity"] = integrity
            write_json(path, claims)


if __name__ == "__main__":
    main()
