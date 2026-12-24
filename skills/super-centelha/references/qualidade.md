# Qualidade visual, resposta aos comandos e desempenho

Use este roteiro desde a primeira cena jogável até o pacote final. Confronte intenção, observação em movimento e medição.
O objetivo é assegurar que o jogador reconheça o que acontece, consiga agir no tempo certo e perceba a consequência.

## 1. Definir o que vai ser comparado

1. Extraia da entrevista a sensação procurada. Traduza cada adjetivo em uma ação observável. Para uma esquiva ágil, meça a saída da pose inicial, o instante em que a colisão muda e quando volta o controle.
2. Escolha três trechos repetíveis. Inclua uma situação comum, uma de carga alta e uma de risco visual, como um giro com o personagem entre a parede e a câmera.
3. Registre versão, cena, rota, posição inicial, dispositivo, equipamento, resolução interna e de saída, modo de renderização, sincronização, limite de FPS, frequência da física e configurações.
4. Defina metas a partir do projeto. Especifique unidade, limite, trecho de coleta e critério de sucesso. Se ainda não houver meta, guarde a primeira execução como referência e sinalize qualquer alvo provisório.
5. Guarde uma captura e uma sequência curta da primeira versão. Para comparar alterações, mantenha câmera, estado, iluminação, percurso e semente de teste quando disponíveis.

## 2. Fazer uma cena representativa antes de multiplicar conteúdo

Escolha um trecho com o personagem, um obstáculo, uma ação, uma consequência visível e a interface real. Use [direcao.md](direcao.md) e [interface.md](interface.md).
Trabalhe do enquadramento geral ao detalhe. Em cada linha, corrija o defeito observado e repita a mesma tomada.

| Passagem | O que examinar no jogo | Sinal para revisar |
| --- | --- | --- |
| Composição | Compare a primeira vista, a aproximação e o retorno. Observe o destino sem o marcador por alguns instantes | O caminho, o obstáculo e o fundo têm peso idêntico |
| Silhueta e escala | Veja a cena pequena e em tons de cinza. Confira personagem, aliado, perigo e coleta à distância de jogo | O jogador precisa ler uma legenda para distinguir ameaça de recompensa |
| Luz e cor | Passe de sombra a céu claro, atravesse áreas de luz mista e acione efeitos próximos da câmera | A exposição apaga uma pista ou o contorno some no fundo |
| Materiais | Confira textura, escala, mapa de normais, resposta ao brilho, repetição e costuras sob luz lateral | Superfícies diferentes refletem como o mesmo material ou cores técnicas contaminam a paleta |
| Geometria e desenho | Em 3D, inspecione contatos, níveis de detalhe, pele, cabelo e roupa. Em 2D, pivôs, bordas, recorte e nitidez ao ampliar | Objetos flutuam, atravessam o corpo, mudam de tamanho ou tremem ao rolar |
| Movimento da imagem | Caminhe devagar, gire rápido e pare. Veja folhagem fina, cabelo, grades, sombras e rastros | Cintilação, contorno duplo, manchas persistentes ou troca de detalhe perceptível |
| Efeitos e HUD | Sobreponha a maior ameaça, a ação principal e a coleta de recompensa | Brilho, partículas ou números ocultam o próximo instante em que se pode reagir |

Capture antes e depois no mesmo tamanho. Verifique a melhoria na distância normal e a causa em aproximação. Uma pose de estúdio sozinha não demonstra como a cena funciona.
Reduza o efeito que compete pela atenção. Preserve a silhueta e o aviso útil também na configuração gráfica mais leve.

## 3. Medir o gesto completo

Registre eventos com relógio monotônico em milissegundos, identificador da ação e passo de simulação. Marque o primeiro quadro visível na gravação ou na instrumentação de renderização.

| Medida | Como coletar |
| --- | --- |
| Resposta | Separe entrada recebida, ação aceita, primeiro efeito na simulação e primeiro quadro correspondente. Indique o que ficou fora da medida, como periférico e painel |
| Arrancada e parada | Em piso uniforme, meça tempo até 90% da velocidade alvo, tempo de soltura até menos de 5% e distância de frenagem |
| Inversão | Parta em velocidade estável, inverta o comando e anote quando a velocidade muda de sinal e alcança 90% no sentido oposto |
| Curva e diagonal | Compare distância por segundo nos eixos e na diagonal. Meça o atraso entre movimento e orientação do corpo em uma curva de 90° |
| Ação e recuperação | Marque preparação, contato visual, instante da consequência, término da restrição e próximo comando aceito. Compare acerto, erro e interrupção |
| Entrada antecipada | Tente a ação seguinte antes, dentro e depois da janela permitida. Confirme que é executada uma vez e expira ao mudar de contexto |
| Câmera | Registre distância mínima junto à parede, tempo de retorno sem oscilação e quadros em que o alvo fica oculto |

Para medir duração por quadros, divida a diferença dos índices pela frequência de captura e multiplique por mil. Em taxa variável, use os tempos reais.
Uma captura a 60 quadros por segundo tem intervalos de cerca de 16,7 ms. Evite atribuir a ela precisão de 1 ms.
Repita com taxas de exibição diferentes e com o mesmo passo físico. Se trajetória, recarga ou alcance variarem, procure dependência do número de quadros.

## 4. Ajustar a resposta conforme o gênero

Escolha as linhas que correspondem à ação central. Faça duas variantes de um único parâmetro e experimente a mesma situação em ambas.

| Gênero ou ação | Experimento | Evidência a recolher |
| --- | --- | --- |
| Ação corpo a corpo | Compare golpes leve e pesado, com e sem breve pausa de impacto. Preserve leitura do inimigo seguinte | Distância entre arma e alvo no evento de dano, duração da pausa, comandos perdidos e tempo até poder reagir |
| Luta e combos | Teste antecipação, defesa, cancelamento e sequência com acertos múltiplos nos limites de cada janela | Passos de preparação, contato e recuperação, sequência de comandos e resultado em ambos os lados |
| Plataforma e travessia | Salte um passo antes e depois da borda, solte cedo e mantenha o botão até o ápice. Tente novo salto perto da aterrissagem | Altura, alcance, tempo até o ápice, tolerância depois da borda e antes do pouso |
| Tiro e mira | Passe por alvos próximos, distantes e atrás de cobertura. Alterne movimento lento e giro rápido, com e sem assistência | Desvio da mira, troca indevida de alvo, obstrução entre origem do disparo e destino, tempo de recuperação |
| Corrida e pilotagem | Repita a mesma curva com frenagem tardia, correção e mudança de campo de visão | Distância de frenagem, desvio de trajetória e tempo até estabilizar direção e câmera |
| Estratégia e gestão | Selecione uma unidade, dê ordens a um grupo e cancele durante carga alta | Tempo até confirmação, ordem efetivamente executada, unidades omitidas e legibilidade na visão distante |
| Puzzle e narrativa | Tente uma jogada inválida, desfaça, avance texto e pule uma transição | Ações duplicadas, tempo de bloqueio, estado restaurado e pistas que sobreviveram ao avanço |
| Exploração e suspense | Percorra o trecho na penumbra, com som desligado e movimento reduzido | Pistas percebidas, destino identificável, tempo disponível entre aviso e consequência |
| Ritmo | Teste entradas antes, no centro e depois da janela, com as opções de calibração oferecidas | Diferença em milissegundos, dispersão e resultado atribuído a cada tentativa |

Observe em velocidade normal para julgar ritmo e em câmera lenta para localizar a falha. Confira recuperação, transição para repouso e repetição contínua.
Uma antecipação intencional pode dar peso a um golpe. Distingua esse tempo de um comando ignorado ou de uma animação que só inicia depois do dano.

## 5. Conferir personagem, equipamento e câmera juntos

- Observe frente, costas e perfil durante repouso, deslocamento, curva fechada, salto, ação, reação e derrota conforme existirem. Inclua as misturas entre clipes e a troca de equipamento.
- Compare avanço do corpo com deslocamento dos pés no mundo durante o apoio. Em plataformas móveis, use o espaço local da superfície. Meça deriva máxima e duração em vez de avaliar um quadro parado.
- Acompanhe mão, punho, cotovelo, ombro, empunhadura e ponta da arma. Compare o encaixe de cada peça à transformação esperada depois da pose final e da cinemática inversa.
- Para giros bruscos, meça o menor ângulo entre rotações sucessivas do mesmo osso e divida pelo intervalo. Verifique se a unidade é grau por quadro ou grau por segundo antes de comparar versões.
- Distinga interseção de triângulos, costuras ocultas e falha visível. Anote peça, clipe, quadro, vista e duração. Repita depois da correção com o figurino completo na engine.
- Passe pela parede de lado, recue sob um teto baixo e gire o personagem diante da câmera. Confira obstrução, retorno e a liberdade de controle quando termina uma cena dirigida.

## 6. Medir custo e decidir o que otimizar

Consulte [perf-profile](estudio/perf-profile.md) para planejar a coleta e [team-polish](estudio/team-polish.md) para ordenar correções e regressões.

1. Use o equipamento alvo disponível. Separe a primeira abertura, a primeira ativação de cada efeito e o percurso aquecido. Registre duração e quantidade de quadros. Se possível, faça três passagens.
2. Calcule o orçamento como 1.000 dividido pelos FPS desejados. A 60 FPS são 16,67 ms. Calcule a média de FPS por quadros exibidos sobre segundos decorridos. Informe mediana, p95, p99, pior intervalo e proporção acima do orçamento em tempo real.
3. Identifique a cena das maiores quedas. Colete tempo de CPU e GPU, chamadas de desenho, memória e carregamentos se houver contadores. Relate campos indisponíveis como não medidos.
4. Isole a causa. Reduza temporariamente a resolução interna e compare o tempo da GPU. Depois compare sombras, transparências e efeitos separadamente. No processador, examine física, animação, lógica e alocações por trecho.
5. Priorize o custo confirmado que afeta a ação. Compare duas capturas e os tempos antes e depois. Rejeite ganho obtido ocultando perigo, reduzindo colisões necessárias ou alterando o ritmo da partida.
6. Repita a pior situação, reinicie a fase várias vezes e observe se memória, entidades e escutas de eventos voltam ao patamar esperado. Crescimento isolado pode ser cache. Verifique se continua após aquecimento.
7. Meça a versão distribuída sem gravação fixa, pausas do editor ou escrita de imagens na mesma coleta. Guarde vídeos e capturas em execução separada e identifique diferenças de configuração.

## 7. Perfis que o jogador consegue comparar

Quando houver escolha gráfica, trate os perfis como combinações de parâmetros reais do motor. Não troque a resolução dos textos para reduzir custo do mundo. Use a mesma cena na prévia e explicite o que pede reinício.

| Perfil sugerido | O que pode variar | O que precisa confirmar |
| --- | --- | --- |
| Desempenho | Distância de sombras, vegetação decorativa, reflexos, resolução interna ou amostragem de partículas | Ação principal fluida na máquina alvo, nomes e ícones nítidos e antecipação dos perigos intacta |
| Equilibrado | Detalhe próximo da câmera, qualidade das bordas e luzes locais selecionadas | Custo estável no encontro mais cheio, sem transições de detalhe chamativas |
| Qualidade | Distância de desenho, filtro de textura, materiais, sombras de contato e efeitos disponíveis | Diferença perceptível na câmera de jogo e custo de tempo e memória declarado |
| Personalizado | Apenas valores que a pessoa ajustou e parâmetros compatíveis entre si | Ajustar uma opção preserva as demais. O resumo mostra os valores efetivos depois de reiniciar |

Adapte os nomes e a quantidade à realidade do jogo. Em 2D, compare escala de pixels, suavização, camadas e efeitos compatíveis. Com hardware desconhecido, deixe a seleção manual disponível. Teste restaurar padrões, cancelar, confirmar, fechar e reabrir. Não exponha um seletor se só um modo estiver implementado. Para cada perfil documente parâmetros, captura, tempo por quadro e resultado da mesma ação crítica.

## 8. Encerrar pela evidência

Para cada risco registre versão, passo de reprodução, expectativa, resultado, impacto, caminho da evidência e reteste. Use [test-evidence-review](estudio/test-evidence-review.md) para identificar provas antigas ou ausentes.
Revise primeiro perda de controle e progressão bloqueada, depois falhas de leitura, desconforto, quedas de desempenho e acabamento local.
Ao alterar um clipe, câmera ou efeito, refaça também a transição anterior e seguinte. Ao alterar desempenho, repita os testes funcionais da área.
Separe o que foi medido, o que foi observado visualmente e o que ainda precisa de opinião humana. Uma rota automática bem-sucedida não comprova conforto ou diversão.
