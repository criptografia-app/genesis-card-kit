# Genesis Card — Setup Guide (EN)

> Read [safety-rules.md](safety-rules.md) **before** breaking the seal.
> Marco / CRIPTOGRAFIA do **not** hold your keys and cannot recover funds for you.
> Every address in this guide is a clearly fake placeholder, e.g.
> `0xDEMO000000000000000000000000000000000000` (invalid on purpose). There are
> no private-key examples here, and there never will be — never type, photograph
> or share a real one.

## What you need

- Your Genesis Card, seal still intact
- A phone with MetaMask installed (official app only)
- A quiet, private place — no cameras, no screen-sharing, nobody watching
- A small test amount of the network's native coin for gas + a tiny transfer

## Step 0 — Inspect before opening

1. Confirm the seal is intact and shows no signs of tampering. If it looks
   opened or damaged, **stop** and contact CRIPTOGRAFIA via
   <https://criptografia.app> before using the card.
2. Note the public address printed on the card front. That address is safe to
   share; the private key under the seal is not.

## Step 1 — Watch-only first (recommended)

1. In MetaMask, add the card's public address as a watch-only / view-only
   account if your version supports it.
2. Verify the address matches the card character-for-character — first 6 and
   last 4 characters at minimum, full string if you can.
3. This lets you check balances without ever exposing the private key.

## Step 2 — Import via QR (only when you need to spend)

Importing puts the private key on your phone, which makes that phone a hot
wallet for this account. Do it only when you actually need to transact, in
private, and consider moving funds to a fresh card afterwards.

1. Break the seal in private. **Never photograph the back of the card.**
2. In MetaMask: account menu → **Import account** → scan the QR code on the card.
   Prefer QR scanning over typing — typing invites typos and clipboard malware.
3. After import, compare the account address MetaMask shows with the address
   printed on the card front. They must match exactly. If they don't, stop and
   do not send anything.
4. Never paste the private key into a website, chat, note app or cloud document.
   No legitimate support agent — including CRIPTOGRAFIA — will ever ask for it.

## Step 3 — Test with a small amount first

1. Send a **tiny** amount (a few reais' worth) to the card address.
2. Wait for confirmation and check it arrived at the exact address.
3. Send a tiny amount back out to prove you control the key and gas works.
4. Only after both directions succeed should you move real value.

## Step 4 — Store it like cash

- Keep the card somewhere fire- and water-resistant, away from the phone you
  imported it into.
- Tell one trusted person where it is and what it is — without showing the back.
- For family/company use, complete the checklist in
  [../checklist.html](../checklist.html) and validate it with `checklist.py`.

## Troubleshooting

| Problem | What to do |
| --- | --- |
| Seal looks tampered | Don't use it. Contact CRIPTOGRAFIA via criptografia.app |
| Imported address ≠ card front | Stop. Do not fund it. Re-check you scanned the right card |
| Test amount didn't arrive | Check network/chain selection and the exact address on a block explorer |
| Someone asks for your private key | It's a scam. Always. Even if they claim to be support |
| Lost card / exposed key | Move funds to a new wallet immediately; the old key is compromised |

## Help

Book the 30-min guided setup call via <https://criptografia.app> (WhatsApp CTA
on the site) or email <marco@criptografia.app>. On the call, Marco guides you
through the steps — you scan and confirm everything yourself, and your private
key is never shown on camera or shared.
