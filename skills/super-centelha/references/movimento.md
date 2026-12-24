# Movimento e figurino no personagem jogável

Combine [team-combat](estudio/team-combat.md), [asset-spec](estudio/asset-spec.md) e [team-polish](estudio/team-polish.md). Para cada ação especifique entrada, antecipação, fase ativa, contato ou efeito, recuperação e ações que podem interromper o movimento. Compare esses eventos à imagem da câmera efetiva.

## Ensaio em camadas

1. **Fonte**. Confira escala, eixos, repouso, limites naturais dos membros, hierarquia, pesos e duração dos clipes. Observe o corpo sozinho antes do traje, de frente, de perfil e de costas. Ao trocar o esqueleto, compare antes e depois e procure assimetria, inversão e perda de contatos.
2. **Figurino**. Acrescente as camadas numa cópia. Separe corpo, tecido, peças rígidas e adereços. Identifique regiões em que uma camada removeu a superfície de apoio da seguinte. Examine volumes em posturas extremas antes de decidir como fixar cada peça.
3. **Motor**. Inspecione a pose final depois da mistura de clipes, dos ajustes de contato e do movimento secundário. Repita com o personagem vestido, a arma e a câmera real. Um clipe aprovado no editor pode falhar na transição.
4. **Jogo**. Registre a ação em marcha, durante mudança de direção e em diferentes velocidades. Inclua interrupção por dano, cancelamento, morte, perda de foco e retorno. Inspecione as entradas nos limites permitidos entre golpes.

| Região | Onde olhar | Medir ou conferir |
| --- | --- | --- |
| Pés e quadril | Apoio de cada passada, inclinação, degrau e aterrissagem | Distância da sola ao piso, deslizamento durante apoio, deslocamento em relação à colisão |
| Braços e mãos | Cotovelos, torção do ombro, troca de lado, instante de impacto | Direção da articulação, variação angular por tempo, distância mão e empunhadura, ponta da arma e alvo |
| Roupa | Gola, pescoço, axilas, mangas, coxas, cintura, barra ao agachar ou correr | Interseções nos quadros extremos, duração e visibilidade pela câmera. Separe costura, tecido escondido e atravessamento exposto |
| Acessórios | Variação durante inversão, parada, esquiva e golpe encadeado | Distância do ponto de fixação ao osso, orientação e contato do volume da peça. Cada medida responde a uma pergunta diferente |
| Câmera | Parede, passagem estreita, giro rápido, alvo acima ou abaixo | Oclusão, aproximação, suavidade da volta, orientação do comando e perda de controle |

No Blender, se disponível, amostre malhas **deformadas** no mesmo espaço e nos mesmos instantes. Use comparação geométrica de superfícies entre peças relevantes e inspeção visual dos quadros suspeitos. Declare como foram tratados limites entre peças e costuras. Preserve clipe, instante, ângulo e evidência antes e depois. Não equipare número de pares de faces a defeitos visíveis. Indique se o pano é rígido, animado, deformado por pesos ou simulado.

## Avaliar a sensação de controle

Registre o instante da entrada, a primeira mudança no estado físico e o primeiro quadro que mostra resposta. Para reversão, meça até cruzar o zero e até alcançar a velocidade no sentido oposto. Para parada, registre distância além do tempo. Para salto, confira sair e cair da borda, altura, recuperação, pouso e resposta ao apertar pouco antes de aterrissar. Meça após ações especiais quando existirem.

Para combate, confira ameaça legível, orientação, área ativa, dano aplicado uma vez, recuo e momento de novo comando. Teste aproximação, afastamento, cobertura, inimigos atrás e pelo menos uma interrupção. Se o jogo permitir mirar durante corrida, verifique a direção do tronco em relação aos pés.

Exiba as sequências com duração real, depois em quadros separados. Use intervalo fixo para comparar pose e ritmo, e uma execução em tempo real para desempenho. Informar o que não foi observado é parte do relatório. Nenhuma série parcial certifica que o figurino jamais atravessa o corpo.
