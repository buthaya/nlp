# NLP & LLM · DU IA : Finance & Actuariat

Module « NLP — Traitement du Langage Naturel - LLM » du Diplôme Universitaire IA : Finance & Actuariat,
Sorbonne Université, 2026-2027. 8 séances de 2h30 (18h30-21h), sur Zoom, en français.

Ce dépôt contient ce dont vous avez besoin pour les TP : les notebooks, le corpus et les questions d'évaluation.
Les notebooks de chaque séance y sont ajoutés avant la séance : faites un `git pull` avant chaque séance.
Après la séance, on ajoute le cours (en HTML et en PDF) et le corrigé du TP.

## Les séances

| # | Date | Séance | Notebook | Cours | Corrigé |
|---|---|---|---|---|---|
| 1 | lun. 14/12 | Tokenisation, Word2Vec, BM25 | [`tp-bm25.ipynb`](seances/01-tokenisation-et-word2vec/tp-bm25.ipynb) | [HTML](seances/01-tokenisation-et-word2vec/slides.html) · [PDF](seances/01-tokenisation-et-word2vec/slides.pdf) | [`tp-bm25-corrige.ipynb`](seances/01-tokenisation-et-word2vec/tp-bm25-corrige.ipynb) |
| 2 | mar. 15/12 | BERT et RoBERTa | [`tp-recherche-dense.ipynb`](seances/02-bert-et-roberta/tp-recherche-dense.ipynb) | [HTML](seances/02-bert-et-roberta/slides.html) · [PDF](seances/02-bert-et-roberta/slides.pdf) | [`tp-recherche-dense-corrige.ipynb`](seances/02-bert-et-roberta/tp-recherche-dense-corrige.ipynb) |
| 3 | mer. 16/12 | FinBERT | [`tp-choisir-son-encodeur.ipynb`](seances/03-finbert/tp-choisir-son-encodeur.ipynb) | [HTML](seances/03-finbert/slides.html) · [PDF](seances/03-finbert/slides.pdf) | [`tp-choisir-son-encodeur-corrige.ipynb`](seances/03-finbert/tp-choisir-son-encodeur-corrige.ipynb) |
| 4 | lun. 21/12 | Classification et NER | [`tp-etiqueter-les-passages.ipynb`](seances/04-classification-et-ner/tp-etiqueter-les-passages.ipynb) | [HTML](seances/04-classification-et-ner/slides.html) · [PDF](seances/04-classification-et-ner/slides.pdf) | [`tp-etiqueter-les-passages-corrige.ipynb`](seances/04-classification-et-ner/tp-etiqueter-les-passages-corrige.ipynb) |
| 5 | mar. 22/12 | GPT, Claude et prompting avancé | [`tp-faire-parler-un-llm.ipynb`](seances/05-gpt-claude-prompting-avance/tp-faire-parler-un-llm.ipynb) | après la séance | après la séance |
| 6 | mer. 23/12 | Fine-tuning, LoRA et QLoRA | [`tp-adapter-un-llm.ipynb`](seances/06-fine-tuning-lora-qlora/tp-adapter-un-llm.ipynb) | après la séance | après la séance |
| 7 | lun. 4/01 | RAG | ajouté avant la séance | après la séance | après la séance |
| 8 | mar. 5/01 | LangChain, chaînes et agents | ajouté avant la séance | après la séance | après la séance |

Le cours en HTML s'ouvre dans un navigateur, sans connexion : flèches gauche et droite pour avancer, F pour le plein écran.
Il se télécharge depuis la page du fichier sur GitHub (bouton « Download raw file ») ; GitHub ne l'affiche pas lui-même.
Le PDF montre chaque slide dans son état final. Les quiz notés n'y sont pas.

## Le projet

Projet **individuel**, défini par le syllabus du module : construire un assistant IA ou un pipeline NLP appliqué à
un cas d'usage financier ou réglementaire, au choix parmi trois sujets :

- un assistant réglementaire RAG : répondre à des questions sur des documents réglementaires ;
- la classification de rapports financiers : catégoriser des rapports annuels et en extraire des indicateurs ;
- l'extraction d'entités contractuelles : extraire clauses et entités de contrats financiers.

Livrables : un notebook ou une application commentée, et des slides. Soutenance de 20 minutes, suivie de 10 minutes
de questions. Les attentes, les données disponibles et la grille d'évaluation sont présentées en séance 8.

## Installation

Le cours utilise Python 3.12 et [uv](https://docs.astral.sh/uv/), qui installe la bonne version de Python et les paquets pour vous.

1. Installer uv :
   - macOS / Linux : `curl -LsSf https://astral.sh/uv/install.sh | sh`
   - Windows (PowerShell) : `powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"`
2. Récupérer le dépôt et installer l'environnement :
   ```bash
   git clone https://github.com/buthaya/nlp.git
   cd nlp
   uv sync
   ```
3. Vérifier que tout marche :
   ```bash
   uv run python scripts/verifier_installation.py
   ```
4. Lancer Jupyter : `uv run jupyter lab`, puis ouvrir le notebook de la séance.

Si votre machine pose problème, chaque notebook s'ouvre aussi dans Google Colab (Fichier › Importer le notebook › GitHub,
puis l'adresse de ce dépôt) : la première cellule installe les paquets et télécharge le dépôt.

## Avant chaque séance

1. À la racine du dépôt : `git pull`, pour récupérer le notebook du jour.
2. Ouvrez le notebook et lancez sa première cellule. Si elle tourne sans erreur, vous êtes prêts.

À partir de la séance 2, les TP utilisent des modèles pré-entraînés téléchargés depuis HuggingFace.
On lance leur téléchargement pendant le dernier TP de la séance précédente, pour ne pas l'attendre ensuite :

| Pour la séance | Commande, lancée pendant le dernier TP de la séance d'avant | Taille |
|---|---|---|
| 2 | `uv run python scripts/telecharger_ressources.py --seance 2`, ou la première cellule du notebook, lancée dès 18h30 | environ 1,4 Go |
| 3 | `uv run python scripts/telecharger_ressources.py --seance 3` | environ 3 Go, dont 0,9 Go déjà téléchargé pour la séance 2 |
| 5 | `uv run python scripts/telecharger_ressources.py --seance 5` | environ 2,7 Go |
| 6 | `uv run python scripts/telecharger_ressources.py --seance 6`, ou la section 9 du notebook de la séance 5 | environ 4 Go de plus |

Les modèles sont gardés dans `~/.cache/huggingface` : ils ne se téléchargent qu'une fois par machine.

**Dans Colab**, rien ne se garde d'une session à l'autre : ouvrez le notebook dès 18h30, choisissez le GPU
(Exécution › Modifier le type d'exécution › T4), puis lancez la première cellule. Elle télécharge les modèles
pendant l'introduction, en quelques minutes.

## Le corpus

Dix textes réglementaires publics en français (RGPD, IFRS 9, Solvabilité II), dans `corpus/documents/`.
Leur liste et leurs sources sont dans [`corpus/README.md`](corpus/README.md).

## Avec un copilot

Si vous travaillez avec un assistant de code (Copilot, Claude, Codex…), il lit [AGENTS.md](AGENTS.md) :
il vous aidera à comprendre plutôt qu'à répondre à votre place, et il ne remplira pas les cellules « ✍️ Sans IA ».
