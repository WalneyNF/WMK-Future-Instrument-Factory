# WMK AI Symphony Orchestra 5.0 — arquitetura e operação

Desenvolvimento WMK: Walney Moreira Klein — walneyk@hotmail.com.

**Status:** documentação da versão experimental distribuída em ZIP. Este commit de documentação não publica o código 5.0 completo.

## Operação
Execute Iniciar-Servidor.bat, abra http://127.0.0.1:8765 e AI Symphony 5.0. Configure título, BPM, compassos, tonalidade, estilo e seed. Gere a partitura local, selecione um músico e execute Ensaio individual ou geral. M silencia e S seleciona solo. O palco destaca notas ativas, não chamadas de IA.

## Arquitetura
- engine3.js: plan() normaliza parâmetros; arrange() gera progressão, motivo, seções e eventos.
- symphony.js: compose() distribui funções para 12 partes, adapta extensões, programas MIDI e entradas. interpret() aplica ganho e gate; xml() exporta MusicXML experimental.
- symphony-ui.js: mantém score original e performance interpretada separados; controla transporte, seleção e palco.
- audio3.js: reprodução e exportação sintetizada.
- library/musicians5.json: catálogo de referência; o cadastro efetivo está no motor.

## IA
Na aba Agentes, escolha um músico, Groq ou Ollama e o modelo instalado/disponível. Clique Solicitar interpretação ao agente. /api/chat recebe até 32 eventos, instrumento, BPM e plano. Espera JSON {"gain":1.15,"gate":0.85}. Ganho limitado a 0,5–1,5, gate a 0,5–1. A partitura original não muda. Repita por músico, compare ensaios e restaure interpretação se necessário.

A composição integral por pedido textual nessa aba é uma evolução proposta: MAESTRO cria plano validado, motor gera notas, agentes interpretam partes e CRITIC analisa. Não há pipeline automático completo na 5.0.

## Conectores
MuseScore externo: abrir MusicXML; FluidSynth externo: renderizar MIDI com SF2 licenciado.
```powershell
python tools/symphony_bridge.py diagnose
python tools/symphony_bridge.py score --input examples/Iron-Titans.musicxml --out concerto.pdf
python tools/render.py soundfont --midi examples/Iron-Titans.mid --sf2 banco.sf2 --out concerto.wav
```
## Limitações
Palco 2D, timbres sintetizados, importação MusicXML parcial (3/4 ou 4/4 constante, sem transposição, quiálteras, repetições ou MSCZ/MXL), mapa temporal em vez de pauta completa. Nove arquivos de testes JS passaram na revisão local; Groq, MuseScore e FluidSynth reais não foram verificados. A qualidade artística requer audição e revisão humana.
