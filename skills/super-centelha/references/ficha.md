# Conferência opcional do processo

Use a ficha em testes comparativos, projetos com várias etapas ou quando for importante comprovar que as escolhas foram respeitadas. Em uma alteração pequena use o documento existente. O arquivo fica **na raiz do novo projeto** e as evidências são relativas a ele. Nunca procure arquivos de outro jogo para preencher a ficha.

O exemplo mostra o formato. Substitua todos os dados pelos da conversa e os registros pela execução real. Crie uma entrada por critério combinado. Em jogos com interface, inclua pelo menos um teste do HUD sob pressão e um de configurações. Confira também o início, o ciclo completo, derrota quando prevista, recomeço, controles e execução do pacote.

```json
{
  "modo": "guiado",
  "assinatura": "Somente o título, conforme pedido",
  "rodadas": [
    [{"pergunta": "Qual a sensação ao fazer uma curva?", "resposta": "Quero derrapar na areia."}],
    [{"pergunta": "Como quer ver o tempo?", "resposta": "No painel do carro."}]
  ],
  "objetivo": "Cruzar a linha antes que a maré alcance a estrada",
  "conceito": "Corrida na orla vista do banco do motorista",
  "identidade": {"forma": "Curvas de maré", "efeito": "Rastro na areia", "interface": "Esmalte do painel"},
  "delegados": [],
  "criterios": ["hud-tempo"],
  "aplicacoes": [{"modulo": "team-ui", "decisao": "Cronômetro junto ao velocímetro", "prova": "testes/painel.png"}],
  "controles": [{"acao": "virar à esquerda", "contexto": "corrida", "dispositivo": "teclado", "entrada": "A"}],
  "testes": [{"criterio": "hud-tempo", "esperado": "Tempo legível na curva", "observado": "A marcação permaneceu visível com a câmera inclinada", "estado": "passou", "prova": "testes/painel.png"}]
}
```

- Aceita `guiado`, `surpresa`, `direto`, `definido`, `sem_interlocutor` e `continuação`. Fora do guiado registre `motivo`. No guiado mantenha as perguntas realizadas mesmo quando uma resposta delegar o resto. Em decisões delegadas liste os temas em `delegados` e descreva em `tratamento` como a escolha será respeitada sem expor a revelação. Nunca invente respostas.
- Na concepção use `python scripts/revisar.py caminho/super-centelha.json` a partir da pasta da skill. Na entrega acrescente `--entrega`. Código zero indica consistência estrutural, um indica pendências, dois indica problema de leitura.
- O verificador confere número de rodadas, perguntas repetidas literalmente, presença de campos, nomes de módulos, conflito de comando no mesmo contexto e presença de arquivos não vazios dentro do projeto. Registre combinações e toque curto ou longo como entradas distintas.
- Para cada critério registre só a conclusão mais recente. Guarde o histórico de falha e reteste à parte. Marque `falhou` ou `não testado` quando for o caso. Uma pendência exige explicação. Um formulário preenchido não comprova que o agente perguntou de fato ou que o vídeo mostra o resultado. Confira o conteúdo diretamente.
