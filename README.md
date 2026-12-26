<p align="center"><img src="assets/banner.svg" alt="Genesis Card Kit — CRIPTOGRAFIA, a Sec/AI-first company" width="100%"></p>

<p align="center">
  <a href="https://criptografia.app"><img src="https://raw.githubusercontent.com/criptografia-app/www.criptografia.app/main/assets/img/logo-turing.png" alt="CRIPTOGRAFIA logo" width="84"></a>
</p>

<h1 align="center">Genesis Card Kit</h1>

<p align="center"><strong>Cold storage you can hold. Setup you can follow. EN + PT.</strong><br>
Onboarding kit for the Genesis Card EVM cold-wallet card: bilingual guides, safety rules, a printable checklist and a Python validator. <strong>No real keys, no real addresses — fake placeholders only.</strong></p>

<p align="center"><a href="https://github.com/criptografia-app/genesis-card-kit/actions/workflows/ci.yml"><img alt="CI" src="https://github.com/criptografia-app/genesis-card-kit/actions/workflows/ci.yml/badge.svg"></a> <img alt="status: beta, pre-revenue" src="https://img.shields.io/badge/status-beta%20%C2%B7%20pre--revenue-e09040?style=flat-square&labelColor=04060a"> <img alt="card: R$ 49,90 own channel" src="https://img.shields.io/badge/card-R%24%2049%2C90%20own%20channel-F7C948?style=flat-square&labelColor=04060a"> <img alt="guides: EN + PT" src="https://img.shields.io/badge/guides-EN%20%2B%20PT-F7C948?style=flat-square&labelColor=04060a"> <img alt="custody: self, sealed" src="https://img.shields.io/badge/custody-self%20%C2%B7%20sealed-19f59a?style=flat-square&labelColor=04060a"> <img alt="license: MIT" src="https://img.shields.io/badge/license-MIT-c8a448?style=flat-square&labelColor=04060a"></p>

<p align="center">
  <a href="https://criptografia.app"><strong>criptografia.app</strong></a> ·
  <a href="mailto:marco@criptografia.app">marco@criptografia.app</a> ·
  <a href="https://github.com/criptografia-app">github.com/criptografia-app</a>
</p>

---

> **Status: beta, pre-revenue.** CRIPTOGRAFIA makes no traction claims. This
> kit contains **no real keys and no real addresses** — every example is a
> clearly fake placeholder (e.g. `0xDEMO000000000000000000000000000000000000`,
> invalid on purpose). Marco / CRIPTOGRAFIA never hold your keys: the card is
> self-custody, whoever holds the private key controls the funds, and nobody
> can recover them for you. **Seal opened = no return / no warranty** — you
> have seen the private key.

## Contents

- [Why this exists](#why-this-exists) · [Quickstart](#quickstart-under-30-seconds) ·
  [Example output](#example-output-real-run) · [Features](#features) ·
  [Checklist format](#checklist-format--configuration) · [How it works](#how-it-works) ·
  [Safety rules](#safety-rules-the-short-version) · [Roadmap](#roadmap) · [FAQ](#faq) ·
  [Pricing & CTA](#pricing--get-yours) · [Português](#-português) ·
  [The family](#the-secaifirst-family) · [License](#license)

## Why this exists

A cold-wallet card is only as safe as the setup around it. The failure modes
are human, not cryptographic:

- **Breaking the seal before reading the rules** — then photographing the
  back "just for backup", which *is* copying the private key.
- **Funding an unverified address** — one wrong character and the money is
  gone, with no undo on-chain.
- **Moving real value before a test** — never proving, in both directions,
  that you control the key and gas works.
- **Gifting or treasury use with no record** — nobody else knows where the
  card is, or what was agreed.

This kit turns setup into a checklist you can follow, print, and validate —
in English and Portuguese — before real value moves.

## Quickstart (under 30 seconds)

```bash
git clone https://github.com/criptografia-app/genesis-card-kit.git
cd genesis-card-kit
python3 checklist.py examples/sample-checklist.json
```

That validates the bundled, clearly fake sample checklist. Then, with a real
card in hand:

1. Read [`docs/safety-rules.md`](docs/safety-rules.md) **before** opening the seal.
2. Follow [`docs/setup-guide-en.md`](docs/setup-guide-en.md) (or
   [`docs/setup-guide-pt.md`](docs/setup-guide-pt.md)).
3. Track progress in `checklist.html` (open in a browser, tick, print), or
   validate your own JSON checklist with `checklist.py`.
4. Run the tests: `python3 -m unittest discover -s tests -v`

Python 3.9+, no dependencies.

## Example output (real run)

Actual output from running the validator on the bundled sample — not a mockup:

```console
$ python3 checklist.py examples/sample-checklist.json
✓ Checklist complete: all required Genesis Card safety steps acknowledged.
  Reminder: Marco / CRIPTOGRAFIA do not hold your keys — self-custody, no recovery.
```

Flip two required steps to `false` in a copy of the sample and it refuses,
naming exactly what is missing (exit code `1`):

```console
$ python3 checklist.py my-checklist.json
✗ Checklist INCOMPLETE / UNSAFE (2 problem(s)):
  - steps.safety_rules_read: not completed (must be true)
  - steps.test_amount_sent: not completed (must be true)
```

And the test suite, as run against this repo:

```console
$ python3 -m unittest discover -s tests -v
Ran 6 tests in 0.095s

OK
```

## Features

| Feature | What it does | Why it matters |
|---|---|---|
| Setup guides EN + PT | Inspect seal → watch-only first → import via QR only when spending → test small, both directions → store like cash | The order of operations *is* the security |
| Safety rules EN + PT | 8 rules, read before breaking the seal | Prevents the irreversible mistakes |
| Printable checklist (`checklist.html`) | Tick, print, keep with the card; live progress count | Works for family/company handover, no account needed |
| Validator (`checklist.py`) | Checks all required steps; **refuses** files containing anything private-key-shaped (64-hex) or seed-phrase-like | A checklist must never become a key backup |
| Family/company contexts | `personal` / `family` / `company`; company requires a named second approver | Gifting and treasury basics, not just solo use |
| Fake placeholders only | Sample holder/address are explicitly fake | Safe to share, screenshot and teach from |

## Checklist format / configuration

The validator takes one JSON file. Copy `examples/sample-checklist.json` and
edit — **never put a real private key or seed phrase in it**; the validator
rejects private-key-shaped values outright rather than guessing.

| Field | Type | Required | Notes |
|---|---|---|---|
| `holder` | string | yes | Name or role, e.g. `family` / `company treasury` — not a key, ever |
| `context` | `personal` \| `family` \| `company` | yes | `company` also requires `company_second_approver_named` |
| `card_address_placeholder` | string | no | Public address only if you wish; the sample's is a fake placeholder |
| `steps.*` | boolean | see below | Unknown step names are flagged as typos |

Required steps (must be `true`): `seal_inspected_intact`,
`safety_rules_read`, `address_verified`, `watch_only_added`,
`test_amount_sent`, `test_amount_received_back`, `storage_location_chosen`,
`trusted_person_informed`, `understands_no_return_after_seal_opened`,
`understands_self_custody_no_key_recovery`.

Optional steps (reported, never blocking — except the company approver rule
above): `setup_call_booked`, `company_second_approver_named`.

Exit codes: `0` = complete & safe · `1` = incomplete/invalid ·
`2` = usage/IO error.

| File | Purpose |
|---|---|
| `docs/setup-guide-en.md` | Step-by-step setup (EN): MetaMask import via QR, verify address, test small first |
| `docs/setup-guide-pt.md` | Guia de configuração passo a passo (PT) |
| `docs/safety-rules.md` | Safety rules EN + PT — read before breaking the seal |
| `docs/pricing-and-kit.md` | Card + kit pricing, EN + PT |
| `checklist.html` | Printable checklist (PT/EN, open in a browser, tick, print) |
| `checklist.py` | Checklist validator, no dependencies, Python 3.9+ |
| `examples/sample-checklist.json` | Clearly fake sample to validate against |
| `tests/test_checklist.py` | 6 tests: sample passes, missing step, key-shaped refusal, company approver, unknown step, CLI exit 0 |
| `assets/banner.svg` | README banner (ink/gold) |

## How it works

```mermaid
flowchart LR
    A["Sealed card"] --> B["Read safety rules<br/>(before the seal)"]
    B --> C["Watch-only + verify<br/>address char-by-char"]
    C --> D["Test small,<br/>both directions"]
    D --> E["Validate checklist"]
    E --> F["Cold storage:<br/>store like cash"]
    style A fill:#04060a,stroke:#F7C948,color:#f5efe0
    style C fill:#0e0c07,stroke:#F7C948,color:#f5efe0
    style F fill:#04060a,stroke:#19f59a,color:#f5efe0
```

Importing via QR is deliberately *not* step one: scanning the key into
MetaMask makes that phone a hot wallet for the account. Watch-only first,
import only when you need to spend, in private — and consider a fresh card
afterwards.

## Safety rules (the short version)

Full text EN + PT in [`docs/safety-rules.md`](docs/safety-rules.md). The
non-negotiables:

1. **Never photograph the back of the card.** A photo of the private key is
   the private key.
2. **Seal opened = no return, no warranty.** Check the seal is intact before
   opening; if it looks tampered, don't use the card — contact CRIPTOGRAFIA.
3. **Marco / CRIPTOGRAFIA do not hold your keys** and will never ask for your
   private key or seed phrase. Anyone who asks is a scammer.
4. **Verify the address** character-for-character before funding.
5. **Test with a small amount first**, in both directions.
6. **Lost card or exposed key = move funds immediately** to a new wallet.
   There is no undo on-chain.

## Roadmap

- **Now** — EN + PT guides, printable checklist, validator with
  key-shaped-value refusal; Genesis Card (EVM) at R$ 49,90 via own channel.
- **Next** — kit + 30-min guided setup call as the standard onboarding path;
  family/company checklist refinements from real setups.
- **Later** — Bitcoin version of the card is planned (production is not
  funded yet — no date promised, honestly).

## Research alignment — Anthropic `crypto-notes`

In December 2026 Anthropic published
[`crypto-notes`](https://github.com/anthropics/crypto-notes), a public set of
cryptography research notes (rough, unpolished, CC0/MIT). We track it because
it works on exactly the problems CRIPTOGRAFIA builds for: post-quantum
signatures, threshold signing, and what happens to custody when the
cryptography changes underneath it.

**Honest framing:** the constructions below are *research we align our
roadmap with* — they are **not implemented in this tool today**, and nothing
here is an endorsement by Anthropic. Where a note maps to something this
tool already does, we say so; where it is future work, we say that too.

The Genesis Card is a sealed EVM cold-wallet card today; a Bitcoin
version is planned but **not funded yet** (see Roadmap). Two
`crypto-notes` threads bear directly on where cold storage goes:

- [000011 — Bitcoin cryptography upgrade](https://github.com/anthropics/crypto-notes/blob/main/notes/000011-bitcoin-upgrade/README.md) — a
  design for a Bitcoin output with an everyday ECC leaf and a
  post-quantum backup leaf (SHRINCS, hash-based), plus a tripwire that
  disables the classical path. For a physical card whose key may sit in a
  drawer for years, this is exactly the question that matters: what
  happens to a sealed key when the cryptography under it is deprecated?
  The kit's guides will track this design as it matures; **the current
  card is classical EVM and makes no post-quantum claim.**
- [000009 — Hash-based PPSS](https://github.com/anthropics/crypto-notes/blob/main/notes/000009-hash-based-ppss/README.md) and
  [000096 — Shamir secret sharing, leakage-resilient](https://github.com/anthropics/crypto-notes/blob/main/notes/000096-shamir-prime-field-leakage-resilient/README.md)
  — proactive / leakage-resilient secret sharing: splitting a backup so
  that losing or leaking one share does not lose the funds. That is the
  research basis for the family/company backup checklists in this kit —
  today those are procedural (who holds what, recorded where), not a
  cryptographic sharing implementation.

What is true today: bilingual guides, a printable checklist, and a
validator that refuses key-shaped input. No real keys, no real addresses,
seal opened = no return. The notes above inform the roadmap; they are not
features of the card you can buy today.

## FAQ

**Does CRIPTOGRAFIA hold or recover my keys?**
No. Self-custody means exactly that: Marco / CRIPTOGRAFIA cannot move, freeze
or recover your funds, and will never ask for your private key or seed phrase.

**Can I return the card after opening the seal?**
No — seal opened = no return / no warranty, because you have seen the
private key and the card can never be resold. Inspect the seal first; if it
looks tampered, don't open it and contact us.

**Why does the validator reject a 64-hex string?**
Because that is the shape of a private key, and a checklist file must never
become a key backup. It refuses by shape rather than guessing — even an
all-zeros fake is rejected, and the tests prove it.

**Is importing into MetaMask safe?**
It makes that phone a hot wallet for the account. Prefer watch-only for
balance checks, import via QR only when you need to spend, in private, and
consider moving funds to a fresh card afterwards. Never type or paste the
key into a website, chat or cloud note.

**Crypto-loaded or empty card?**
Crypto-loaded cards are sold only through CRIPTOGRAFIA's own channel;
marketplaces receive empty cards only.

**What if I lose the card?**
If the key may be exposed, move funds to a new wallet immediately — whoever
has the key owns the funds. If it is simply lost with the seal intact, the
funds are only reachable with that key; there is no recovery. That is the
trade-off of self-custody, stated plainly.

## Pricing & get yours

| Item | Price | Notes |
|---|---|---|
| Genesis Card (own channel) | **R$ 49,90** | Site / WhatsApp Pix, promo from R$ 100; buyer pays shipping |
| Genesis Card (marketplaces) | Higher | Channel fees added on top; Marco still receives R$ 49,90 in full; empty cards only |
| Kit + 30-min setup call | Ask via site/WhatsApp | Card + guided 30-min setup call with Marco — you scan and confirm everything yourself; your key is never shown on camera or shared |
| This onboarding kit (guides, checklist, validator) | Free, MIT | This repo |

> **Genesis Card R$ 49,90 via our own channel (buyer pays shipping) +
> optional 30-min guided setup call.**

**CRIPTOGRAFIA is a Sec/AI-first company** — security for AI agents and
post-quantum migration. Cryptography is our wedge, inside the security budget.

|  |  |
|---|---|
| 🌐 Site | [criptografia.app](https://criptografia.app) (WhatsApp CTA on the site) |
| ✉️ Email | [marco@criptografia.app](mailto:marco@criptografia.app) |
| 🔎 Diagnosis | PQC / agent-security diagnosis from **US$400** |

---

## 🇧🇷 Português

**Cold storage que você segura na mão. Configuração que dá pra seguir.**

Kit de onboarding do **Genesis Card**, cartão físico de cold wallet EVM da
CRIPTOGRAFIA: guias PT + EN, regras de segurança, checklist imprimível e um
validador em Python — para você confirmar que a configuração está completa
antes de mover valor de verdade. **Nenhuma chave real, nenhum endereço real:
só exemplos claramente fictícios.** O Marco / a CRIPTOGRAFIA não guardam suas
chaves: autocustódia, sem recuperação. **Lacre aberto = sem devolução / sem
garantia** (você viu a chave privada).

### Comece aqui (menos de 30 segundos)

```bash
git clone https://github.com/criptografia-app/genesis-card-kit.git
cd genesis-card-kit
python3 checklist.py examples/sample-checklist.json
```

1. Leia [`docs/safety-rules.md`](docs/safety-rules.md) **antes** de abrir o lacre.
2. Siga [`docs/setup-guide-pt.md`](docs/setup-guide-pt.md): inspecione o lacre,
   primeiro só observação (watch-only), verifique o endereço caractere por
   caractere, importe via QR só quando precisar gastar, teste com valor
   pequeno nos dois sentidos, guarde como dinheiro vivo.
3. Acompanhe pelo `checklist.html` (abra no navegador, marque, imprima) ou
   valide seu checklist JSON com `checklist.py` — ele recusa qualquer arquivo
   com algo no formato de chave privada. Nunca coloque uma chave real num
   arquivo.
4. Testes: `python3 -m unittest discover -s tests -v`

### Preço (canal próprio)

| Item | Preço | Observações |
|---|---|---|
| Genesis Card (canal próprio) | **R$ 49,90** | Site / WhatsApp Pix, promoção de R$ 100; frete por conta do comprador |
| Genesis Card (marketplaces) | Maior | Taxas do canal por cima; o Marco recebe os R$ 49,90 integrais; só cartões vazios |
| Kit + chamada de configuração de 30 min | Consulte pelo site/WhatsApp | Cartão + chamada guiada de 30 min com o Marco; você escaneia e confirma tudo sozinho, sua chave nunca aparece na câmera |
| Este kit (guias, checklist, validador) | Grátis, MIT | Este repositório |

Cartões carregados com cripto só pelo canal próprio da CRIPTOGRAFIA;
marketplaces recebem apenas cartões vazios. **Lacre aberto = sem devolução /
sem garantia.**

### Peça o seu / agende a chamada

- Site: [criptografia.app](https://criptografia.app) (botão de WhatsApp no site)
- E-mail: [marco@criptografia.app](mailto:marco@criptografia.app)

---

## The Sec/AI-first family

| Repo | What it does |
|---|---|
| [pqc-scan](https://github.com/criptografia-app/pqc-scan) | Where is your quantum-vulnerable cryptography hiding? PQC inventory |
| [agent-guardrails](https://github.com/criptografia-app/agent-guardrails) | Agent/MCP config scan — a prompt injection only needs the permissions you already gave |
| [mcp-audit](https://github.com/criptografia-app/mcp-audit) | What can your MCP servers actually touch? Blast-radius audit |
| [agent-pentest](https://github.com/criptografia-app/agent-pentest) | Test your agent like an attacker — authorized, scoped, repeatable |
| [token-usage](https://github.com/criptografia-app/token-usage) | Which agent, feature or PR burned the budget? LLM cost + budget gate |
| [prompt-injection-suite](https://github.com/criptografia-app/prompt-injection-suite) | Does your agent obey planted instructions? Find out in CI |
| [private-desk-lite](https://github.com/criptografia-app/private-desk-lite) | A seatbelt for agents that move money — fail-closed policy engine |
| [pqc-roadmap](https://github.com/criptografia-app/pqc-roadmap) | From crypto inventory to a phased post-quantum migration plan |
| [secops-panel](https://github.com/criptografia-app/secops-panel) | Logs, token costs, anomalies and API keys — one panel (static demo) |
| [genesis-card-kit](https://github.com/criptografia-app/genesis-card-kit) | Cold storage you can hold — Genesis Card onboarding, EN + PT | ← **you are here**

## Honest status

Beta, pre-revenue, building in public. No clients or traction claimed, no
certifications claimed. This kit is guidance and a checklist — not a
guarantee of safety, not a compliance certificate, and not custody: your
keys, your funds, your responsibility.

## License

MIT — see [LICENSE](LICENSE).

<p align="center">
  <a href="https://criptografia.app"><img src="https://raw.githubusercontent.com/criptografia-app/www.criptografia.app/main/assets/img/logo-turing.png" alt="CRIPTOGRAFIA" width="44"></a><br>
  <sub><strong>CRIPTOGRAFIA</strong> · Sec/AI-first · security that can't lose your sats</sub>
</p>
