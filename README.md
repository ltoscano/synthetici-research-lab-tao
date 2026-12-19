# The Agentic Observatory

Mosaico pubblico, in italiano e in inglese, di paper, ricerche, casi aziendali, post tecnici e libri recenti su migrazione di codebase legacy, software factory agentiche e nuovi modi di fare ingegneria del software con l’intelligenza artificiale.

Ogni scheda dice in parole semplici che cosa è stato fatto, perché è importante, che tipo di prova porta e dove si legge la sorgente.

## Proporre un contenuto

Chiunque può proporre un lavoro con una issue o con una pull request. Leggi [CONTRIBUTING.md](CONTRIBUTING.md).

## Struttura

- `content/works/`: una scheda JSON per lavoro.
- `scripts/validate.py`: controlli su campi, date, duplicati e lingue.
- `scripts/build.py`: genera il sito statico in `site/`.
- `.github/workflows/deploy.yml`: pubblica su GitHub Pages a ogni push su `main`.

## Licenza

Descrizioni e dati dell’hub: CC BY 4.0. Codice del sito: MIT.
