# Da conversa à identidade jogável

## Preparar decisões

Leia as respostas antes de procurar referências. Em jogo novo, pesquise de três a cinco experiências relevantes quando houver acesso autorizado e necessidade de referências. Para uma tela ou um sistema, limite a pesquisa àquela tarefa. Compare o que o jogador percebe ao agir, o que a interface esconde, o momento de retorno do controle e o custo de produzir o efeito. Inclua ao menos uma solução fora do gênero quando ajudar a fugir do óbvio. Se a tarefa exigir isolamento, use apenas os insumos autorizados. Não descreva uma pesquisa que não ocorreu.

Em `docs/REFERENCIAS.md` associe cada fonte consultada à observação, decisão própria e forma de testar. Diferencie medidas observadas de hipóteses. Uma captura pode informar hierarquia, mas não mede latência. Evite reconstruir personagens, arte, trechos de histórias ou interfaces de terceiros. O histórico de um projeto autorizado e as referências que o usuário envia têm prioridade sobre preferências inventadas.

## Bíblia viva antes do código

Mantenha um documento curto, ligado ao jogo e atualizado quando uma direção mudar. Em equipe maior, divida por especialidade e aponte de volta à decisão principal. Para jogo pequeno cabem os seguintes registros na mesma página.

| Parte | O que deve decidir | Como entra na produção |
| --- | --- | --- |
| Perguntas e respostas | Termos do pedido, escolhas nas palavras da pessoa, temas delegados, suposições e marca autorizada | Restrições estáveis para todos os responsáveis |
| Promessa | Quem joga, verbo principal, obstáculo, consequência, duração e o que se deseja sentir no fim | Definição de sucesso do protótipo |
| Regras | Começo e fim do ciclo, distribuição de recursos, perda, recuperação e o que permanece | Estados, transições, regras de salvamento e testes |
| Direção | Conceito visual, três elementos recorrentes, paleta funcional, luz, unidade de escala e linguagem sonora quando houver | Guia para o primeiro personagem e ambiente |
| Interação | Câmera, ações, aparelho, resposta desejada, HUD, menus e acessibilidade | Mapa de comandos, estado de cada indicador e orçamento de resposta |
| Entrega | Motor, versões, hardware previsto, resolução, alvo de quadros por segundo, custo, prazo e evidências | Métricas, limites e critérios para interromper ou ajustar escopo |

Para explorar ideias, use [brainstorm](estudio/brainstorm.md) e [quick-design](estudio/quick-design.md). Compare duas interpretações do pedido pela mesma régua de clareza, emoção, custo e viabilidade. Se a escolha já estiver definida, trabalhe nela. Uma característica que não afeta a ação, a leitura ou o resultado pode aguardar outra etapa.

## Conceito em cena

Complete uma frase que descreva lugar específico, ponto de vista, luz e condição física do mundo. A partir de [art-bible](estudio/art-bible.md), estabeleça três assinaturas.

1. **Forma reconhecível**. Dê a uma curva, recorte ou padrão do mundo uma função. Repita em marcos do cenário, silhueta e ícones, variando escala e densidade.
2. **Efeito próprio**. Ligue a identidade visual a uma ação. Determine antecipação, instante em que o jogador percebe a resposta e dissipação. Preserve a leitura no perfil gráfico mais leve.
3. **Material de interface**. Defina de que é feita a interface naquele universo e como esse material reage ao foco. Estenda a decisão à abertura, inventário, pausa e resultado com o [guia de interface](interface.md).

Exemplo original de direção para uma aventura numa lavanderia noturna. Entre máquinas de esmalte verde sob luminárias cansadas, as janelas circulares orientam a navegação. Ao encontrar uma memória perdida, a espuma se recolhe e revela uma palavra. Os menus seguem a linguagem das etiquetas de cuidado com o tecido. A indicação do objetivo continua legível sem depender de enxergar a espuma. Crie outro conjunto para cada jogo.

- Use cores por função e teste a hierarquia também sem cor. Separe ação disponível, alerta, ameaça, objetivo e coleta por forma, movimento ou textura. Compare sombra, meio-tom e luz no material real. Limite famílias tipográficas e verifique pontuação, acentos, numerais e alinhamento na menor tela.
- Em 2D, trave escala, pivôs, densidade de pixels, pontos de contato e matriz de poses. Em 2.5D, separe profundidade visual do plano de movimento e evite saltos cuja aterrissagem se confunda com o fundo. Em 3D, valide escala, oclusão, leitura de borda, iluminação da face e silhueta da roupa na câmera normal.
- Use [asset-spec](estudio/asset-spec.md) para listar entidades, estados, telas e recursos derivados. Cada item tem função, fonte, autoria, licença, dimensões, pivot ou rig, custo, variantes, destino no motor e imagem de conferência. Vincule materiais e ações a seus nomes reais. Faça a revisão de [asset-audit](estudio/asset-audit.md) no pacote entregue.
- Na abertura, mostre o mundo vivo e um convite claro. A marca aparece somente quando especificada e autorizada. Troque mentalmente o título por outro. Se a tela ainda servir integralmente, reforce as decisões do cenário, enquadramento e interação.

## Narrativa, ritmo e descoberta

Use [team-narrative](estudio/team-narrative.md) para unir motivação, mundo, ações e continuidade. Escreva um desejo concreto, uma contradição e uma consequência para a pessoa protagonista. Se o jogo for curto, transmita a premissa por objetos e atitudes. Se tiver diálogos, dê a cada voz seu ritmo, conhecimento, intenção e limite. Corte a exposição que o jogador já pode perceber na cena.

Para criar surpresa, procure o primeiro final previsível e tente mudar a perspectiva, a escala ou o custo da ação. Plante uma pista justa e teste se a descoberta permite reinterpretá-la. Não traia um limite do usuário para obter impacto. Em modo surpresa, separe o texto que pode ser compartilhado do material com spoilers.

Use [team-level](estudio/team-level.md) para passar da narrativa ao espaço. Marque um destino reconhecível, ensine uma regra em segurança, confronte uma variação sob pressão e reserve uma saída clara. Para cada área defina a pista de entrada, o que muda, uma resposta do cenário e a rota de retorno. Faça o primeiro percurso sem os marcadores para avaliar a orientação natural. Depois confirme se a assistência melhora o acesso.

## Cena, transições e áudio

Planeje o trecho em que uma revelação ou chegada merece enquadramento próprio. Marque onde o controle é tomado, devolvido ou continua ativo. Corte ou permita pular sequências repetidas e confirme o estado correto depois do salto. Se houver tremor ou flashes, ofereça uma versão confortável. Compare o primeiro e o último quadro da transição.

Se houver áudio, estabeleça ambiente, hierarquia dos avisos, materiais sonoros e regras de transição com [team-audio](estudio/team-audio.md). Use apenas recursos e ferramentas disponíveis e autorizados. Preserve origem e atribuição. Meça se um aviso crítico continua claro durante várias ações, e se sua informação também existe sem som. Não prometa recursos ausentes.

Mostre o primeiro jogável com uma justificativa curta de como as escolhas aparecem em cena. Quando uma decisão mudar, revise as partes afetadas na bíblia, telas, arte, ação, acessibilidade, embalagem e testes. Preserve o trabalho não relacionado.
