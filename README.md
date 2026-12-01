# WMK Future Instrument Factory 1.1.0 — Experimental

![WMK Future Instrument Factory](assets/logo.svg)

Fábrica experimental de instrumentos musicais do futuro, com seis geometrias SVG, síntese polifônica, acordes, sustentação, gravação de eventos e academia básica. A versão 0.2.1 acrescenta provedores e agentes de IA e um editor de composições.

## Instalação no Windows

Extraia o ZIP. Abra o PowerShell na pasta extraída e execute:

```powershell
python server.py
```

Abra http://127.0.0.1:8765 no Chrome ou Edge. Python 3.10+; não há dependências pip. O modo instrumentos também funciona abrindo index.html diretamente, sem IA.

### Ollama

Com Ollama instalado e rodando na porta 11434, confira os modelos com `ollama list`. Se necessário, execute `ollama pull qwen3:1.7b`. Na aba Provedores IA, edite o modelo, ative Ollama e teste a conexão. O modelo pequeno pode gerar JSON inválido; tente um pedido menor ou outro modelo instalado.

### Groq

No PowerShell, antes de iniciar o servidor:

```powershell
$env:GROQ_API_KEY = Read-Host 'Chave Groq'
python server.py
```

Ative Groq na aba Provedores, ajuste o modelo conforme os disponíveis na sua conta. A chave fica no ambiente do processo Python, nunca no cadastro do navegador ou no repositório. Não exponha o servidor à rede; ele é um laboratório local.

## Cadastros de IA

Provedores: incluir, listar, editar, excluir, ativar e testar. Tipos Ollama e Groq, modelo editável. Um único provedor global, consultado por todos os agentes a cada pedido. Os cadastros e a música atual ficam no localStorage do navegador.

Agentes: ARIA, NEXUS, PULSE, HARMONIX, ORION, MAESTRO, GENESIS e CRITIC, cada qual com avatar emoji, especialidade, prompt e temperatura editáveis. É possível criar e excluir agentes. Não há treinamento de pesos de modelos nem colaboração autônoma entre agentes nesta versão.

## Neural Music Studio

Selecione o timbre na aba Instrumentos, abra Music Studio, escolha um agente e descreva a música. Gerar música solicita JSON estruturado ao provedor ativo. A aplicação valida os limites antes de carregar a partitura. Conversar com agente permite pedir explicações e sugestões. A tabela edita batida, notas MIDI separadas por vírgula, duração e intensidade; clique em Salvar edição da tabela. A visualização piano roll é atualizada após salvar. Também é possível editar e aplicar JSON, acrescentar/remover eventos e exportar. Tocar reproduz a tabela no sintetizador escolhido; Parar encerra a execução. Não há geração de áudio cantado, edição de arrastar blocos ou arranjo multifaixa ainda.

```json
{"title":"Aurora", "bpm":100, "events":[{"beat":0,"notes":[60,64,67],"duration":2,"velocity":90}]}
```

Batidas começam em zero. A duração está em batidas e a intensidade em 1–127. MIDI 60 é Dó4; 64 Mi4; 67 Sol4. O exemplo sustenta Dó maior por 1,2 segundo. Frequência: 440 × 2^((MIDI−69)/12).

## Limitações e testes

Protótipo local. As geometrias são SVG 2D; os avatares são emojis. Reprodução por temporizadores JavaScript, ainda não sample-accurate. Não há persistência em banco de dados ou autenticação. Não envie informações confidenciais nos prompts de provedores remotos. Testes estáticos de JavaScript e Python; conexão real com Ollama/Groq e áudio devem ser validados no ambiente do usuário.

## Créditos

**Walney Moreira Klein — walneyk@hotmail.com**

Referência conceitual: Friday Night Funkin' (sincronização e julgamento musical). Este protótipo não importa código nem recursos do Funkin.

Licença MIT — consulte LICENSE.

## Configuração privada (.env)

Edite `.env` na raiz, preencha `GROQ_API_KEY` e reinicie o BAT. O servidor carrega o arquivo automaticamente, sem dependências. Variáveis já presentes no ambiente têm prioridade. Configure os modelos pelo CRUD. Porta fixa 8765. O servidor HTTP permite apenas os arquivos públicos da interface. Nunca envie `.env` ao GitHub; use `.env.example`.

## Versão 1.0.0 experimental

Nova aba Orquestra / Multifaixas: quatro faixas, volume, mute, solo, edição JSON por faixa, seis demos procedurais, presets de prompts, geração sequencial com NEXUS, HARMONIX, ORION e PULSE usando o provedor ativo, importação e exportação JSON. O Music Studio também possui Limpar palco. A reprodução multifaixa usa agendamento Web Audio; os timbres da orquestra são osciladores básicos, separados da fábrica de instrumentos. O pacote não inclui `.env`: preserve o seu ou copie `.env.example`. O BAT inicia o servidor. Execute `node tests/orchestra.test.cjs` para validar as demos. Consulte `docs/PRESETS.md`. Integrações externas ainda são propostas; chamadas reais de IA e áudio exigem teste local.

## Versão 1.1.0 — Biblioteca / Exportação

Abra a Orquestra, carregue uma demo, depois abra Biblioteca / Exportação. Guarde a composição, pesquise pelo título, reabra ou faça backup JSON. Exporte MIDI tipo 1 (480 PPQ), WAV mono PCM 16 bits / 44,1 kHz (até 180 segundos, osciladores básicos da orquestra) ou JSON temporal para futuros adaptadores de jogos. MIDI não carrega os timbres proprietários; notas repetidas sobrepostas podem ser interpretadas diferentemente por DAWs. Use transposição, quantização de 1/4 de batida e humanização de intensidade; desfazer restaura a última transformação enquanto o painel permanece aberto.

O ZIP não contém .env. Preserve o seu. Os testes Node validam os formatos básicos, não a execução em navegador ou DAW.
