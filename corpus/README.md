# Corpus du fil rouge

Dix textes réglementaires publics en français, sur les trois thèmes du cas pratique : RGPD, IFRS 9, Solvabilité II.
Les PDF sont dans `documents/`, téléchargés le 9 décembre 2026 depuis les sites officiels.
Environ 1 000 pages et 9,7 Mo au total.

| # | Thème | Fichier | Document | Pages | Source |
|---|---|---|---|---|---|
| 1 | RGPD | `01-rgpd-reglement-2016-679.pdf` | Règlement (UE) 2016/679, JO L 119 du 4.5.2016 | 88 | [EUR-Lex](https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:32016R0679) |
| 2 | RGPD | `02-cnil-guide-securite-donnees-2024.pdf` | CNIL, Guide de la sécurité des données personnelles, édition 2024 | 64 | [cnil.fr](https://www.cnil.fr/fr/guide-de-la-securite-des-donnees-personnelles-nouvelle-edition-2024) |
| 3 | RGPD | `03-edpb-lignes-directrices-4-2019-...pdf` | CEPD, Lignes directrices 4/2019 relatives à l'article 25 (protection des données dès la conception et par défaut), version 2.0 | 37 | [edpb.europa.eu](https://www.edpb.europa.eu/our-work-tools/our-documents/guidelines/guidelines-42019-article-25-data-protection-design-and_fr) |
| 4 | IFRS 9 | `04-ifrs9-reglement-2016-2067.pdf` | Règlement (UE) 2016/2067 adoptant IFRS 9, JO L 323 du 29.11.2016 | 164 | [EUR-Lex](https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:32016R2067) |
| 5 | IFRS 9 | `05-eba-gl-2017-06-pertes-de-credit-attendues.pdf` | ABE, Orientations EBA/GL/2017/06 sur la gestion du risque de crédit et la comptabilisation des pertes de crédit attendues | 48 | [eba.europa.eu](https://www.eba.europa.eu/regulation-and-policy/accounting-and-auditing/guidelines-on-accounting-for-expected-credit) |
| 6 | IFRS 9 | `06-bcbs-d350-risque-de-credit-et-pertes-attendues.pdf` | Comité de Bâle, Recommandations relatives au risque de crédit et à la comptabilisation des pertes de crédit attendues (d350, décembre 2015) | 41 | [bis.org](https://www.bis.org/bcbs/publ/d350.htm) |
| 7 | Solvabilité II | `07-solvabilite2-directive-2009-138-consolidee-2025.pdf` | Directive 2009/138/CE, version consolidée du 17.1.2025 | 279 | [EUR-Lex](https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02009L0138-20250117) |
| 8 | Solvabilité II | `08-solvabilite2-reglement-delegue-2015-35-extraits.pdf` | Règlement délégué (UE) 2015/35, extraits : titre I, chapitre II (valorisation) et chapitre V (formule standard du SCR), pages 25 à 29 et 59 à 143 du JO | 90 | [EUR-Lex](https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:32015R0035) |
| 9 | Solvabilité II | `09-eiopa-orientations-systeme-de-gouvernance.pdf` | AEAPP (EIOPA), Orientations relatives au système de gouvernance | 27 | [eiopa.europa.eu](https://www.eiopa.europa.eu/publications/guidelines-system-governance_fr) |
| 10 | Solvabilité II | `10-eiopa-orientations-orsa.pdf` | AEAPP (EIOPA), Orientations relatives à l'évaluation interne des risques et de la solvabilité (ORSA) | 9 | [eiopa.europa.eu](https://www.eiopa.europa.eu/system/files/2022-10/eiopa_guidelines_on_orsa_fr.pdf) |

## Choix faits

- **Règlement délégué 2015/35** : le texte complet fait 797 pages et aurait pesé plus lourd que tous les autres
  réunis dans les scores de recherche. On garde la valorisation et la formule standard, dans la version publiée au JO
  (sans les modifications ultérieures).
- **Directive Solvabilité II** : version consolidée en vigueur. La révision par la directive (UE) 2025/2 s'applique
  à partir du 30 janvier 2027 ; une version consolidée à cette date existe déjà sur EUR-Lex si l'on veut la comparer.
- **Notice ORSA de l'ACPR** : le site de l'ACPR refuse les téléchargements automatiques. Elle reprend en grande
  partie les orientations de l'EIOPA, d'où le document n° 10.
- **Droits** : textes publics, réutilisables avec mention de la source. Le texte de la norme IFRS 9 appartient à
  l'IFRS Foundation ; l'UE autorise sa reproduction dans l'Espace économique européen.
- **Versions anglaises** : dans `documents-en/`, séparées du corpus de recherche. Trois sont présentes ;
  les autres sont à télécharger à la main (voir `documents-en/README.md`).

## Questions

- `questions/reference.csv` : 10 questions de référence ; `questions/paraphrases.csv` : les mêmes, reformulées avec d'autres mots ;
- `questions/questions_NOM.csv` : les 5 questions d'évaluation que chaque étudiant écrit en séance 1 (TP 2), dans sa copie du dépôt ;
- les questions cachées du classement (séance 7), hors du repo public.
