# Employee credential as an SD-JWT VC

This repository publishes the SD-JWT VC Type Metadata and the [Attestation Rulebook](rulebooks/employee/0.2/rulebook-employee.md) of an employee credential: proof, in a digital wallet, that the holder works for an employer. Any issuer in the trust federation can use this `vct`:

```text
https://employee.digicredential.eu/credentials/0.1.0/EmployeeCredentialVCT.json
```

**This is a draft: type version 0.1.0, rulebook version 0.2.**

![The example card, as a wallet shows it](examples/employee.svg)

## Claims

Every claim is selectively disclosable (`sd`: `always`), also the employer's. Each employer has its own issuer, though, and `iss` is always visible. The [rulebook](rulebooks/employee/0.2/rulebook-employee.md#2-attestation-attributes-and-metadata) defines them.

| Group | Claims |
| --- | --- |
| Employee | `given_name`, `family_name`, `job_title`, `email`, `phone_number` |
| Dates | `employment_start_date`, `employment_end_date`, `position_start_date`, `position_end_date` |
| Employer | `employer_legal_name` (mandatory), `employer_verification` (mandatory), `employer_trade_names`, `employer_uri`, `employer_address`, `employer_email`, `employer_phone` |
| Employer's identifiers, at least one | `employer_registration_number`, `employer_vat_number`, `employer_euid`, `employer_lei`, `employer_eori`, `employer_excise_number`, `employer_tax_reference`, `employer_other_ids` |

If a verifier doesn't ask for `employer_verification`, or the holder doesn't disclose it, the verifier can't tell how the employer's data was checked: by a Service Provider with further measures (`verified`), by a Service Provider's automated checks (`checked`), or stated by an employer that issues itself (`self_attested`).

## Card template

[`templates/svg/EmployeeCredential_v1.svg`](templates/svg/EmployeeCredential_v1.svg) has the placeholders `{{given_name}}`, `{{family_name}}`, `{{job_title}}`, `{{employer_legal_name}}`, `{{employer_registration_number}}` and `{{employer_verification}}`. It reads well when the employee's claims are missing ([example](examples/employee-minimal.svg)).

## Examples

| File | |
| --- | --- |
| [`employee-claims.json`](examples/sd-jwt-vc/employee-claims.json), [`employee.sd-jwt`](examples/sd-jwt-vc/employee.sd-jwt) | A credential with the employee's data, before and after signing |
| [`employee-minimal-claims.json`](examples/sd-jwt-vc/employee-minimal-claims.json) | Only the employer is known |
| [`dcql-query-employee.json`](examples/dcql-query-employee.json) | A verifier's request |
| [`openid-credential-issuer.json`](examples/openid-credential-issuer.json) | Issuer metadata with the claim labels |

## Changing the type

Edit `scripts/translations.json`, `scripts/generate_type.py` or the template, then run:

```sh
python3 scripts/generate_type.py
python3 scripts/generate_examples.py   # needs: pip install cryptography
python3 scripts/check_integrity.py
```

A version is frozen once it is released (its tag exists, such as `v0.1.0`). Publish changes as a new version, with a new URL.

## License

[Apache-2.0](LICENSE)
