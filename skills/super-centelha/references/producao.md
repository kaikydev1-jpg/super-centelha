# Produção de um jogo com a Super Centelha

Use este mapa para escolher entre as 75 referências de Donchitos em [estudio](estudio/indice.json). Cada nome leva ao arquivo de mesmo nome com extensão .md. Consulte a seção que resolve a decisão atual. Os papéis são perspectivas de revisão que uma só pessoa pode assumir. Os textos de origem não ativam agentes, hooks, serviços, comandos ou publicações.

## Da conversa ao primeiro teste

1. **Atendimento.** Use `start` com a [entrevista](entrevista.md). Respeite o modo escolhido, registre o que já foi decidido e aguarde as respostas quando a conversa for guiada. Na surpresa, registre os limites e preserve a revelação. Se faltarem ideias, `brainstorm` compara conceitos pela ação que se repete, pelo risco e pela recompensa. Saia com uma frase sobre o que o jogador faz e o que deve sentir.
2. **Continuação.** Se houver um jogo que o usuário quer aproveitar, `project-stage-detect` identifica a etapa, `adopt` confere o que funciona ao executar e `reverse-document` recupera regras a partir do código. Separe o que foi observado de hipóteses. Se a encomenda for uma criação independente, parta exclusivamente do briefing e dos insumos permitidos.
3. **Viabilidade.** Com `project-settings`, confira a origem das configurações. Com `setup-engine`, identifique motor, versão e destino reais. Para a integração local siga [Fornalha](fornalha.md). Use `next-step` para escolher a dúvida de maior impacto e `prototype` para isolá-la na menor experiência jogável possível. Registre a observação e decida se vale avançar, alterar a hipótese ou propor abandonar a ideia. Sem partida, marque a experiência como não avaliada.

## Da hipótese ao trecho jogável

Em um protótipo, reúna as saídas abaixo em uma ficha curta. Em produção maior, vincule-as aos documentos já usados pelo projeto. Mantenha um fio verificável entre decisão, regra, implementação e teste.

| Responsável e entrada | Trabalho e saída para a etapa seguinte |
| --- | --- |
| Direção recebe a proposta | `art-bible` traduz a [direção](direcao.md) em silhuetas, escala, iluminação e limites de custo. Registre como distinguir perigo, recompensa e caminho durante o movimento. |
| Design recebe a ação central | `map-systems` ordena dependências. `design-system` define estados, entradas, efeitos, falhas e recuperação. Para uma mudança pequena, use `quick-design`. Submeta a regra a `design-review` e compare os sistemas em `review-all-gdds`. Resolva divergências de nomes e valores com `consistency-check`. |
| Arquitetura recebe regras verificáveis | `create-architecture` atribui um dono a cada estado. `architecture-decision` registra alternativas e consequências. `architecture-review` confronta cada requisito com o motor. `create-control-manifest` resume as restrições úteis ao código. Se a regra mudar, `propagate-design-change` localiza decisões, interfaces e testes afetados. |
| Produção recebe dependências e limites | `create-epics` agrupa entregas. `create-stories` descreve ações observáveis com critérios de aceite. `estimate` inclui incerteza e retrabalho. `sprint-plan` reserva tempo para integração e testes. `story-readiness` verifica se a próxima tarefa tem insumos e resultado testável. |
| Implementação recebe uma tarefa pronta | Prepare os testes junto da regra. `dev-story` implementa o menor caminho executável. `code-review` verifica estados inválidos, custo e recuperação. `tech-debt` guarda risco, consequência e condição para revisar cada atalho. |

### Integrar os papéis na mesma cena

- **Fase e narrativa.** `team-narrative` define motivação, descoberta e consequência. `team-level` transforma esses momentos em percurso, encontros e retorno. Percorra a área sem saber o caminho de antemão e registre onde se perde a orientação.
- **Arte e movimento.** `asset-spec` define tamanho, pivô, materiais, animações e orçamento de cada peça. `asset-audit` confere importação, referências e custo. Revise [movimento e roupa](movimento.md) com as peças equipadas.
- **Combate e som.** `team-combat` liga intenção, antecipação, alcance, impacto e recuperação à reação do oponente. `balance-check` procura estratégias dominantes. Para áudio previsto, `team-audio` associa eventos a sons disponíveis e autorizados. Verifique também se o ataque é legível sem som.
- **Interface.** `team-ui` integra o HUD à cena. `ux-design` mapeia o que precisa ser percebido e acionado em cada estado. `ux-review` testa contraste, foco, resolução e acessibilidade conforme [interface](interface.md). `localize` separa textos variáveis e verifica se traduções cabem.

Com `vertical-slice`, conecte começo, aprendizagem, risco, consequência e nova tentativa. Verifique separadamente se a experiência pretendida aparece ao jogar e se é viável repetir o processo com os recursos disponíveis.

## Testar, corrigir e escolher o escopo

1. **Cobertura.** `team-qa` transforma os critérios em uma matriz de risco. `qa-plan` separa lógica, integração, visual e interface. `test-setup` identifica como rodar os testes existentes. `test-helpers` cria apenas os apoios que faltam. Siga o [roteiro de teste](teste.md).
2. **Execução.** `smoke-check` percorre o caminho crítico. `regression-suite` repete casos corrigidos. `soak-test` verifica degradação prolongada quando couber. `test-flakiness` identifica intermitência entre execuções. `perf-profile` mede gargalos na máquina alvo e `team-polish` compara a mesma cena antes e depois, seguindo [qualidade](qualidade.md).
3. **Prova.** `test-evidence-review` liga cada critério a versão, condições, ação, esperado, observado e evidência. `playtest-report` separa observações humanas de medições automáticas. `bug-report` reduz a falha ao menor caso reproduzível. `bug-triage` prioriza por impacto e frequência. Corrija, repita o caso e rode novamente a rota afetada. Com `story-done`, encerre a tarefa quando cada critério tiver sido demonstrado.
4. **Decisão.** `sprint-status` resume progresso e riscos. `content-audit` compara o conteúdo combinado ao existente. `scope-check` destaca acréscimos. `cut` apresenta cortes opcionais com o custo e o efeito para o jogador. Preserve compromissos explícitos. `milestone-review` reúne as evidências e `gate-check` classifica a etapa como aprovada, com ressalvas, reprovada ou não avaliada.

Se uma moeda reaparece depois de pausar, registre primeiro o saldo, a coleta e o retorno ao jogo. Descubra se a duplicação vem de dois eventos, de restaurar o mundo ou de um indicador desatualizado. Corrija a causa e repita ao pausar no mesmo quadro, ao trocar de área e ao carregar um progresso anterior. Se o prazo apertar, adie uma variante ornamental antes de reduzir os testes da regra.

## Entrega e continuidade

- `team-release` reúne pacote, controles, créditos, origem dos recursos e limitações. `release-checklist` testa a abertura do pacote entregue. `security-audit` orienta a revisão defensiva de entradas, dados e salvamento. `launch-checklist` trata de operação e loja somente quando houver lançamento previsto. Publicar requer autorização.
- `write-changelog` registra mudanças verificadas. `patch-notes` explica o impacto para quem joga. `onboard` deixa o caminho de execução e as decisões para a próxima pessoa. `retrospective` identifica um ajuste de processo para o próximo ciclo.
- Para problemas após fechar a versão, `day-one-patch` organiza correções conhecidas e `hotfix` delimita uma emergência. Registre reversão e reteste. Em jogos com operação contínua, `team-live-ops` planeja eventos, impacto na economia e acompanhamento.
- Se a falha estiver na própria skill, `skill-test` reproduz o comportamento com um pedido de exemplo. `skill-improve` orienta uma revisão autorizada e o reteste do mesmo pedido, incluindo os modos guiado e surpresa.
