# Fornalha 3D, Blender e Erethea

A fonte de verdade é a instalação que a pessoa pediu para testar. Não presuma disponibilidade a partir de versões anteriores. Se houver proibição de mudar a plataforma, mantenha todo código, dados e correções no projeto ou no espaço de teste autorizado. Evite substituir o motor escolhido só para obter uma captura.

## Confirmar capacidades

- Descubra a porta na estação Agentes. Se a instância anunciar HTTP local em 11480, o catálogo costuma responder a GET em `http://127.0.0.1:11480/fornalha/ferramentas`, com chamadas POST no sufixo `/nome_da_ferramenta` e MCP em `/mcp`. Inspecione o esquema antes de chamar. Use o MCP disponível ou a API equivalente. Não invente resultados se a instância estiver desligada.
- A partir da pasta da skill, `python scripts/sonda.py` consulta apenas catálogo e versão no computador local. Para outra porta use `--porta N`. A leitura `python scripts/sonda.py --glb arquivo.glb` conta estruturas do modelo, sem verificar estética, movimento ou licenças.
- Confirme versão e caminho do Blender fornecido pela Fornalha e da Erethea. Registre GPU, memória relevante, recursos locais, custo e restrições. Verifique modo de execução e ajuda do motor instalado.
- Organize o catálogo pela tarefa. Para cada família pertinente identifique a ferramenta, a entrada prevista, o resultado esperado e a conferência no motor. Em uma avaliação, registre cada item descoberto como usado, indisponível, falhou, desnecessário, sem autorização ou substituído, com motivo. Diferencie uma consulta de uma geração.

## Construção e rastreabilidade

1. Delimite pasta, identidade e versão. Para um teste independente comece em pasta vazia, sem listar projetos, abrir a galeria alheia ou usar o projeto ativo por omissão. Use `create_project` e passe explicitamente o projeto novo nas operações. Respeite as áreas de documentos mantidas pelo gerador. Faça uma cópia de segurança antes de operações que possam substituir uma cena do próprio teste.
2. Use `get_engine_contract` e `update_project` quando disponíveis. Confronte intenção artística, unidades e eixos, convenções de ossos, nomes de ações, recursos, pontos de partida e cena inicial. Confira se o resultado corresponde à bíblia.
3. Avalie os meios reais de produzir conceitos, materiais, malhas e movimentos. Compare o tempo de execução do método escolhido com a meta. Para cada personagem verifique escala, pose de referência, proporção, pesos, animações, sombras e capacidade de receber roupa. Quando aplicável passe por criação, vestir, inspeção de esqueleto e clipes, edição, nova análise e captura. Acompanhe o que efetivamente vai para a partida.
4. Use o Blender integrado de verdade. Quando exposto, `run_blender_code` permite criar uma peça original por código da tarefa. Revise o código, limite entradas e saídas, salve o script e o artefato em nova pasta do jogo. Verifique dimensões, eixos, normais, UV, materiais, rig, orçamento geométrico e encaixe em uso. Para medições adicionais, identifique quando foi usada invocação direta do binário integrado. Render isolado e uso em cena são evidências diferentes.
5. Para o mapa, confira a rota a pé com os controles reais, conectividade, escala dos encontros, brechas, retorno, colisões e câmera. Distinga relevo, pontos, blocagem, estruturas e decoração produzidos pela ferramenta do que foi incorporado. Verifique texturas incorporadas, mapeamento de cores e sombras no motor.
6. Verifique a geração de código, importação e teste nativo, com `generate_code`, `import_to_engine` e `run_test` ou equivalentes atuais. Leia falhas da importação separadamente. Confira o caminho e o conteúdo da cena que cada teste carregou. Execute a cena final diretamente na Erethea e teste a saída distribuída. Não atribua uma medição de cena intermediária ao jogo final.
7. Use inspeções de estilo e movimento como uma segunda opinião. Registre amostras, ângulos, limitações e falsos alarmes reproduzíveis. Verifique recibos de ativos e créditos, inclusive de edições e recursos externos. Nunca declare licença ou ferramenta incorreta para limpar um alerta.
8. Se a função necessária faltar ou falhar, registre a menor reprodução útil. Implemente a extensão no jogo se autorizada. Liste qual parte usou uma função nativa, qual foi escrita por você e executada dentro de uma ferramenta, e qual exigiu processamento externo. Preserve mensagens de erro e evidência do reteste.

## Avaliação sem reuso

Documente os únicos insumos permitidos antes de produzir. Na ausência de autorização específica, use o briefing, a skill e as instalações padrão requeridas com seus recursos de fábrica. Gere o conteúdo em uma nova execução e identifique componentes de biblioteca. Registre caminhos relativos, origem, método, data, evidência de uso, dependências e restrições. Se a ferramenta devolver cache de outro projeto, descarte o resultado para o teste, sem limpar dados de terceiros. Quando a origem for indeterminável, diga isso.

Os registros, decisões comparativas e resultados pertencem ao projeto em teste. A skill portátil deve permanecer livre de código, cenas, parâmetros, imagens e relatórios de um jogo anterior.
