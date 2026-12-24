# Entrevista de criação

## Como conversar

A primeira interação deve levar a uma decisão sobre o jogo. Use o que a pessoa já escolheu, inclusive nas mensagens seguintes, nas imagens autorizadas e no briefing. Separe restrições, preferências, pontos livres e temas que a pessoa entregou à sua escolha. Se o pedido menciona uma referência só para o HUD, deixe o restante da direção em aberto.

No Claude Code use AskUserQuestion quando disponível, no Codex use o recurso de perguntas disponível, no Gemini CLI use a interação nativa quando existir. Se o cliente não fornecer formulário, envie uma lista numerada curta no chat. Não simule respostas. Na interface assíncrona siga as regras da sessão e deixe o usuário responder antes de avançar nas decisões dependentes. A ausência momentânea de resposta não significa “surpresa”.

1. Apresente **até quatro perguntas** por rodada, em até duas rodadas. Não conte títulos ou instruções como perguntas extras. Não esconda cinco decisões diferentes num item. Priorize o que mais muda a experiência. Evite pedir dados que o computador ou as ferramentas podem fornecer.
2. Ofereça duas a quatro alternativas concretas com a mais adequada primeiro e uma razão curta. Inclua “Me surpreenda” nas escolhas criativas e aceite digitação livre. Explique em linguagem do jogador o que muda ao escolher cada opção. Para itens combináveis como humor ou destinos, permita seleção múltipla e diga o limite. Motor, enquadramento e uma opção exclusiva usam escolha única. Respeite o esquema da ferramenta.
3. Diga no início, em uma frase curta, que a pessoa pode responder apenas alguns itens, delegar qualquer um ou escrever **“surpresa em tudo”**. A primeira pergunta útil pode ser sobre a ação, a câmera ou o mundo. Evite pedir “posso começar?”.
4. Aguarde a rodada antes de construir a próxima. Se a pessoa se adiantar e responder à próxima rodada, retire o que foi resolvido. Se pedir mais participação, aprofunde só os temas solicitados. Se todas as escolhas relevantes estiverem decididas, finalize a entrevista.
5. Quando o usuário pular expressamente uma decisão, escolher “decide você” ou delegar parte da obra, resolva apenas esse recorte e não volte a perguntar sobre ele. Uma resposta parcial explícita com itens deixados livres permite preencher esses itens. Uma falha na ferramenta pede o formato de chat. Não invente concordância.

## Primeira rodada · o que se joga

Selecione os pontos de maior impacto ainda abertos.

| Lacuna | Como formular para a ideia recebida |
| --- | --- |
| Intenção e ação | Ofereça verbos com consequências. Em um jogo de cozinhar, escolher entre atender sob pressão, criar receitas com calma ou administrar uma feira muda as regras |
| Dimensão, gênero, câmera | Quando a dimensão faltar, esclareça o que muda em 2D, movimento em plano com volume ou espaço livre em 3D. Reserve a aparência para a próxima rodada quando depender desta resposta |
| Plataforma e companhia | Descubra onde e com quem se joga. Separe multiplayer local de online. Discuta motor se houver restrição técnica, preferência de linguagem ou necessidade de editar o projeto |
| Sensação e desafio | Compare duas ou três sensações. Um salto curto com controle no ar, um salto pesado com compromisso ou assistência para aterrissar levam a testes diferentes |
| Tamanho | Distinga o tempo disponível para construir da duração desejada da sessão. Ofereça partidas, etapas ou recortes concretos compatíveis com o pedido |
| Marca do projeto | Quando houver título, abertura, créditos ou distribuição e a identidade estiver indefinida, reserve uma pergunta aqui ou na próxima rodada |

Para marca, pergunte **“Como você quer assinar este jogo?”**. Ofereça só o título, nome do criador ou estúdio informado pela pessoa, ou identidade e vinheta próprias com materiais fornecidos por ela. Aceite o nome no texto livre ou peça o arquivo caso seja essencial. Se o usuário optar por nenhuma marca, delegar ou não houver recurso aprovado, use só a identidade ficcional do jogo. Não deduza propriedade pela pasta, conta ou autoria de ferramentas. Não confunda os créditos técnicos e avisos de licença com a identidade na abertura.

## Segunda rodada · como a decisão se manifesta

Componha as opções de acordo com a primeira resposta. Se já conhece dimensão, estilo, motor, plataforma e história, use o espaço para perguntar por detalhes do movimento, desenho da personagem, referências autorizadas, intensidade, HUD ou qualidade gráfica. Não repita a premissa.

- **Identidade visual**. Pergunte pelo que se quer sentir ao entrar no cenário. Ofereça estilos viáveis para a dimensão e recursos reais. Receba paleta, nome ou imagens em texto livre. Se a referência foi delimitada, respeite o aspecto indicado.
- **História e público**. Explore a motivação da pessoa jogável, tom dos diálogos ou peso das consequências. Se violência ou sustos forem centrais, priorize limites e faixa de público. Inclua a opção de delegar a história e preservar uma surpresa.
- **HUD, hub e menus**. Pergunte se há desejo por indicadores sempre visíveis, contexto ou integração ao cenário. Em um hub, descubra o que a pessoa quer fazer entre partidas. Quando houver pistas de que “hub” significa “HUD”, use o contexto. Caso os dois impliquem escopos diferentes e a intenção esteja ambígua, faça uma escolha clara entre os dois.
- **Movimento, controles e conforto**. Em ação, explore o peso dos ataques, janela de cancelamento ou comportamento da câmera. Em estratégia, explore pausa e velocidade. Não transforme a entrevista em uma lista técnica de parâmetros.
- **Qualidade e identidade sonora**. Quando houver um compromisso real, pergunte pela prioridade entre fluidez, riqueza visual ou equilíbrio. Ofereça apenas recursos disponíveis. Em áudio, verifique a capacidade e as permissões aplicáveis antes de prometer geração ou uso.
- **Assinatura do projeto**. Inclua a pergunta de marca se ainda reservada e não respondida.

## Como funciona a surpresa

| Resposta | Ação agora |
| --- | --- |
| “Me surpreenda com o chefe” | Preserve a escolha para o chefe. Faça as perguntas pendentes sobre outros pontos |
| “Só escolho o estilo. O resto é surpresa” | Pergunte pelo estilo caso falte. Em seguida assuma as demais decisões sem pedir confirmação |
| “Surpresa em tudo” | Pule as rodadas restantes. Respeite limites e preferências já dadas. Use assinatura neutra se a marca estiver indefinida |
| “Faça direto e não pergunte” | Escolha valores coerentes e documente as suposições. Não imponha uma reviravolta |
| Execução de tarefa sem interlocutor | Registre a circunstância e as suposições antes de produzir. Não alegue que houve respostas |

Escolha uma surpresa que altere uma ação, uma descoberta, uma leitura do cenário ou uma relação entre personagens. Prepare um indício justo, tente o momento com os controles reais e confirme que o jogador pode percebê-lo. Evite antecipar a descoberta na capa, em mensagens de progresso ou no primeiro quadro do vídeo. Mantenha detalhes em uma seção opcional marcada como spoiler.

## Exemplo de adaptação

Pedido hipotético de um jogo de entregas em telhados 2D para PC, com uma única fase. Pergunte pela sensação do deslocamento, risco da entrega, papel de quem joga e assinatura. Se escolher corrida de precisão, use a segunda rodada para perguntar sobre indicação do salto, margem para errar, caráter visual dos bairros e surpresa. Se escolher passeio, troque as duas perguntas de precisão por descobertas e ritmo da exploração. O menu e os testes também devem mudar. A escolha de passeio não exige uma tabela de tempos.

## Fechamento

Registre perguntas e respostas relevantes com as palavras da pessoa na seção inicial da bíblia. Separe o que veio do pedido, o que foi delegado e o que você supôs. Não inclua dados sensíveis. Faça um resumo em duas ou três linhas e comece quando o escopo permitir. Uma etapa de aprovação só entra se o usuário ou o ambiente a exigirem. Se houver pedido de silêncio, guarde o resumo na documentação e apresente as decisões na entrega.
