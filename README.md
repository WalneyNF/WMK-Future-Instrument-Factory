<p align="center"><img src="assets/logo.svg" alt="WMK Future Instrument Factory" width="800"></p>

# WMK Future Instrument Factory

![Versão](https://img.shields.io/badge/versão-1.0.0-0891b2) ![Plataforma](https://img.shields.io/badge/plataforma-Web%20%7C%20Windows-blue)

Fábrica experimental de instrumentos musicais do futuro. Une teoria musical, síntese sonora polifônica, treinamento de ritmo e composição assistida por inteligência artificial.

> **Estado da publicação:** a versão experimental 1.0.0 foi empacotada para testes locais. O código integral do ZIP ainda não está publicado neste repositório.

## Instrumentos

| Instrumento | Conceito |
|---|---|
| Quantum Ring Q7 | Anéis quânticos |
| Neural String X900 | Cordas de plasma |
| Pulse Matrix P12 | Células hexagonais |
| Orbital Harmony H8 | Esferas orbitais |
| Synapse Dual S16 | Painéis duplos |
| Prism Resonator R9 | Cristais prismáticos |

Todos utilizam frequências musicais reais, com suporte a notas simultâneas, acordes e sustentação.

## Novidades da versão 0.2.0

- CRUD de provedores Ollama e Groq, com seleção global do provedor ativo.
- CRUD de agentes com avatares configuráveis e prompts de sistema.
- Editor musical com Piano Roll visual, tabela de notas e JSON.
- Composição por linguagem natural, validação de eventos e reprodução.
- Exportação de composições em JSON.
- Editor de timbres, envelope ADSR e osciloscópio.
- Inicializador Windows `Iniciar-Servidor.bat` no pacote atualizado.

## Instalação e testes no Windows

1. Extraia o pacote ZIP 0.2.0 com BAT.
2. Instale Python 3.10 ou superior.
3. Execute `Iniciar-Servidor.bat` na pasta do projeto.
4. Acesse http://127.0.0.1:8765.
5. Para encerrar, pressione Ctrl+C no terminal.

Alternativamente, execute `python server.py` no PowerShell dentro da pasta extraída.

### Ollama

Execute `ollama list` para consultar os modelos instalados. Na aplicação, cadastre o modelo desejado (por exemplo, qwen3:1.7b), ative o provedor local e teste a conexão.

### Groq

No PowerShell, execute:

```powershell
$env:GROQ_API_KEY = Read-Host "Chave Groq"
python server.py
```

Selecione Groq na interface e teste a conexão. Nunca publique sua chave no GitHub.

## Agentes musicais

| Agente | Especialidade |
|---|---|
| ARIA | Teoria musical |
| NEXUS | Melodias |
| PULSE | Ritmos |
| HARMONIX | Harmonização |
| ORION | Execução instrumental |
| MAESTRO | Arranjos |
| GENESIS | Instrumentos |
| CRITIC | Avaliação musical |

Todos utilizam o provedor global ativo.

## Editor musical

A IA gera eventos estruturados em JSON contendo BPM, notas MIDI, duração e intensidade. O motor valida os eventos e executa a composição com o instrumento selecionado.

Exemplo de solicitação: *Crie uma melodia futurista em Lá menor, com 100 BPM e acordes sustentados.*

## Controles

Use A, S, D, F, G, H, J e K para tocar. No preset Dó maior, A+D+G forma o acorde de Dó maior. Mantenha as teclas pressionadas para sustentar as notas.

## Tecnologias

HTML, CSS, JavaScript, SVG, Web Audio API, Python e JSON.

## Próximas etapas

- Orquestra multiagentes e editor multifaixa.
- Mixer, exportação MIDI/WAV e agendamento de áudio preciso.
- Instrumentos 3D e editor de geometria.
- Monaco Editor e API de instrumentos.
- Academia musical adaptativa e jogos de ritmo.

## Validação e limitações

A versão de testes ainda necessita de validação em Windows real e de comunicação efetiva com Ollama/Groq. A orquestra multiagentes, o editor 3D e a edição por arraste no Piano Roll são propostas futuras.

## Créditos e licença

**Walney Moreira Klein — walneyk@hotmail.com**

Projeto original distribuído sob licença MIT. O código do Friday Night Funkin' é referência técnica de arquitetura rítmica; eventuais componentes derivados devem preservar suas respectivas licenças.


## Versão experimental 1.0.0

- Neural Orchestra: melodia, harmonia, baixo e ritmo em faixas independentes.
- Geração sequencial com NEXUS, HARMONIX, ORION e PULSE usando o provedor ativo.
- Seis presets procedurais offline, volume, solo, mute, edição JSON por faixa e botão Limpar palco.
- Exportação JSON para o Music Studio; agendamento multifaixa Web Audio.
- Preserve o arquivo `.env` privado; o ZIP inclui apenas `.env.example`.
- Consulte [ideias de composição](docs/PRESETS.md).

Testes locais: validação dos seis presets, rejeição de notas inválidas e sintaxe. Chamadas reais aos provedores e áudio no navegador ainda precisam de testes. Integrações com outros forks são propostas.
