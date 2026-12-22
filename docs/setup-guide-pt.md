# Genesis Card — Guia de Configuração (PT)

> Leia [safety-rules.md](safety-rules.md) **antes** de romper o lacre.
> O Marco / a CRIPTOGRAFIA **não** guardam suas chaves e não conseguem recuperar
> seus fundos. Todo endereço neste guia é um exemplo claramente fictício, ex.
> `0xDEMO000000000000000000000000000000000000` (inválido de propósito). Não há
> exemplos de chave privada aqui, e nunca haverá — nunca digite, fotografe ou
> compartilhe uma de verdade.

## O que você precisa

- Seu Genesis Card, com o lacre intacto
- Um celular com o MetaMask instalado (só o app oficial)
- Um lugar tranquilo e privado — sem câmeras, sem compartilhamento de tela, sem ninguém olhando
- Um valor pequeno de teste da moeda nativa da rede, para gás + uma transferência mínima

## Passo 0 — Inspecione antes de abrir

1. Confirme que o lacre está intacto, sem sinais de violação. Se parecer
   aberto ou danificado, **pare** e fale com a CRIPTOGRAFIA pelo
   <https://criptografia.app> antes de usar o cartão.
2. Anote o endereço público impresso na frente do cartão. Esse endereço pode
   ser compartilhado; a chave privada sob o lacre, não.

## Passo 1 — Primeiro só observação (recomendado)

1. No MetaMask, adicione o endereço público do cartão como conta somente
   leitura (watch-only), se a sua versão suportar.
2. Verifique se o endereço confere com o do cartão caractere por caractere —
   no mínimo os 6 primeiros e os 4 últimos, a string inteira se puder.
3. Assim você consulta saldos sem nunca expor a chave privada.

## Passo 2 — Importar via QR (só quando precisar gastar)

Importar coloca a chave privada no seu celular, que vira uma carteira quente
(hot wallet) para essa conta. Faça isso só quando realmente precisar
transacionar, em privado, e considere mover os fundos para um cartão novo depois.

1. Rompa o lacre em privado. **Nunca fotografe o verso do cartão.**
2. No MetaMask: menu de contas → **Importar conta** → escaneie o QR code do
   cartão. Prefira escanear a digitar — digitar convida erro de digitação e
   malware de área de transferência.
3. Depois de importar, compare o endereço que o MetaMask mostra com o endereço
   impresso na frente do cartão. Precisam ser idênticos. Se não forem, pare e
   não envie nada.
4. Nunca cole a chave privada em site, chat, bloco de notas ou documento na
   nuvem. Nenhum suporte legítimo — incluindo a CRIPTOGRAFIA — vai pedi-la.

## Passo 3 — Teste com valor pequeno primeiro

1. Envie um valor **mínimo** (poucos reais) para o endereço do cartão.
2. Aguarde a confirmação e confira se chegou no endereço exato.
3. Envie um valor mínimo de volta, para provar que você controla a chave e que
   o gás funciona.
4. Só depois que os dois sentidos funcionarem, mova valores de verdade.

## Passo 4 — Guarde como dinheiro vivo

- Guarde o cartão em local protegido de fogo e água, longe do celular onde
  você o importou.
- Conte para uma pessoa de confiança onde ele está e o que é — sem mostrar o verso.
- Para uso em família/empresa, complete o checklist em
  [../checklist.html](../checklist.html) e valide com o `checklist.py`.

## Problemas comuns

| Problema | O que fazer |
| --- | --- |
| Lacre parece violado | Não use. Fale com a CRIPTOGRAFIA pelo criptografia.app |
| Endereço importado ≠ frente do cartão | Pare. Não deposite. Confira se escaneou o cartão certo |
| Valor de teste não chegou | Confira a rede/cadeia selecionada e o endereço exato num explorador de blocos |
| Alguém pede sua chave privada | É golpe. Sempre. Mesmo se disser que é do suporte |
| Cartão perdido / chave exposta | Mova os fundos para uma carteira nova imediatamente; a chave antiga está comprometida |

## Ajuda

Agende a chamada guiada de configuração de 30 min pelo
<https://criptografia.app> (botão de WhatsApp no site) ou pelo e-mail
<marco@criptografia.app>. Na chamada, o Marco te guia pelos passos — você
escaneia e confirma tudo sozinho, e sua chave privada nunca aparece na câmera
nem é compartilhada.
