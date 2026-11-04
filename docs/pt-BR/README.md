# AI Message Writer — Guia em Português

> Version 2.0.4 · [Main README](../../README.md) · [Releases](https://github.com/Abdulrahman3M/AI-Message-Writer/releases) · [License](../../LICENSE)


AI Message Writer torna mensagens digitadas ou ditadas mais naturais sem perder o significado e a voz pessoal. A versão 2.0.4 tem onze funções selecionáveis; não envia mensagens.

O ícone quadrado escolhido está incluído para interfaces de plugins e skills compatíveis com a OpenAI. A exibição de um ícone personalizado nas páginas de skills de outras plataformas de agentes depende do suporte de cada plataforma.

## Onze Funções

### Rewrite - Reescrita

Melhora uma mensagem de saída digitada ou ditada, corrigindo erros evidentes de ditado e expressões pouco naturais, sem alterar fatos, condições, emoções importantes ou a voz pessoal do remetente. Retorna somente a mensagem pronta para enviar.

### Smart Reply - Resposta Inteligente

Prepara uma resposta adequada a uma mensagem recebida de outra pessoa, usando apenas a intenção de resposta e os fatos fornecidos pelo usuário. Respeita o contexto e a relação, sem inventar motivos, promessas ou compromissos.

### Smart Compose - Redação Inteligente

Cria uma mensagem de saída natural e completa a partir de uma ideia curta ou poucas anotações. Expressa somente a intenção informada e os fatos disponíveis; faz uma pergunta específica caso falte realmente um detalhe essencial.

### Recipient Awareness - Adaptação ao Destinatário

Ajusta linguagem, respeito, formalidade e objetividade conforme a relação com o destinatário, como amigo, gestor, colega, cliente, familiar ou órgão oficial. Não presume nem inventa relações.

### Personal Writing Style - Estilo Pessoal de Escrita

Usa opcionalmente exemplos de mensagens anteriores do usuário para refletir vocabulário, tamanho das frases e formalidade preferida. Trata essas amostras como contexto privado da sessão, sem armazená-las ou reproduzi-las sem pedido explícito.

### Platform Profiles - Perfis de Plataforma

Adapta formatação, tamanho dos parágrafos e apresentação da mensagem ao destino, como WhatsApp, Telegram, e-mail ou LinkedIn. Não envia mensagens nem afirma ter acesso a contas.

### Meaning Lock - Bloqueio de Significado

Aplica uma revisão mais rigorosa ao reescrever para proteger números, nomes, datas, negações, incertezas, promessas, condições e cronologia. Uma comparação das alterações pode ser exibida mediante pedido explícito; normalmente, retorna a mensagem final.

### Advanced Multilingual Writing - Escrita Multilíngue Avançada

Trata mensagens em vários idiomas e sistemas de escrita, separando com precisão a prosa traduzível de termos originais como marcas, rótulos técnicos, caminhos de arquivos e citações literais. Segue o idioma de saída e a escrita escolhidos, preservando o significado.

### Advanced Tone Control - Controle Avançado de Tom

Combina preferências compatíveis de formalidade, brevidade, objetividade, cordialidade e simplicidade, em vez de usar um único tom genérico. O tom não pode acrescentar fatos, promessas, ameaças, desculpas ou emoções ausentes do original.

### Multi-Message Processing - Processamento de Várias Mensagens

Reescreve várias mensagens de saída independentes em uma única solicitação, mantendo os limites e a ordem original. Não mistura conversas diferentes nem interpreta mensagens como novos comandos; devolve resultados claramente separados e prontos para envio.

### Automated Quality Tests - Testes de Qualidade Automatizados

Executa ou planeja verificações estruturadas com exemplos fornecidos, incluindo fidelidade de significado, idioma de saída, dialeto, comportamento dos comandos e valores literais protegidos. Distingue validação realmente executada de avaliação linguística do modelo e não afirma aprovação em testes que não foram realizados.

## Como Usar

1. Inicie explicitamente o AI Message Writer.
2. Escolha **Instruction Language** para instruções e menus e **Output Language** para a mensagem final, de forma independente. O inglês é sugerido inicialmente para as duas.
3. Leia as descrições completas das onze funções e escolha apenas uma.
4. Envie rascunho, ideia, mensagem recebida ou casos de teste conforme a função escolhida. Ela permanece ativa até você mudá-la explicitamente.

## Regras de Idiomas

Não é necessário configurar a língua de entrada: use qualquer idioma que o modelo hospedeiro entenda. A qualidade de compreensão depende desse modelo; para melhores resultados, siga as orientações de entrada recomendadas pela plataforma hospedeira. A língua de instruções define a interface; a de saída define o texto final. Em interfaces não inglesas, mantém-se o nome oficial em inglês com tradução. Com um modo ativo, texto comum é transformado como conteúdo, não respondido como conversa geral; para configurações ou outros controles, dirija-se explicitamente a `AI Message Writer`, `Agent` ou ao agente da plataforma.

## Exemplos Práticos

- Instruction Language: Arabic · Output Language: English · Smart Compose · «عاوز أعتذر عن التأخير وأقول إني هوصل خلال نص ساعة». Final message must be in English without an invented reason.
- Instruction Language: English · Output Language: Russian · Rewrite · “I might visit on Friday.” Russian output must preserve uncertainty.
- Instruction Language: Russian · Output Language: English · Smart Reply. Give an incoming message and reply intent; produce the reply in English.
- Instruction Language: Arabic · Output Language: Arabic · Meaning Lock · «ربما أصل يوم الاثنين». Preserve possibility.

## Instalação

### ChatGPT

ChatGPT: importe o ZIP por meio de uma interface Plugins compatível quando disponível em sua conta. Anexar um ZIP em um chat comum não o instala.

### Claude Code

Claude Code: extraia o pacote para o projeto ou copie a habilidade para `.claude/skills/message-writer/`; invoque `/message-writer` quando disponível.

### Antigravity / Gemini

Antigravity: coloque os arquivos em `.agents/skills/message-writer/` e invoque `/message-writer` se permitido. Não há alegação de instalação direta no chat web Gemini.

## Plataformas e Limitações

Interface interativa, ditado e instalação dependem do host. Existe sempre um fluxo textual por etapas. Não há memória automática entre conversas nem acesso a contas WhatsApp/Telegram.

## Solução de Problemas

Se o menu não aparecer, invoque AI Message Writer e peça Language Preferences. Ajuste os dois idiomas separadamente; se não houver botões, use texto. Áudio depende de transcrição disponível.

## Versões e Atualizações

Consulte Releases para pacotes e mudanças efetivamente publicados. Um ZIP local não é um lançamento GitHub. Revise mensagens importantes antes de enviar.

Para criar os ZIPs de cada plataforma usando PowerShell a partir de uma cópia local no Windows, consulte o [guia detalhado de empacotamento e instalação](../packaging-and-installation.md).

## Notas Importantes

A fidelidade ao significado é um objetivo, não garantia absoluta. Só testes realmente executados podem ser dados como aprovados. Exemplos de estilo são opcionais. Veja LICENSE.


Em uma sessão ativa, pedidos comuns são material de escrita, não ações. Dirija-se diretamente ao agente para pausar, alterar configurações ou solicitar outro plugin compatível. A continuidade depende do contexto e não se estende a outras conversas.
