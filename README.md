<p align="center"><img src="assets/banner.svg" alt="Genesis Card Kit — CRIPTOGRAFIA, a Sec/AI-first company" width="100%"></p>

<p align="center">
  <a href="https://criptografia.app"><img src="https://raw.githubusercontent.com/criptografia-app/www.criptografia.app/main/assets/img/logo-turing.png" alt="CRIPTOGRAFIA logo" width="84"></a>
</p>

<h1 align="center">Genesis Card Kit</h1>

<p align="center"><strong>Cold storage you can hold. Setup you can follow. EN + PT.</strong><br>
Onboarding kit for the Genesis Card EVM cold-wallet: guides, safety rules, printable checklist and a validator. No real keys anywhere in this repo.</p>

<p align="center"><img alt="status: beta · pre-revenue" src="https://img.shields.io/badge/status-beta%20%C2%B7%20pre-revenue-e09040?style=flat-square&labelColor=04060a"> <img alt="card: R$ 49,90" src="https://img.shields.io/badge/card-R%24%2049%2C90-ff7ac6?style=flat-square&labelColor=04060a"> <img alt="guides: EN + PT" src="https://img.shields.io/badge/guides-EN%20%2B%20PT-F7C948?style=flat-square&labelColor=04060a"> <img alt="custody: self · sealed" src="https://img.shields.io/badge/custody-self%20%C2%B7%20sealed-19f59a?style=flat-square&labelColor=04060a"> <img alt="license: MIT" src="https://img.shields.io/badge/license-MIT-c8a448?style=flat-square&labelColor=04060a"></p>

<p align="center">
  <a href="https://criptografia.app"><strong>criptografia.app</strong></a> ·
  <a href="mailto:marco@criptografia.app">marco@criptografia.app</a> ·
  <a href="https://github.com/criptografia-app">github.com/criptografia-app</a>
</p>

---

## Why this exists

|  |  |
|---|---|
| **Step-by-step** | MetaMask import, verify address, test small first |
| **Safety first** | read before breaking the seal — seal opened = no return |
| **Checklist** | printable HTML + Python validator |
| **Family / company** | checklists for gifting and treasury basics |

```mermaid
flowchart LR
    A["Sealed card"] --> B["Read safety rules"] --> C["Import & verify"] --> D["Test small"] --> E["Cold storage"]
    style A fill:#04060a,stroke:#F7C948,color:#f5efe0
    style C fill:#0e0c07,stroke:#ff7ac6,color:#f5efe0
    style E fill:#04060a,stroke:#19f59a,color:#f5efe0
```


> **Status: beta, pre-revenue.** CRIPTOGRAFIA makes no traction claims. This kit
> contains **no real keys and no real addresses** — every example is a clearly
> fake placeholder. Marco / CRIPTOGRAFIA never hold your keys: the card is
> self-custody, and whoever holds the card's private key controls the funds.

Onboarding kit for the **Genesis Card**, a physical EVM cold-wallet card by
CRIPTOGRAFIA: setup guides (EN + PT), family/company checklists, safety rules,
a printable checklist, and a small Python validator so you can check your
setup is complete before moving real value.

---

## 🇬🇧 English

### What's inside

| File | Purpose |
| --- | --- |
| `docs/setup-guide-en.md` | Step-by-step setup: MetaMask import via QR, verify address, test small amount first |
| `docs/setup-guide-pt.md` | Guia de configuração passo a passo (PT) |
| `docs/safety-rules.md` | Safety rules EN + PT — read before breaking the seal |
| `docs/pricing-and-kit.md` | Pricing card + the kit with 30-min setup call |
| `checklist.html` | Printable checklist (open in a browser, tick, print) |
| `checklist.py` | Python checklist validator (no dependencies) |
| `examples/sample-checklist.json` | Clearly fake sample checklist to validate against |

### Quickstart

1. Read `docs/safety-rules.md` **before** opening the seal.
2. Follow `docs/setup-guide-en.md`.
3. Track progress in `checklist.html`, or validate a JSON checklist:

```bash
python3 checklist.py examples/sample-checklist.json
python3 -m unittest discover -s tests -v
```

### Pricing (own channel)

- **Genesis Card: R$ 49,90** via CRIPTOGRAFIA's own channel (site / WhatsApp Pix).
  Buyer pays shipping. Marketplace prices are higher because channel fees are
  added on top — Marco receives R$ 49,90 in full.
- **Kit + 30-min setup call:** card plus a guided 30-minute setup call with
  Marco — ask for current availability and price via the site or WhatsApp.
- Crypto-loaded cards are sold **only** through CRIPTOGRAFIA's own channel;
  marketplaces get empty cards only.
- **Seal opened = no return / no warranty** (you have seen the private key).

### Get yours / book the setup call

- Site: <https://criptografia.app>
- WhatsApp / contact: via <https://criptografia.app> (WhatsApp CTA on the site)
- Email: <marco@criptografia.app>

---

## 🇧🇷 Português

### O que tem aqui

| Arquivo | Para quê |
| --- | --- |
| `docs/setup-guide-pt.md` | Configuração passo a passo: importar no MetaMask via QR, verificar o endereço, testar com valor pequeno primeiro |
| `docs/setup-guide-en.md` | Setup guide (EN) |
| `docs/safety-rules.md` | Regras de segurança PT + EN — leia antes de romper o lacre |
| `docs/pricing-and-kit.md` | Preço + kit com chamada de configuração de 30 min |
| `checklist.html` | Checklist imprimível (abra no navegador, marque, imprima) |
| `checklist.py` | Validador de checklist em Python (sem dependências) |
| `examples/sample-checklist.json` | Exemplo claramente fictício para validar |

### Comece aqui

1. Leia `docs/safety-rules.md` **antes** de abrir o lacre.
2. Siga `docs/setup-guide-pt.md`.
3. Acompanhe pelo `checklist.html` ou valide um checklist JSON:

```bash
python3 checklist.py examples/sample-checklist.json
python3 -m unittest discover -s tests -v
```

### Preço (canal próprio)

- **Genesis Card: R$ 49,90** pelo canal próprio da CRIPTOGRAFIA (site / WhatsApp
  Pix). Frete por conta do comprador. Nos marketplaces o preço é maior porque
  as taxas do canal entram por cima — o Marco recebe os R$ 49,90 integrais.
- **Kit + chamada de configuração de 30 min:** cartão + chamada guiada de
  30 minutos com o Marco — consulte disponibilidade e preço pelo site ou WhatsApp.
- Cartões carregados com cripto só pelo canal próprio da CRIPTOGRAFIA;
  marketplaces recebem apenas cartões vazios.
- **Lacre aberto = sem devolução / sem garantia** (você viu a chave privada).

### Peça o seu / agende a chamada

- Site: <https://criptografia.app>
- WhatsApp / contato: pelo <https://criptografia.app> (botão de WhatsApp no site)
- E-mail: <marco@criptografia.app>

---

---

## Work with CRIPTOGRAFIA

> **Genesis Card **R$49,90** via our own channel (buyer pays shipping) + optional 30-min guided setup call.**

**CRIPTOGRAFIA is a Sec/AI-first company** — security for AI agents and
post-quantum migration. Cryptography is our wedge, inside the security budget.

|  |  |
|---|---|
| 🌐 Site | [criptografia.app](https://criptografia.app) |
| ✉️ Email | [marco@criptografia.app](mailto:marco@criptografia.app) |
| 🔎 Diagnosis | PQC / agent-security diagnosis from **US$400** |

## The Sec/AI-first family

| Repo | What it does |
|---|---|
| [pqc-scan](https://github.com/criptografia-app/pqc-scan) | PQC inventory Action |
| [agent-guardrails](https://github.com/criptografia-app/agent-guardrails) | agent/MCP config scan |
| [mcp-audit](https://github.com/criptografia-app/mcp-audit) | MCP blast-radius audit |
| [agent-pentest](https://github.com/criptografia-app/agent-pentest) | authorized agent pentest |
| [token-usage](https://github.com/criptografia-app/token-usage) | LLM cost + budget gate |
| [prompt-injection-suite](https://github.com/criptografia-app/prompt-injection-suite) | injection test suite |
| [private-desk-lite](https://github.com/criptografia-app/private-desk-lite) | fail-closed policy engine |
| [pqc-roadmap](https://github.com/criptografia-app/pqc-roadmap) | PQC migration roadmap |
| [secops-panel](https://github.com/criptografia-app/secops-panel) | SecOps dashboard demo |
| [genesis-card-kit](https://github.com/criptografia-app/genesis-card-kit) | cold-storage onboarding | ← **you are here**

## Honest status

Beta, pre-revenue, building in public. No clients or traction claimed, no
certifications claimed. Findings are leads for human review — not a guarantee
of safety and not a compliance certificate.

## License

MIT — see [LICENSE](LICENSE).

<p align="center">
  <a href="https://criptografia.app"><img src="https://raw.githubusercontent.com/criptografia-app/www.criptografia.app/main/assets/img/logo-turing.png" alt="CRIPTOGRAFIA" width="44"></a><br>
  <sub><strong>CRIPTOGRAFIA</strong> · Sec/AI-first · security that can't lose your sats</sub>
</p>
