# Attestation Rulebook for attestations of type Employee credential

| Version | Date | Status | Changes |
| --- | --- | --- | --- |
| 0.1 | 2026-12-17 | Draft, not accepted | First draft. |
| 0.2 | 2026-12-23 | Draft, not accepted | Every employer has its own issuer, which the employer or a Service Provider operates, so `iss` shows the employer. Relying Parties compare `employer_legal_name` with the name in the federation. The verification levels `self_attested`, `checked` and `verified` replace `trial` and `self_issued`. The Rulebook applies under any trust framework, with a common baseline of protocols. Status lists have at least 2^17 entries. |

**Schema Provider:** Findynet Cooperative

**Governing framework:** the trust framework of each federation the issuer belongs to ([section 1.2](#12-governing-framework))

**Contact and feedback:** [github.com/FindyFi/employee-vct/issues](https://github.com/FindyFi/employee-vct/issues)

**Security contact:** participants of a trust framework report through its incident reporting. Anyone else reports to the Schema Provider, Findynet Cooperative, at [support@findy.fi](mailto:support@findy.fi), not in a public issue.

**Machine-readable schema:** [`schema-meta.json`](schema-meta.json) (the `SchemaMeta` record of [EC TS11], section 4.3)

## 1 Introduction

### 1.1 Document scope and purpose

This Rulebook specifies the attestation type *Employee credential*, issued to an EUDI Wallet or another OpenID4VC wallet as an IETF SD-JWT VC. It shows that the holder, a natural person, is employed by the employer named in it, according to the employer's own records. It can also show the holder's title, work contact details and the dates of the employment and of the current position.

Typical uses are showing a supplier, a customer or a site guard whom one works for, signing up to a service as a representative of a company, and proving a job to a landlord or a bank.

The attestation doesn't say what the holder is authorised to do. Being an employee, whatever the title, is not a power of attorney or a right to sign for the employer. It says nothing about salary, working hours, the type of contract or performance. It concerns current employment only: it isn't a certificate of past employment.

An Employee credential is a non-qualified electronic attestation of attributes (EAA). What it entitles the holder to is the Relying Party's decision.

The [SD-JWT VC Type Metadata][VCT] published at the `vct` URL in [section 3.2](#32-sd-jwt-vc-based-encoding) carries the display information (names, colours, claim labels in seven languages and a card template). This Rulebook adds the rules the type metadata can't express.

### 1.2 Governing framework

This Rulebook is the same wherever the attestation type is used. Each trust ecosystem that uses it has its own trust framework: the rules of a network of organisations that operates a federation of [chapter 5](#5-trust-anchors) and decides who is admitted to it. Several ecosystems, for example in different countries, can use the type, each under its own trust framework. Attestations issued under any of them work with the same wallets and Relying Parties ([section 4.7](#47-protocols-and-interoperability)).

Issuers, Service Providers and their superiors in a federation are bound by the trust framework of each federation they are admitted to. An employer that uses a Service Provider is bound by its agreement with it. Relying Parties are bound by a trust framework only if they are members of its network: for others, the Relying Party requirements of this Rulebook describe what a correct verification is, not a contractual obligation.

A trust framework under which attestations of this type are issued SHALL cover the topics below in its own documents, within the rules of this Rulebook:

| Topic | This Rulebook | The trust framework |
| --- | --- | --- |
| Who may become an issuer or a Service Provider, and how one is removed | [Section 5.2](#52-who-may-issue) | Admission to and removal from its federation |
| Identification of the employer | [Section 4.1](#41-eligibility) | What it checks of an employer that operates its own issuer |
| Identification of the subject at issuance | [Section 4.2](#42-identification-of-the-subject) | — |
| Revocation after a mis-issuance or a compromise of a signing key | Deadlines: [section 6.3](#63-when-an-attestation-is-revoked) | Procedures and notifications |
| Reporting security incidents | — | Its incident reporting |
| Issuance and presentation protocols, interoperability profile | The encoding ([section 3.2](#32-sd-jwt-vc-based-encoding)) and a baseline that every issuer and Relying Party supports ([section 4.7](#47-protocols-and-interoperability)) | Further requirements, which SHALL NOT replace the baseline |
| Trust infrastructure, registration and key rotation | How the issuer is found and verified: [chapter 5](#5-trust-anchors) | Its trust anchor and registry |
| Complaints and disputes between participants | — | Its dispute resolution. Disputes between an employer and an employee are not covered. |
| Changes to this Rulebook | [Section 7.3](#73-versions-and-changes) | — |

### 1.3 Key words

This document uses the capitalised key words 'SHALL', 'SHOULD' and 'MAY' as specified in RFC 2119, i.e., to indicate requirements, recommendations and options specified in this document. In addition, 'must' (non-capitalised) is used to indicate an external constraint, i.e., a requirement that is not mandated by this document, but, for instance, by an external document. The word 'can' indicates a capability, whereas other words, such as 'will', and 'is' or 'are' are intended as statements of fact.

### 1.4 Terminology

This document uses the terminology of the [ARF]. In addition:

- **Employer:** the legal person, or natural person in business, that the holder is employed by. The employer decides what its records say.
- **Employee:** a natural person whom the employer's records show as employed by it. Whether the employer counts, for example, board members or agency workers as its employees is the employer's decision; it answers for it towards its Service Provider, if it has one.
- **Employer's records:** the employer's personnel records or the user directory it keeps of its employees, or data that the employer gives its Service Provider from them.
- **Issuer:** the service that signs the attestations of one employer and represents that employer in the federation. Every employer has its own issuer, and the issuer's Entity Identifier is the `iss` of its attestations ([section 5.1](#51-trust-model)). The employer operates its issuer itself, or a Service Provider operates it for the employer. Where this Rulebook requires something of the issuer, whoever operates it is responsible.
- **Service Provider:** an organisation that operates issuers on behalf of employers, accepts the employers and checks their data ([section 4.1](#41-eligibility)). A parent company that issues attestations for its subsidiaries is their Service Provider.
- **Trust framework:** the rules of a trust ecosystem in which attestations of this type are issued ([section 1.2](#12-governing-framework)).

## 2 Attestation attributes and metadata

### 2.1 Introduction

The attributes are flat: each is a top-level value that the holder can disclose, and a Relying Party request, on its own. **Every attribute is selectively disclosable, including those of the employer.** The holder can show the title without the employer's attributes, or the employer without their own name. The always visible `iss` shows who the employer is, though ([section 3.2](#32-sd-jwt-vc-based-encoding)).

This has a consequence for Relying Parties: what isn't disclosed isn't known. A presentation without `employer_legal_name` and an identifier of the employer gives only the name that the federation gives the employer's issuer ([section 5.2](#52-who-may-issue)), and one without `employer_verification` doesn't show how the employer's data was checked ([section 4.5](#45-verification-by-a-relying-party)).

The attributes of the employer come from a business register and from the employer. A Service Provider checks them when it accepts the employer ([section 4.1](#41-eligibility)); an employer that operates its own issuer states them itself. The attributes of the employee come from the employer's records, never from the employee.

Data types: *string* is a JSON string. *full-date* is a date in the format `YYYY-MM-DD` of [RFC 3339], section 5.6, without a time zone; it is a calendar date in the country of the employer. Names, titles and addresses are in the language the employer records them in; there are no language variants.

Regarding ARB_12 of [Topic 12]: an attestation of this type is a non-qualified EAA, so it SHALL NOT carry the `category` claim. [ETSI TS 119 472-1] reserves that claim for QEAA and PuB-EAA (requirement EAA-5.2.2.1-01).

### 2.2 Mandatory attributes

| Data Identifier | Definition | Data type | Source | Example value |
| --- | --- | --- | --- | --- |
| `employer_legal_name` | The employer's current legal name, as registered. | string | Business register | `Example Company Oy` |
| `employer_verification` | Who has checked the employer's data, and how: one of the values below. | string | The issuer | `verified` |

At least one identifier of the employer from [section 2.4](#24-conditional-attributes) SHALL also be present.

Values of `employer_verification`, from the strongest:

| Value | Meaning |
| --- | --- |
| `verified` | A Service Provider has made the checks of [section 4.1](#41-eligibility), and has also verified the employer by other means when making its agreement with the employer: for example, by reviewing the evidence manually, by documents, or by having the agreement signed for the employer by a person entitled to represent it. |
| `checked` | A Service Provider has made the checks of [section 4.1](#41-eligibility), which can be automated. |
| `self_attested` | The employer operates its issuer itself and states its own data. Only its legal name has been checked, by the issuer's superior in the federation ([section 5.2](#52-who-may-issue)). |

### 2.3 Optional attributes

An issuer SHALL include an optional attribute only if it has the value from the source, and SHALL NOT fill one with a placeholder value. If the employer has given no data about the employee, the attestation contains only the attributes of the employer: it then states that the holder is employed by the employer and nothing else.

| Data Identifier | Definition | Data type | Source | Example value |
| --- | --- | --- | --- | --- |
| `given_name` | The employee's first names. The employer's records may hold only the name used at work. | string | Employer's records | `Alexandra Maria` |
| `family_name` | The employee's surname(s). | string | Employer's records | `Example` |
| `job_title` | The employee's title. It describes the position; it grants no authority. | string | Employer's records | `Service Designer` |
| `email` | The employee's email address at work. | string | Employer's records | `alexandra.example@company.example.com` |
| `phone_number` | The employee's phone number at work, in the international format of [E.164] with a leading `+`. | string | Employer's records | `+358401234567` |
| `employment_start_date` | The first day of the employment. | full-date | Employer's records | `2021-03-01` |
| `position_start_date` | The first day in the current position. | full-date | Employer's records | `2025-09-01` |
| `employer_trade_names` | Names other than the legal name under which the employer does business. | array of strings | Business register, or the employer | `["Example Design"]` |
| `employer_uri` | A URI of the employer, normally its website. | URI | The employer | `https://company.example.com` |
| `employer_address` | The employer's postal or visiting address on one line, ending with the country. | string | Business register, or the employer | `Esimerkkikatu 1, 00100 Helsinki, Finland` |
| `employer_email` | The employer's general email address. | string | The employer | `info@company.example.com` |
| `employer_phone` | The employer's general phone number, in the same format as `phone_number`. | string | The employer | `+358101234567` |

### 2.4 Conditional attributes

At least one of the following identifiers SHALL be present. The issuer SHOULD include `employer_registration_number` or `employer_euid` when the employer is in a business register, so that Relying Parties can count on one of them.

| Data Identifier | Definition | Data type | Presence condition | Example value |
| --- | --- | --- | --- | --- |
| `employer_eori` | Economic Operators Registration and Identification (EORI) number, as referred to in Commission Implementing Regulation (EU) No 1352/2013. | string | The employer has one and wants it included | `FI1234567-8` |
| `employer_registration_number` | Registration number in the national business register, in the register's own format. | string | As above | `1234567-8` |
| `employer_lei` | Legal entity identifier (LEI), as referred to in Commission Implementing Regulation (EU) 2022/1860. | string | As above | `00EXAMPLE00EXAMPLE00` |
| `employer_vat_number` | Value-added tax (VAT) registration number, with the country prefix. | string | As above | `FI12345678` |
| `employer_excise_number` | Excise number, as referred to in Article 2(12) of Council Regulation (EU) No 389/2012. | string | As above | `FI00000000000` |
| `employer_tax_reference` | Tax reference number. | string | As above | `1234567-8` |
| `employer_euid` | European unique identifier (EUID), as referred to in Commission Implementing Regulation (EU) 2021/1042. | string | As above | `FIFPRO.1234567-8` |
| `employer_other_ids` | Other national identifiers. Each SHOULD be a semantics identifier for legal persons as in [ETSI EN 319 412-1], which names the country and the scheme. | array of strings | As above | `["NTRFI-1234567-8"]` |

Two further attributes are present when the event is known:

| Data Identifier | Definition | Data type | Presence condition | Example value |
| --- | --- | --- | --- | --- |
| `employment_end_date` | The last day of the employment. | full-date | The employment is for a fixed term, or its end has been agreed or notified | `2027-06-30` |
| `position_end_date` | The last day in the current position. | full-date | The position is for a fixed term, or its end has been decided | `2027-06-30` |

An end date shows that the holder is leaving. A Service Provider SHALL tell the employer that the holder sees the date in the wallet.

### 2.5 Mandatory metadata

| Data Identifier | Definition | Data type | Example value |
| --- | --- | --- | --- |
| `vct` | The attestation type, see [section 3.2](#32-sd-jwt-vc-based-encoding). | URI | `https://employee.digicredential.eu/credentials/0.1.0/EmployeeCredentialVCT.json` |
| `iss` | The employer's issuer: its Entity Identifier in the federation of [chapter 5](#5-trust-anchors). Every employer has its own issuer ([section 5.1](#51-trust-model)), so `iss` identifies the employer. | URI | `https://issuer.example.org` |
| `iat` | When the attestation was issued. | number (seconds since the epoch) | `1797849000` |
| `exp` | End of validity ([section 6.1](#61-validity-period)). | number (seconds since the epoch) | `1829385000` |
| `cnf` | The public key the attestation is bound to ([section 4.3](#43-holder-binding)). | JWK | `{"jwk": {"kty": "EC", "crv": "P-256", …}}` |
| `status` | Status information for revocation ([section 6.2](#62-revocation-model)). | object | `{"status_list": {"idx": 48213, "uri": "https://service.example.org/status/1"}}` |

### 2.6 Optional metadata

| Data Identifier | Definition | Data type | Example value |
| --- | --- | --- | --- |
| `vct#integrity` | Integrity hash of the type metadata ([W3C SRI]). It SHOULD be present. | string | `sha256-…` |
| `fed` | The issuer's Entity Identifier in the federation of [chapter 5](#5-trust-anchors). If present, it SHALL equal `iss`. | URI | `https://issuer.example.org` |
| `nbf` | Start of validity. | number | `1797849000` |

### 2.7 Conditional metadata

None. Every metadata claim is either always present or present at the issuer's choice.

## 3 Attestation encoding

### 3.1 ISO/IEC 18013-5-compliant encoding

This version of the Rulebook doesn't define an ISO/IEC 18013-5 (mdoc) encoding.

### 3.2 SD-JWT VC-based encoding

An attestation of this type SHALL be an SD-JWT VC as specified in [SD-JWT VC], with the JWT header `typ` `dc+sd-jwt`. It is issued over [OpenID4VCI] and presented over [OpenID4VP].

This Rulebook deliberately doesn't require the SD-JWT VC profile of [HAIP] (ARB_01b). HAIP is a profile for high-assurance credentials. An attestation of this type is a non-qualified EAA, issued at the level of security of the catalogue record ([section 4.2](#42-identification-of-the-subject)).

The Verifiable Credential Type is:

```text
https://employee.digicredential.eu/credentials/0.1.0/EmployeeCredentialVCT.json
```

The URL is unique by construction (ARB_05), and the [Type Metadata][VCT] it resolves to doesn't change once version 0.1.0 is released: changes are published as a new version under a new URL ([section 7.3](#73-versions-and-changes)).

Each attribute of chapter 2 is encoded as a top-level claim of the same name.

#### Selective disclosure

- Every attribute of sections 2.2 to 2.4 SHALL be selectively disclosable (type metadata `sd` `always`). An array, such as `employer_trade_names`, is disclosed as a whole.
- The metadata of sections 2.5 and 2.6 SHALL NOT be selectively disclosable. [SD-JWT VC] requires this for `iss`, `nbf`, `exp`, `cnf`, `vct`, `vct#integrity` and `status`; this Rulebook adds `iat` and `fed`.
- **The always visible metadata shows the employer.** Every employer has its own issuer ([section 5.1](#51-trust-model)), so `iss` and the issuer's trust chain show who the employer is in every presentation, whatever the holder discloses.
- **The status list doesn't show how many employees an employer has** ([section 6.2](#62-revocation-model)).

#### Claims

| Data Identifier | Claim name | Encoding | Reference | Disclosable |
| --- | --- | --- | --- | --- |
| `given_name` | `given_name` | string | [OIDC], section 5.1 | MUST |
| `family_name` | `family_name` | string | [OIDC], section 5.1 | MUST |
| `email` | `email` | string | [OIDC], section 5.1 | MUST |
| `phone_number` | `phone_number` | string | [OIDC], section 5.1 | MUST |
| `job_title` | `job_title` | string | Private name (ARB_06b) | MUST |
| `employment_start_date`, `employment_end_date` | the same | string, `YYYY-MM-DD` | Private names (ARB_06b) | MUST |
| `position_start_date`, `position_end_date` | the same | string, `YYYY-MM-DD` | Private names (ARB_06b) | MUST |
| `employer_legal_name`, `employer_verification` | the same | string | Private names (ARB_06b) | MUST |
| `employer_trade_names`, `employer_other_ids` | the same | array of strings | Private names (ARB_06b) | MUST |
| The other attributes whose names begin with `employer_` | the same | string | Private names (ARB_06b) | MUST |
| `vct`, `vct#integrity`, `status` | the same | string, string, object | [SD-JWT VC], [Token Status List] | MUST NOT |
| `iss`, `iat`, `nbf`, `exp` | the same | string, then numbers | [RFC 7519], section 4.1 | MUST NOT |
| `cnf` | `cnf` | object | [RFC 7800] | MUST NOT |
| `fed` | `fed` | string | Private name (ARB_06b). The issuer's OpenID Federation Entity Identifier, as [DIIP] uses it. | MUST NOT |

Issuers SHALL NOT add claims about the holder or the employer other than those of chapter 2. Relying Parties SHALL ignore claims they don't understand.

#### Example

The claims before signing ([file](../../../examples/sd-jwt-vc/employee-claims.json); the issued [SD-JWT VC](../../../examples/sd-jwt-vc/employee.sd-jwt)):

```json
{
  "vct": "https://employee.digicredential.eu/credentials/0.1.0/EmployeeCredentialVCT.json",
  "iss": "https://issuer.example.org",
  "iat": 1797849000,
  "exp": 1829385000,
  "cnf": { "jwk": { "kty": "EC", "crv": "P-256", "x": "…", "y": "…" } },
  "status": { "status_list": { "idx": 48213, "uri": "https://service.example.org/status/1" } },
  "given_name": "Alexandra Maria",
  "family_name": "Example",
  "job_title": "Service Designer",
  "email": "alexandra.example@company.example.com",
  "phone_number": "+358401234567",
  "employment_start_date": "2021-03-01",
  "position_start_date": "2025-09-01",
  "employer_legal_name": "Example Company Oy",
  "employer_verification": "verified",
  "employer_registration_number": "1234567-8",
  "employer_vat_number": "FI12345678",
  "employer_euid": "FIFPRO.1234567-8",
  "employer_trade_names": ["Example Design"],
  "employer_uri": "https://company.example.com",
  "employer_address": "Esimerkkikatu 1, 00100 Helsinki, Finland",
  "employer_email": "info@company.example.com",
  "employer_phone": "+358101234567"
}
```

A Relying Party that wants to know who the holder is and whom they work for asks for this ([DCQL query](../../../examples/dcql-query-employee.json)):

```json
{
  "credentials": [
    {
      "id": "employee",
      "format": "dc+sd-jwt",
      "meta": {
        "vct_values": ["https://employee.digicredential.eu/credentials/0.1.0/EmployeeCredentialVCT.json"]
      },
      "claims": [
        { "path": ["employer_legal_name"] },
        { "path": ["employer_registration_number"] },
        { "path": ["employer_verification"] },
        { "path": ["given_name"] },
        { "path": ["family_name"] }
      ]
    }
  ]
}
```

A Relying Party that accepts only issuers under one trust framework can say so with a Trusted Authorities Query of type `openid_federation`, whose value is the Entity Identifier of that framework's trust anchor ([OpenID4VP], sections 6.1.1 and 6.1.1.3). The wallet then SHOULD return only an attestation whose trust chain reaches that trust anchor. The query helps the wallet choose: the Relying Party still verifies the trust chain itself ([section 5.3](#53-verifying-the-issuer)).

```json
{
  "credentials": [
    {
      "id": "employee",
      "format": "dc+sd-jwt",
      "meta": {
        "vct_values": ["https://employee.digicredential.eu/credentials/0.1.0/EmployeeCredentialVCT.json"]
      },
      "trusted_authorities": [
        { "type": "openid_federation", "values": ["https://trustframework.example"] }
      ],
      "claims": [
        { "path": ["employer_legal_name"] },
        { "path": ["employer_registration_number"] },
        { "path": ["employer_verification"] }
      ]
    }
  ]
}
```

### 3.3 W3C Verifiable Credentials Data Model-based encoding

This version of the Rulebook doesn't define a W3C VCDM encoding.

## 4 Attestation issuance and usage

### 4.1 Eligibility

**The holder.** An attestation of this type is issued only to a natural person who is employed by the employer on the day of issuance. The employer decides, by its records, who is. Issuing for an employment that has ended, or hasn't begun, is not allowed.

**The employer.** Before an issuer that it operates issues on behalf of an employer, a Service Provider SHALL:

- check from a business register that the employer exists, and take its legal name and registration number from there. If no register can be consulted, it SHALL check them from documents;
- check that the person who acts for the employer is connected to it, by at least one of these: an email address that the person controls, in a domain listed in the employer's record in the business register; an electronic mandate or right to represent the employer, checked electronically; or a DNS record that the person has set, in a domain listed in that record. An email address in another domain is not enough;
- check every identifier of the employer that it puts in the attestation;
- keep a record of the evidence and the decision for as long as attestations issued on behalf of the employer are valid.

These checks can be automated. An employer accepted on them alone is `checked`. To make an employer `verified`, the Service Provider SHALL also verify it by other means ([section 2.2](#22-mandatory-attributes)) and record them. If no register lists a domain of the employer and it has no electronic mandate, the Service Provider SHALL establish the person's connection to the employer by other means, and the employer can only be `verified`.

If the Service Provider learns that the checks no longer hold, it SHALL stop issuing on behalf of the employer and apply [section 6.3](#63-when-an-attestation-is-revoked).

When the employer operates its issuer itself (`self_attested`), the checks of its admission to the federation take the place of these ([section 5.2](#52-who-may-issue)).

### 4.2 Identification of the subject

The issuer SHALL use one of these methods to establish that the person receiving the attestation is the employee:

- **Invitation:** the employer names the employee and gives their work email address. The issuer sends a single-use link to that address, and the wallet needs a transaction code to receive the attestation. The code is sent in the same message or, better, by another channel.
- **Work email:** the person shows that they control an email address in a domain of the employer. This method proves a mailbox, not an employment, so the issuer SHALL use it only if the employer has confirmed in advance that only its employees have addresses in the domain.
- **The employer's login:** the person signs in with the account that the employer manages for them. The issuer SHALL identify the account by an identifier that can't be reassigned, not by an email address. It SHALL refuse guest accounts, which the employer creates for people from outside, unless the employer has explicitly designated a guest account as an employee's, for example by assigning it a job title or by adding it to a group it uses for that purpose. Board members, for example, often have only a guest account.

This Rulebook doesn't require a particular eID means or level of assurance, because the attestation proves the employer's statement about its employee, not the employee's identity, and the employer's own systems identify the employee. The catalogue record gives the level of security `iso_18045_basic` accordingly. The attestation is not an identity document: a Relying Party that needs to know who the holder is identifies them by other means ([section 4.3](#43-holder-binding)).

### 4.3 Holder binding

The catalogue record says `bindingType` `key`:

- The issuer SHALL bind the attestation to a key of the Wallet Unit with a `cnf` claim. The key SHALL be one whose possession the Wallet Unit proved during issuance ([OpenID4VCI] proof of possession). It doesn't need to be in a certified secure element.
- The holder SHALL present the attestation with a Key Binding JWT, as [SD-JWT VC] specifies, and a Relying Party SHALL NOT accept it without a valid one.

Key binding shows that the attestation is presented from the Wallet Unit it was issued to. It doesn't show that the person presenting it is the employee. A Relying Party that needs to know SHALL request `given_name` and `family_name` and compare them with a PID presented in the same transaction, with an identity document, or with another means of identification that suits its risk assessment. The name in the employer's records can differ from the official one. An attestation with no name can't be linked to a person.

The attestation is not cryptographically bound to another attestation, such as a PID. The holder can't move it to another wallet, and presenting it for someone else is not intended.

### 4.4 Several attestations and re-issuance

- A holder MAY hold several valid attestations of this type at once, in several wallets or from several employers. Each has its own `cnf` and status index.
- When an attribute changes, the issuer revokes the attestations that carry the old value and offers a new one ([section 6.3](#63-when-an-attestation-is-revoked)). This includes `employer_verification`, for example when a Service Provider moves an employer from `checked` to `verified`.
- The holder who loses a device gets a new attestation in the same way as the first, and the issuer SHOULD revoke the one on the lost device.

### 4.5 Verification by a Relying Party

In addition to verifying the presentation and the issuer ([section 5.3](#53-verifying-the-issuer)), a Relying Party:

- SHALL check that `vct` is the URL of [section 3.2](#32-sd-jwt-vc-based-encoding);
- SHALL reject an attestation whose `nbf` hasn't come or whose `exp` has passed;
- SHALL check the Key Binding JWT;
- SHALL check the status ([section 6.5](#65-status-publication));
- SHALL request `employer_legal_name` and an identifier of the employer if its decision depends on who the employer is, and SHOULD compare the identifier rather than the name;
- SHALL check that a disclosed `employer_legal_name` is the name that the federation gives the employer's issuer, and SHALL reject the attestation if it isn't. Every employer has its own issuer, and the issuer's superior in the federation gives the employer's legal name ([section 5.2](#52-who-may-issue));
- SHOULD request `employer_verification` whenever it requests an attribute of the employer, and SHALL treat an attestation that doesn't disclose `employer_verification` as `self_attested`. Which levels are enough is its own decision.

A valid attestation lets the Relying Party conclude that, when it was issued, the employer stated that the holder is its employee with the disclosed attributes, and that neither has withdrawn it since. `employer_verification` shows who has checked the employer's identity and how ([section 2.2](#22-mandatory-attributes)). The employer answers for the attributes of the employee.

It doesn't let the Relying Party conclude that the holder may act for the employer.

### 4.6 Data minimisation

- A Relying Party that needs only the employer SHOULD request `employer_legal_name`, one identifier and `employer_verification`, and no attribute of the employee.
- It SHOULD request the name only to link the attestation to a person, and contact details only if it is going to use them.
- It SHOULD request `employment_start_date` or `position_start_date` only if its decision depends on how long the holder has worked, and the end dates only if it depends on how long the holder will.
- A Relying Party SHALL NOT require attributes that the attestation may lack ([section 2.3](#23-optional-attributes)) without offering the holder another way to show them.

This Rulebook places no restriction on which Relying Parties may request the attestation.

### 4.7 Protocols and interoperability

Attestations of this type work the same under every trust framework: a wallet can receive one from any issuer, and a Relying Party can verify one from an issuer under any trust framework it trusts. Every issuer and Relying Party SHALL therefore support this baseline:

- **Signatures:** ES256 (ECDSA with P-256 and SHA-256, [RFC 7518], section 3.4). Issuers SHALL sign attestations and status lists with it, and SHALL accept proofs of possession made with it. Relying Parties SHALL accept attestations and Key Binding JWTs signed with it.
- **Issuance:** [OpenID4VCI]. The issuer SHALL publish Credential Issuer Metadata with a credential configuration of format `dc+sd-jwt` and the `vct` of [section 3.2](#32-sd-jwt-vc-based-encoding), and SHALL support the Pre-Authorized Code Flow, with a transaction code when [section 4.2](#42-identification-of-the-subject) requires one.
- **Presentation:** [OpenID4VP], with a DCQL query ([OpenID4VP], section 6) like the examples of [section 3.2](#32-sd-jwt-vc-based-encoding).
- **Status:** the Token Status List of [section 6.2](#62-revocation-model).
- **Trust:** OpenID Federation, as [chapter 5](#5-trust-anchors) specifies.

A trust framework MAY add requirements, for example another signature algorithm, wallet attestations or a profile such as [HAIP], but SHALL NOT require an issuer or a Relying Party to use something else in place of the baseline.

## 5 Trust anchors

### 5.1 Trust model

Trust in issuers of this attestation type is established with [OpenID Federation]. This Rulebook names no single trust anchor: each trust framework ([section 1.2](#12-governing-framework)) has its own federation and trust anchor, and an issuer can belong to several federations. A Relying Party chooses the trust anchors it trusts for this attestation type.

- **Every employer has its own issuer**, and an issuer SHALL sign attestations on behalf of one employer only.
- An issuer SHALL be an entity in at least one such federation, with a trust chain that resolves from its Entity Identifier to the trust anchor ([OpenID Federation], section 4). Its Entity Identifier SHALL be the `iss` of the attestations it issues.
- A Service Provider MAY be an Intermediate Entity of the federation ([OpenID Federation], section 1.2), with the issuers it operates as its Immediate Subordinates. The trust chain then runs from the employer's issuer through the Service Provider to the trust anchor. Otherwise, each issuer it operates is a subordinate of the trust anchor or of another intermediate, as the trust framework decides; so is the issuer of an employer that operates it itself. The issuers of one Service Provider MAY share its infrastructure and signing keys.
- A Service Provider SHALL NOT give the Entity Identifier of an employer's issuer to another employer, not even after the first one stops issuing, unless the other employer is its successor, for example after a merger. Relying Parties may have recorded the Entity Identifier as the employer's.
- The issuer SHALL publish an Entity Configuration at `/.well-known/openid-federation` under its Entity Identifier ([OpenID Federation], section 9), with `authority_hints` leading to the trust anchors. Its `metadata` SHALL include `openid_credential_issuer`, whose `jwks` contains the key that signs the attestation, identified by the `kid` of the attestation's JWT header. It SHOULD also include the same keys in `vc_issuer.jwks`, where [DIIP] looks for them.
- The issuer SHOULD add the `fed` claim to its attestations.

### 5.2 Who may issue

An issuer in a federation of [section 5.1](#51-trust-model) MAY issue attestations of this type on behalf of its employer if

- a Service Provider operates it and has accepted the employer as [section 4.1](#41-eligibility) requires. `employer_verification` is then `checked` or `verified`; or
- the employer operates it itself. `employer_verification` is then `self_attested`.

**The employer's name in the federation.** The issuer's immediate superior SHALL give the employer's legal name, as `employer_legal_name` carries it, in its Subordinate Statement about the issuer ([OpenID Federation], section 1.2). The name is the `organization_name` of the issuer's `federation_entity` metadata (sections 5.1.1 and 5.2.2), given either in the statement's `metadata` claim (section 3.1.1) or with the `value` operator of its `metadata_policy` (section 6.1.3.1.1). Either takes precedence over a name in the issuer's own Entity Configuration, which could claim any name. The superior SHALL give the name only after checking it: with the checks of [section 4.1](#41-eligibility) if it is the issuer's Service Provider, and otherwise as its trust framework requires at admission. Relying Parties compare the name with `employer_legal_name` ([section 4.5](#45-verification-by-a-relying-party)). When the employer's legal name changes, the superior changes it too, and the attestations that carry the old name are replaced ([section 6.3](#63-when-an-attestation-is-revoked)).

If an issuer is removed from a federation, or its superior stops vouching for it, its trust chain in that federation no longer resolves, and Relying Parties that trust only that federation reject its attestations, including those already issued.

### 5.3 Verifying the issuer

A Relying Party SHALL verify the attestation's signature with a key it has obtained through a valid trust chain from the issuer's Entity Identifier (`iss`), through any intermediates, to a trust anchor that it trusts for this attestation type ([OpenID Federation], section 10), and SHALL reject an attestation whose issuer has no such trust chain.

## 6 Validity and revocation

### 6.1 Validity period

An attestation is valid from `iat`, or from `nbf` if present, until `exp`. `exp` SHALL NOT be later than

- 12 months after `iat`, or
- the end of the day of `employment_end_date`, if the employment has a known end.

`position_end_date` doesn't limit `exp`, because the employment goes on. A change of title revokes the attestation ([section 6.3](#63-when-an-attestation-is-revoked)), so the `job_title` of a valid attestation is current. A Relying Party can't tell whether an attestation that doesn't disclose an end date has one, so it SHALL NOT conclude from a missing end date that there is none.

### 6.2 Revocation model

Every attestation SHALL carry a `status` claim referring to an [IETF Token Status List][Token Status List]. The status values are `0x00` (valid) and `0x01` (invalid, revoked). Suspension is not used. A revocation is final: a new attestation is issued instead.

The list SHALL be signed with a key of the issuer that its trust chain vouches for ([section 5.1](#51-trust-model)).

A status list SHALL have at least 2^17 (131 072) entries, and the issuer SHALL choose each attestation's index at random among the free indexes of the list. Valid and unused entries then look the same, so the list doesn't show how many attestations an issuer has issued. Issuers that publish the same signing key SHOULD share status lists, so that a list doesn't show how many attestations of one employer have been revoked either. Issuers MAY share a status list only if they publish the same signing key, because a Relying Party checks the list with the keys of the attestation's issuer.

### 6.3 When an attestation is revoked

Each deadline counts from the moment the issuer records or learns of the event.

| Event | Action | Decided by | Takes effect within |
| --- | --- | --- | --- |
| The employment ends before `exp` | Revoke | The employer | 24 hours |
| An attribute of the employee or the employer in the attestation changes | Revoke, and offer a new attestation | The employer, the register the attribute comes from, or for `employer_verification` the Service Provider | 3 business days |
| The employer stops using the Service Provider's service, or no longer passes the checks of [section 4.1](#41-eligibility) | Revoke every attestation issued on its behalf | The Service Provider | 3 business days |
| The attestation was issued with wrong data or to the wrong person | Revoke | The issuer or the employer | 24 hours |
| The issuer's signing key is compromised | Revoke every attestation signed with the key, and notify each federation the issuer belongs to as its trust framework requires | The issuer | 24 hours |
| The holder asks for revocation, or has lost the device | Revoke the attestations in question | The issuer, on the holder's request ([section 6.4](#64-revocation-at-the-holders-request)) | 3 business days |
| The issuer loses the right to issue this type | No revocation: its attestations fail verification once its trust chain ends ([section 5.2](#52-who-may-issue)) | The trust anchor, under its trust framework | When the trust chain ends |

An issuer that follows changes automatically, for example from the employer's user directory, SHALL check them at least once a day. It SHALL NOT revoke because the source can't be reached.

### 6.4 Revocation at the holder's request

The holder MAY ask the employer, or the Service Provider that operates the employer's issuer, to revoke attestations issued to them. The holder identifies themself as at issuance ([section 4.2](#42-identification-of-the-subject)), which doesn't depend on the lost device.

Deleting an attestation from a wallet doesn't revoke it.

### 6.5 Status publication

| Measure | Value |
| --- | --- |
| From a revocation decision to the published status | 1 hour |
| Maximum age of a status list an issuer publishes | 24 hours |
| Maximum age of a status list a Relying Party may rely on | 24 hours |

When a Relying Party can't fetch the status and holds no list that recent, it SHOULD NOT accept the attestation, because people leave jobs without notice to the Relying Party.

## 7 Compliance and change

### 7.1 Legal category and applicable law

- **Legal category:** non-qualified electronic attestation of attributes under the [European Digital Identity Regulation]. Registration in the catalogue of attestations is optional for this category ([EC TS11], section 4.1).
- **Applicable law:** no sector-specific law. National law on privacy in working life can restrict what an employer may process about its employees and pass on.

### 7.2 Catalogue record

The `SchemaMeta` record in [`schema-meta.json`](schema-meta.json) follows the data model of [EC TS11], Annex A.2.

| `SchemaMeta` field | Value | Defined in |
| --- | --- | --- |
| `version` | `0.2.0` | The table of versions |
| `attestationLoS` | `iso_18045_basic` | [Section 4.2](#42-identification-of-the-subject) |
| `bindingType` | `key` | [Section 4.3](#43-holder-binding) |
| `supportedFormats` | `dc+sd-jwt` | [Chapter 3](#3-attestation-encoding) |
| `schemaURIs` | `https://employee.digicredential.eu/credentials/0.1.0/EmployeeCredentialVCT.json` | [Section 3.2](#32-sd-jwt-vc-based-encoding) |
| `trustedAuthorities` | `openid_federation`, `https://findy.trustregistry.eu` | [Section 5.1](#51-trust-model). The trust anchors known to the Schema Provider; others can be added. |

### 7.3 Versions and changes

- This Rulebook is versioned *major.minor*. Versions before 1.0 are drafts; 1.0 is the first accepted version. The `version` of the catalogue record is the Rulebook version with a patch number.
- The type metadata is versioned with [Semantic Versioning](https://semver.org/), and each version has its own `vct` URL. A change that existing Relying Parties or wallets would misread needs a new major version (before 1.0.0, a new minor version): removing or renaming a claim, changing its meaning or encoding, or making an optional claim mandatory. A new optional claim or label needs a new minor version, and a fix to a text a new patch version. Changes to the rules alone need only a new Rulebook version.
- Changes are proposed through the contact address above and decided by the Schema Provider.
- Attestations of a superseded type version stay valid and verifiable until they expire or are revoked. Earlier Rulebook versions stay published at their URLs.

## 8 References

| Reference | Description |
| --- | --- |
| [ARF] | [EUDI Wallet Architecture and Reference Framework](https://eudi.dev/latest/) |
| [Topic 12] | [ARF Annex 2, Topic 12: Attestation Rulebooks](https://eudi.dev/latest/annexes/annex-2/annex-2.02-high-level-requirements-by-topic/) |
| [European Digital Identity Regulation] | [Regulation (EU) No 910/2014, as amended by Regulation (EU) 2024/1183](https://eur-lex.europa.eu/eli/reg/2014/910/oj/eng) |
| [EC TS11] | [EC TS11, Specification of interfaces and formats for the catalogue of attributes and the catalogue of attestations](https://github.com/eu-digital-identity-wallet/eudi-doc-standards-and-technical-specifications/blob/main/docs/technical-specifications/ts11-interfaces-and-formats-for-catalogue-of-attributes-and-catalogue-of-schemes.md) |
| [ETSI TS 119 472-1] | [ETSI TS 119 472-1 V1.2.1 (2026-02), Profiles for Electronic Attestation of Attributes; Part 1: General requirements](https://www.etsi.org/deliver/etsi_ts/119400_119499/11947201/01.02.01_60/ts_11947201v010201p.pdf) |
| [ETSI EN 319 412-1] | [ETSI EN 319 412-1, Certificate Profiles; Part 1: Overview and common data structures](https://www.etsi.org/deliver/etsi_en/319400_319499/31941201/) |
| [E.164] | [ITU-T E.164, The international public telecommunication numbering plan](https://www.itu.int/rec/T-REC-E.164/) |
| [VCT] | [Employee credential SD-JWT VC Type Metadata, 0.1.0](https://employee.digicredential.eu/credentials/0.1.0/EmployeeCredentialVCT.json) |
| [SD-JWT VC] | [IETF, SD-JWT-based Verifiable Credentials](https://datatracker.ietf.org/doc/draft-ietf-oauth-sd-jwt-vc/) |
| [HAIP] | [OpenID4VC High Assurance Interoperability Profile 1.0](https://openid.net/specs/openid4vc-high-assurance-interoperability-profile-1_0.html) |
| [OpenID4VCI] | [OpenID for Verifiable Credential Issuance 1.0](https://openid.net/specs/openid-4-verifiable-credential-issuance-1_0.html) |
| [OpenID4VP] | [OpenID for Verifiable Presentations 1.0](https://openid.net/specs/openid-4-verifiable-presentations-1_0.html) |
| [OpenID Federation] | [OpenID Federation 1.0](https://openid.net/specs/openid-federation-1_0.html) |
| [DIIP] | [Decentralized Identity Interop Profile (DIIP)](https://fidescommunity.github.io/DIIP/) |
| [Token Status List] | [IETF, Token Status List](https://datatracker.ietf.org/doc/draft-ietf-oauth-status-list/) |
| [OIDC] | [OpenID Connect Core 1.0](https://openid.net/specs/openid-connect-core-1_0.html) |
| [RFC 3339] | [Date and Time on the Internet: Timestamps](https://www.rfc-editor.org/rfc/rfc3339) |
| [RFC 7519] | [JSON Web Token (JWT)](https://www.rfc-editor.org/rfc/rfc7519) |
| [RFC 7518] | [JSON Web Algorithms (JWA)](https://www.rfc-editor.org/rfc/rfc7518) |
| [RFC 7800] | [Proof-of-Possession Key Semantics for JWTs](https://www.rfc-editor.org/rfc/rfc7800) |
| [W3C SRI] | [Subresource Integrity](https://www.w3.org/TR/sri/) |

[ARF]: https://eudi.dev/latest/
[Topic 12]: https://eudi.dev/latest/annexes/annex-2/annex-2.02-high-level-requirements-by-topic/
[European Digital Identity Regulation]: https://eur-lex.europa.eu/eli/reg/2014/910/oj/eng
[EC TS11]: https://github.com/eu-digital-identity-wallet/eudi-doc-standards-and-technical-specifications/blob/main/docs/technical-specifications/ts11-interfaces-and-formats-for-catalogue-of-attributes-and-catalogue-of-schemes.md
[ETSI TS 119 472-1]: https://www.etsi.org/deliver/etsi_ts/119400_119499/11947201/01.02.01_60/ts_11947201v010201p.pdf
[ETSI EN 319 412-1]: https://www.etsi.org/deliver/etsi_en/319400_319499/31941201/
[E.164]: https://www.itu.int/rec/T-REC-E.164/
[VCT]: https://employee.digicredential.eu/credentials/0.1.0/EmployeeCredentialVCT.json
[SD-JWT VC]: https://datatracker.ietf.org/doc/draft-ietf-oauth-sd-jwt-vc/
[HAIP]: https://openid.net/specs/openid4vc-high-assurance-interoperability-profile-1_0.html
[OpenID4VCI]: https://openid.net/specs/openid-4-verifiable-credential-issuance-1_0.html
[OpenID4VP]: https://openid.net/specs/openid-4-verifiable-presentations-1_0.html
[OpenID Federation]: https://openid.net/specs/openid-federation-1_0.html
[DIIP]: https://fidescommunity.github.io/DIIP/
[Token Status List]: https://datatracker.ietf.org/doc/draft-ietf-oauth-status-list/
[OIDC]: https://openid.net/specs/openid-connect-core-1_0.html
[RFC 3339]: https://www.rfc-editor.org/rfc/rfc3339
[RFC 7519]: https://www.rfc-editor.org/rfc/rfc7519
[RFC 7518]: https://www.rfc-editor.org/rfc/rfc7518
[RFC 7800]: https://www.rfc-editor.org/rfc/rfc7800
[W3C SRI]: https://www.w3.org/TR/sri/
