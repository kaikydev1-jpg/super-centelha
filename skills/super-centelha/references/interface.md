# HUD, hub e menus próprios do jogo

Use as escolhas da entrevista e a [direção](direcao.md) para decidir como a pessoa vê, entende e controla o jogo.
O HUD reúne informações durante a ação. O hub é o lugar ou a tela a que a pessoa volta para escolher o próximo passo.
Projete-os separadamente. Se o pedido for por um deles, preserve essa distinção.

## 1. Desenhar o caminho do jogador

1. Escreva o que a pessoa vem fazer em cada tela, o que precisa perceber logo e como pode sair.
2. Trace os caminhos de primeira partida, retorno, interrupção e recomeço. Inclua os atalhos, a perda de foco e o que acontece ao voltar.
3. Para cada passagem, indique quem recebe a entrada, qual relógio continua ativo e onde o foco reaparece. Bloqueie o clique que atravessa duas telas.
4. Faça um esboço sobre a imagem da câmera real nas menores dimensões previstas. Marque zonas de leitura, margens seguras, silhueta, alvos, legendas e alcance dos polegares.
5. Registre no documento do jogo os fluxos, os estados e três decisões visuais que ligam interface, personagem e cenário. Use [ux-design](estudio/ux-design.md) para conferir lacunas.

## 2. Construir uma identidade reconhecível

Escolha um objeto, gesto ou sistema de sinais do mundo e derive dele a organização dos comandos, o desenho do foco, os ícones e a passagem entre telas.
Em um jogo de viagens ferroviárias, por exemplo, uma linha de estações pode marcar o avanço, o bilhete ativo pode indicar foco e a troca de destino pode mover o mapa.
Mantenha os verbos compreensíveis. O objeto dá forma à escolha, e o texto informa o que acontecerá.

- **Título.** Apresente um plano do próprio mundo com movimento discreto e uma entrada para o nome. Deixe o convite legível mesmo com animações reduzidas. Aceite comando cedo e permita pular a introdução.
- **Início.** Com partida válida, dê foco a continuar e mostre onde a pessoa parou. Sem progresso, dê foco a começar. Evite abrir seleção com uma opção só.
- **Pausa.** Mostre objetivo e ações úteis naquele instante. Suspenda a simulação quando o jogo permitir. Em tempo real deixe claro que a partida continua.
- **Desfecho.** Mostre o efeito da vitória ou o motivo da derrota. Destaque a próxima ação mais provável. Separe repetir de apagar progresso.
- **Coerência.** Coloque título, HUD, inventário, pausa e resultado lado a lado. Se trocar o nome e a cor bastar para servir a qualquer outro jogo, refaça a composição e o foco usando as ações deste mundo.

## 3. Especificar o HUD por decisão e estado

Liste tudo que influencia uma ação. Para cada item, preencha uma linha da tabela abaixo e indique uma alternativa acessível.
As linhas são exemplos de contratos de comportamento. Troque a composição de acordo com o gênero e a perspectiva.

| Decisão | Fonte e atualização | Posição e visibilidade | Exceção que precisa de teste |
| --- | --- | --- | --- |
| Posso usar a habilidade? | Sistema de ações emite carga, custo, bloqueio e tempo restante | Próxima ao comando, com símbolo e progresso. Mostre motivo quando indisponível | Carga suficiente durante bloqueio, gasto recusado e recuperação após pausa |
| De onde veio a ameaça? | Combate informa origem, direção e gravidade | Aviso orientado na borda enquanto a origem está fora do campo de visão | Câmera gira, duas fontes coincidem ou a origem some |
| Onde devo ir? | Missão emite alteração de etapa ou alvo. A câmera atualiza a projeção | Pista no mundo ou bússola. Recolha ao chegar | Alvo atrás da câmera, em outro piso ou encoberto |
| O que acabei de pegar? | Inventário confirma alteração e quantidade | Mensagem temporária agrupada por item | Bolsa cheia, coleta simultânea ou remoção no mesmo quadro |

1. Classifique em indispensável agora, contextual, consultável e dispensável. Defina quantidade máxima de avisos simultâneos, regiões proibidas e tempo de permanência para cada contexto.
2. Em exploração, favoreça orientação. Em combate, preserve mira, antecipação inimiga, saúde e recursos. Em diálogo, dê espaço à leitura. Na pausa, elimine alertas antigos ao retomar.
3. Escolha a disposição das habilidades pelo uso. Um conjunto compacto favorece ações simultâneas. Uma linha ordenada ajuda na leitura de sequências. Desenhe pictogramas reconhecíveis pela silhueta no tamanho final.
4. Diferencie pronta, em execução, em recarga, sem recurso, bloqueada e sem alvo por forma, contorno, texto ou movimento. Mostre o comando efetivo. Use números quando a duração muda uma decisão.
5. Notificações urgentes passam à frente das recompensas. Agrupe repetições, expire mensagens obsoletas e preserve descobertas importantes em um histórico quando houver.
6. O sistema de jogo decide custo, efeito e sucesso. A interface solicita uma ação e reage à confirmação. Ao entrar ou recarregar, sincronize com o estado atual. Ao sair, desfaça as assinaturas de eventos.
7. Faça um ensaio com todas as ameaças, marcadores, falas e mensagens presentes. Conte os elementos visíveis e confira se algum cobre a ação. Ajuste prioridade antes de diminuir o texto.

## 4. Usar um hub quando houver retorno e escolha

Inclua o hub se o usuário o pediu ou se o ciclo inclui preparar, escolher destino e voltar com consequências. Numa fase linear curta, ofereça o próximo passo no próprio mundo ou no resultado.

- Escolha entre espaço navegável e tela de seleção. Justifique pela importância de caminhar, conversar, comparar opções ou partir rapidamente.
- Desenhe chegada, orientação, preparação, partida e retorno. Deixe o próximo objetivo reconhecível da entrada. Ofereça acesso rápido às tarefas que se repetem.
- Associe cada estação a uma função real. Mostre requisitos e motivo de bloqueio. Depois da missão, faça o ambiente ou os serviços refletirem a mudança.
- Teste entrar pela primeira vez, voltar derrotado, cancelar preparação, partir duas vezes, desbloquear e retornar. Se houver save, reabra a partida. Recompensa e consumo devem ocorrer uma única vez.

## 5. Unificar comandos, glifos e navegação

Use o mesmo mapa de ações para jogabilidade, dicas, tutorial, HUD e tela de controles. Separe os contextos de menu e partida.

| Entrada | Projeto | Ensaio |
| --- | --- | --- |
| Teclado e mouse | Ordem de foco, atalhos, cursor visível nos menus, captura durante a mira | Percorra o menu sem mouse. Alterne janela durante uma ação contínua e confirme que não ficou presa |
| Controle | Posições de botões por função, foco inicial visível, navegação direcional e zona morta | Alcance todas as ações sem ponteiro. Desconecte e reconecte no meio de uma seleção |
| Toque | Alvos separados, área ativa maior que o desenho, margens para recortes e gestos do sistema | Mova e acione ao mesmo tempo. Arraste para fora para cancelar. Teste nas orientações suportadas |

Troque glifos pelo último dispositivo que produziu uma ação intencional. Ignore ruído do analógico e movimentos involuntários do ponteiro.
Se o desenho correto estiver indisponível, mostre o nome legível do botão. Mantenha um texto equivalente para tecnologias assistivas quando suportadas.
No remapeamento, capture a próxima tecla ou botão. Permita cancelar, resolver conflitos e restaurar padrões. Preserve um caminho de voltar e as teclas reservadas do sistema.
Ao trocar um vínculo, atualize todas as dicas na hora. Verifique o novo comando no jogo, cada glifo, o comando antigo e a persistência depois de fechar e abrir.

## 6. Oferecer ajustes que alteram a experiência

Derive cada opção de uma necessidade da partida e mostre o resultado ao mudar o valor. Use uma tela compartilhada entre início e pausa.

- Em ação, ajuste sensibilidade, inversão, assistência de mira, intensidade de tremor e redução de flashes conforme os sistemas presentes.
- Em leitura, teste velocidade, escala de texto e fundo das legendas. Em ritmo, ofereça calibração quando houver medição de sincronismo. Em ambientes escuros, use uma cena de referência ao ajustar brilho.
- Ofereça alternar para ações sustentadas e alternativa à repetição rápida. Sinalize ameaças por mais de um canal. Confira o jogo sem som, com movimento reduzido e sem depender das diferenças entre cores.
- Meça contraste sobre os fundos mais claros e escuros. Use contorno ou fundo local se a cena prejudicar a leitura. Confira textos extensos e valores extremos na maior escala disponível.
- Guarde preferências separadas do progresso. Permita restaurar por grupo. Para ajustes de vídeo arriscados, volte automaticamente ao modo anterior se a imagem nova não for confirmada.

## 7. Conferir na versão que será entregue

Use [team-ui](estudio/team-ui.md) para acompanhar a implementação e [ux-review](estudio/ux-review.md) para revisar o resultado.
Guarde capturas da resolução mínima e máxima, da transição, da tela mais cheia e dos casos de erro. Anote dispositivo real ou emulado, idioma, escala e versão.

1. Faça a primeira partida e retorne com progresso. Conte confirmações até jogar e meça o tempo até a tela aceitar comandos. Investigue etapas que não oferecem escolha.
2. Abra bolsa vazia e cheia, altere seleção durante atualização e volte. Confira foco, cursor, operação pendente, cancelamento e falha de leitura quando aplicável.
3. Esgote um recurso, tente uma ação inválida, pause e recomece. Compare o indicador com o valor do sistema e confira que o alerta desapareceu.
4. Troque controle, comando, tamanho do texto e modo de movimento. Repita a ação principal e confirme que o sinal indispensável continua perceptível.
5. Registre por caso o esperado, observado, imagem ou registro, correção e reteste. Identifique quais dispositivos ou necessidades de acessibilidade ficaram sem verificação.
