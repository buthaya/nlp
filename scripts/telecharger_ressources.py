"""Télécharge à l'avance les modèles HuggingFace d'une séance, pour ne pas attendre pendant le TP.

En local, la veille de la séance :

    uv run python scripts/telecharger_ressources.py --seance 2
    uv run python scripts/telecharger_ressources.py            # toutes les séances

Dans Colab, la première cellule de chaque notebook lance ce script : exécutez-la dès 18h30.
Les modèles sont gardés dans le cache de HuggingFace (~/.cache/huggingface) et ne sont téléchargés qu'une fois.
"""

import argparse
import os
import sys
from pathlib import Path

os.environ.setdefault("TRANSFORMERS_VERBOSITY", "error")  # masque les rapports de chargement

# (nom du modèle, façon de le charger)
MODELES = {
    1: [],
    2: [
        ("almanach/camembert-base", "mlm"),
        ("intfloat/multilingual-e5-small", "phrases"),
        ("cross-encoder/mmarco-mMiniLMv2-L12-H384-v1", "reclasseur"),
    ],
    3: [
        ("google-bert/bert-base-uncased", "mlm"),
        ("yiyanghkust/finbert-pretrain", "finbert"),
        ("almanach/camembert-base", "mlm"),
        ("google-bert/bert-base-multilingual-cased", "mlm"),
        ("intfloat/multilingual-e5-small", "phrases"),
    ],
    4: [
        ("intfloat/multilingual-e5-small", "phrases"),
    ],
    5: [
        ("Qwen/Qwen3-0.6B-Base", "causal"),
        ("Qwen/Qwen3-0.6B", "causal"),
    ],
    6: [
        ("Qwen/Qwen3-0.6B", "causal"),
        ("Qwen/Qwen3-1.7B", "causal"),
    ],
}


def charger(nom: str, facon: str) -> None:
    if facon == "phrases":
        from sentence_transformers import SentenceTransformer
        SentenceTransformer(nom, device="cpu")
    elif facon == "reclasseur":
        from sentence_transformers import CrossEncoder
        CrossEncoder(nom, device="cpu")
    elif facon == "causal":
        # modèle génératif : on télécharge seulement les fichiers, sans le charger en mémoire
        from huggingface_hub import snapshot_download
        snapshot_download(nom, allow_patterns=["*.json", "*.safetensors", "*.txt"])
    elif facon == "finbert":
        # ce modèle n'a pas de configuration de tokeniseur : on la donne explicitement
        from transformers import BertForMaskedLM, BertTokenizerFast
        BertTokenizerFast.from_pretrained(nom, do_lower_case=True)
        BertForMaskedLM.from_pretrained(nom)
    else:
        from transformers import AutoModelForMaskedLM, AutoTokenizer
        AutoTokenizer.from_pretrained(nom)
        AutoModelForMaskedLM.from_pretrained(nom)


def taille_cache(noms: set[str]) -> float:
    try:
        from huggingface_hub import scan_cache_dir
        return sum(r.size_on_disk for r in scan_cache_dir().repos if r.repo_id in noms) / 1e9
    except Exception:
        return float("nan")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--seance", type=int, choices=sorted(MODELES), help="numéro de la séance (toutes par défaut)")
    args = parser.parse_args()

    racine = Path(__file__).resolve().parent.parent
    pdf = list((racine / "corpus" / "documents").glob("*.pdf"))
    print(f"Corpus : {len(pdf)} PDF dans corpus/documents" + ("" if len(pdf) == 10 else "  ⚠ il en manque : refaites un git pull"))

    seances = [args.seance] if args.seance else sorted(MODELES)
    a_charger = []
    for s in seances:
        for m in MODELES[s]:
            if m not in a_charger:
                a_charger.append(m)
    if not a_charger:
        print("Aucun modèle à télécharger pour cette séance.")
        return 0

    erreurs = 0
    for i, (nom, facon) in enumerate(a_charger, 1):
        print(f"[{i}/{len(a_charger)}] {nom} …", flush=True)
        try:
            charger(nom, facon)
        except Exception as e:  # on continue avec les autres modèles
            erreurs += 1
            print(f"   ÉCHEC : {type(e).__name__} : {str(e)[:200]}")
    print(f"\nModèles en cache : {taille_cache({n for n, _ in a_charger}):.1f} Go")
    print("Tout est prêt." if not erreurs else f"{erreurs} modèle(s) en échec : vérifiez la connexion et relancez.")
    return 1 if erreurs else 0


if __name__ == "__main__":
    sys.exit(main())
