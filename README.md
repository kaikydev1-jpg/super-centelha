# Super Centelha

**Uma skill para criar jogos com Codex, Claude Code e Gemini CLI.** Comece pela ideia, escolha o que quer decidir e deixe a surpresa para o que preferir descobrir jogando.

> Quero um jogo de entregas entre ilhas. Quero escolher como o barco responde, mas me surpreenda com a história.

A primeira conversa trata da travessia, do desafio e das escolhas ainda abertas. Se você preferir explorar sem pressa, a segunda rodada pode perguntar como navegar por marcos da paisagem. Se preferir corrida, entram as curvas e a leitura do tempo. A história fica por conta do assistente. Cada decisão orienta uma parte do jogo e uma forma de testá-la.

[Instalar a versão 2.0.0](https://github.com/kaikydev1-jpg/super-centelha/releases/tag/v2.0.0) · [Ler a skill](skills/super-centelha/SKILL.md) · [Ver o fluxo de produção](skills/super-centelha/references/producao.md)

## Como começar

Use o ZIP da versão ou clone este repositório. Com Python 3.10 ou superior, abra o terminal na pasta extraída e escolha **um** dos destinos. Troque o caminho de exemplo pela pasta real.

| Destino | Comando |
| --- | --- |
| Projeto, só Claude Code | `python instalar.py --base "pasta-do-projeto" --alvos claude` |
| Projeto, três clientes | `python instalar.py --base "pasta-do-projeto"` |
| Seu perfil, três clientes | `python instalar.py --base "~"` |

O instalador funciona sem rede, confere os arquivos e preserva uma instalação diferente. Também é possível copiar apenas a pasta `skills/super-centelha` para a pasta de skills do cliente. Abra uma nova sessão se o comando ainda não aparecer.

| Cliente | Local | Exemplo |
| --- | --- | --- |
| [Claude Code](https://code.claude.com/docs/en/skills) | `.claude/skills/super-centelha` | `/super-centelha Quero um jogo de corrida em dunas.` |
| [Codex](https://developers.openai.com/codex/skills/) | `.agents/skills/super-centelha` | `$super-centelha Crie um jogo de exploração em 3D.` |
| [Gemini CLI](https://geminicli.com/docs/cli/skills/) | `.agents/skills/super-centelha` | `Ative super-centelha e crie uma aventura em 2D.` |

Outros assistentes podem ler o [SKILL.md](skills/super-centelha/SKILL.md) diretamente, mantendo as pastas relativas. A entrevista funciona sem Python. O acesso a ferramentas de criação e ao motor depende do ambiente local.

## Escolha quanto quer participar

| Pedido | Comportamento |
| --- | --- |
| Criar um jogo | Entrevista em até duas rodadas, com até quatro perguntas por rodada. A segunda depende das respostas da primeira |
| “Me surpreenda com o cenário” | Delega aquele tema e preserva as outras escolhas |
| “Surpresa em tudo” | O assistente decide o que falta e reserva a descoberta para o jogo |
| “Faça direto” | Trabalha com as restrições recebidas e declara as suposições |
| “Continue meu projeto” | Lê a versão autorizada e verifica a mudança sem reiniciar a entrevista |

A assinatura é do criador. Você escolhe entre só o título, autoria informada ou identidade fornecida. A skill não coloca sua marca no jogo.

## O que a skill acompanha

- [Entrevista](skills/super-centelha/references/entrevista.md), [direção e narrativa](skills/super-centelha/references/direcao.md). Traduza respostas em ações, composição da cena e identidade visual.
- [Interface](skills/super-centelha/references/interface.md). Personalize título, HUD, área central de navegação, inventário, atalhos, remapeamento e opções.
- [Qualidade e desempenho](skills/super-centelha/references/qualidade.md). Compare perfis gráficos, latência, movimento, custo de renderização e acessibilidade na mesma situação.
- [Movimento e figurino](skills/super-centelha/references/movimento.md). Confira poses, pés, roupas, mãos, armas, colisões e câmera no motor.
- [Fornalha 3D, Blender e Erethea](skills/super-centelha/references/fornalha.md). Descubra ferramentas instaladas, registre procedência e valide a cena entregue. O fluxo também aceita outros motores.
- [Plano de testes](skills/super-centelha/references/teste.md) e [ficha de decisões](skills/super-centelha/references/ficha.md). Ligue o pedido ao comportamento observado, guarde evidências e registre falhas.

## Consultar os módulos

A partir de `skills/super-centelha`, execute os comandos abaixo. Os 75 módulos originais são consultados em inglês. As 49 fichas de revisão estão em português e incluem uma pergunta, uma prova esperada e módulos relacionados.

```text
python scripts/estudio.py
python scripts/estudio.py team-ui --revisar
python scripts/estudio.py --papeis technical-artist
python scripts/estudio.py art-bible --texto
python scripts/revisar.py caminho/super-centelha.json --entrega
python scripts/sonda.py
python scripts/sonda.py --glb caminho/personagem.glb
```

A sonda consulta a instância local da Fornalha ou inspeciona um GLB. As fichas orientam a revisão. Elas não iniciam processos externos, hooks ou subagentes. O verificador confere a estrutura das decisões e a existência das evidências. O assistente ainda precisa executar o jogo e inspecionar o resultado.

Na raiz deste repositório use `python testar.py` para conferir o pacote local. Para análise de tipos use [Pyright](https://github.com/microsoft/pyright) com `pyright instalar.py skills/super-centelha/scripts`.

## Procedência

O fluxo de criação e revisão está em português e é independente de marcas e modelos de estúdio. A distribuição contém referências adaptadas do [Claude Code Game Studios](https://github.com/Donchitos/Claude-Code-Game-Studios/tree/abc0de79d6ceb0b5d7aa693945849b3937afbe6a), de Donchitos. Os textos e materiais derivados dessa fonte mantêm o [aviso de licença MIT](LICENSE-Donchitos.txt). As especialidades são critérios de revisão portáteis. O pacote não inclui a configuração do repositório de origem, o motor, aplicativos de terceiros ou projetos de jogos.
