# Versions anglaises des documents du corpus

Elles servent à la séance 3 (comparer un modèle anglais et un modèle français sur le même texte),
et à traduire nous-mêmes un passage si besoin. Les notebooks qui construisent le corpus de recherche ne lisent que
`corpus/documents/` : ce dossier n'y est pas mélangé.

Même numérotation que dans `corpus/documents/`.

| N° | Fichier | État | Source |
|---|---|---|---|
| 1 | `01-gdpr-regulation-2016-679.pdf` | **à télécharger à la main** | [EUR-Lex, PDF anglais](https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=CELEX:32016R0679) |
| 2 | — | pas de version anglaise publiée du guide CNIL 2024 trouvée | |
| 3 | `03-edpb-guidelines-4-2019-data-protection-by-design-and-by-default.pdf` | présent (31 pages) | [edpb.europa.eu](https://www.edpb.europa.eu/sites/default/files/files/file1/edpb_guidelines_201904_dataprotection_by_design_and_by_default_v2.0_en.pdf) |
| 4 | `04-ifrs9-regulation-2016-2067.pdf` | **à télécharger à la main** | [EUR-Lex, PDF anglais](https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=CELEX:32016R2067) |
| 5 | `05-eba-gl-2017-06-accounting-for-expected-credit-losses.pdf` | présent (42 pages) | [eba.europa.eu](https://www.eba.europa.eu/regulation-and-policy/accounting-and-auditing/guidelines-on-accounting-for-expected-credit) |
| 6 | `06-bcbs-d350-credit-risk-and-accounting-for-expected-credit-losses.pdf` | présent (36 pages) | [bis.org](https://www.bis.org/bcbs/publ/d350.htm) |
| 7 | `07-solvency2-directive-2009-138-consolidated-2025.pdf` | **à télécharger à la main** | [EUR-Lex, PDF anglais, version du 17.1.2025](https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=CELEX:02009L0138-20250117) |
| 8 | `08-solvency2-delegated-regulation-2015-35-extracts.pdf` | **à télécharger à la main, puis extraire** | [EUR-Lex, PDF anglais complet](https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=CELEX:32015R0035) |
| 9 | `09-eiopa-guidelines-system-of-governance.pdf` | **à télécharger à la main** | [eiopa.europa.eu](https://www.eiopa.europa.eu/publications/guidelines-system-governance_en) |
| 10 | `10-eiopa-guidelines-orsa.pdf` | **à télécharger à la main** | [eiopa.europa.eu](https://www.eiopa.europa.eu/system/files/2022-10/eiopa_guidelines_on_orsa_en.pdf) |

EUR-Lex et le site de l'EIOPA bloquent les téléchargements automatiques (page de vérification, erreur 429) :
il faut ouvrir les liens dans un navigateur et enregistrer les PDF sous les noms du tableau.

Pour le règlement délégué 2015/35, on garde les mêmes pages que l'extrait français (valorisation et formule standard du SCR) :

```bash
uv run python scripts/extraire_pages.py ~/Téléchargements/CELEX_32015R0035_EN_TXT.pdf \
    corpus/documents-en/08-solvency2-delegated-regulation-2015-35-extracts.pdf 25-29,59-143
```

Le Journal officiel a la même pagination dans toutes les langues : les pages 25-29 et 59-143 correspondent aux mêmes articles.
Les conditions de réutilisation sont celles des versions françaises (voir `corpus/README.md`).
