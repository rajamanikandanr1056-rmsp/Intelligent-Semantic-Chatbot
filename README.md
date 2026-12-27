# Intelligent Rule-Based Semantic Chatbot

A local campus helpdesk chatbot that detects user intent using configurable rules, synonym normalization, and phrase scoring. Built with Python and a responsive HTML, CSS, and JavaScript interface.

## Features

- **Intent detection** — identifies greetings, enrollment, courses, fees, office hours, addresses, thanks, and goodbyes.
- **Synonym normalization** — maps related terms such as `price`, `cost`, and `fees` to `fee`.
- **Rule scoring** — prefers matching phrases and uses token overlap as a secondary signal.
- **Conversation context** — supports short follow-ups such as “tell me more.”
- **Fallback responses** — suggests supported topics when no rule matches.
- **Editable knowledge** — add intents, responses, and synonyms in `rules.json`.
- **Automated tests** — verify intent detection, follow-ups, and fallback behavior.

## Quick start

Requirements: Python 3.9 or newer. No third-party packages or API keys are needed.

1. Clone or download this repository and open its folder in a terminal.
2. Run `python app.py` (on Windows, `py app.py` also works).
3. Open [http://127.0.0.1:8000](http://127.0.0.1:8000).
4. Press Ctrl+C in the terminal to stop the application.

## Try these messages

| Message | Expected intent |
| --- | --- |
| Hi | greeting |
| How do I register? | enrollment |
| What are the course prices? | fees |
| Office hours | hours |
| Where are you? | address |
| Tell me more | Previous intent, when available |
| Purple elephant | unknown |

The interface displays the detected intent below each response. Campus information is illustrative and can be replaced in the rules file.

## Architecture

```mermaid
flowchart LR
    A[Browser chat] --> B[Python HTTP application]
    B --> C[Chatbot engine]
    C --> D[Normalize words and synonyms]
    D --> E[Score intent rules]
    F[rules.json] --> E
    E --> G[Select response or fallback]
    G --> B
    B --> A
```

The engine tokenizes English text, maps known synonyms, and scores phrase matches. It stores the last recognized intent in the browser conversation context for follow-ups. This is dictionary-based semantic matching and does not use a trained language model. Unseen paraphrases may require new rules.

## Project structure

```text
.
├── app.py              # Local HTTP application
├── engine.py           # Intent matching and response logic
├── rules.json          # Synonyms, patterns, and responses
├── index.html          # Chat interface
├── test_engine.py      # Automated tests
└── simple_chatbot.py   # Optional beginner terminal example
```

## Run tests

```bash
python -m unittest -v
```

## Customize

Edit `rules.json` to add a rule with an `intent`, a list of `patterns`, a `reply`, and optionally a `detail` for follow-ups. Add related words to `synonyms` and restart the application. Update the tests when adding new behavior.

## Technologies

Python · HTML · CSS · JavaScript · JSON · Python unittest
