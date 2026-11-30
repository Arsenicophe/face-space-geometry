# Lancer le protocole sur Colab

Notebook : <https://colab.research.google.com/github/Arsenicophe/face-space-geometry/blob/main/notebooks/colab.ipynb>.
Le détail des choix est dans `docs/protocole.md`.

## À chaque session

1. **Exécution → Modifier le type d'exécution → GPU** (L4 ou A100 de préférence).
2. Cellule **1** : monte Drive, clone ou met à jour le code, installe pytorch-metric-learning.
3. Cellule **2** : copie le zip de CelebA sur le disque local et construit le cache des
   carrés de 128 px (environ 3 minutes). Le cache disparaît à la fin de la session.

## Étapes

| Étape | Script | Rôle |
|---|---|---|
| 2 | `02_baselines.py` | mesures de base du réseau de départ (ACP 128, LDA 128) |
| 3 | `03_pilot.py` | une époque par perte : durée et budget |
| 4 | `04_tune.py` | réglage, 10 tirages par perte |
| 5 | `05_final.py` | entraînements finaux, graines 0, 1, 2 |
| 6 | `06_evaluate.py --split val` | évaluation sur la validation |
| 7 | `06_evaluate.py --split test --confirm-test` | test, une seule fois |
| – | `07_figures.py` | figures d'une évaluation |
| – | `08_classical.py` | Eigenfaces, Fisherfaces, LBP (processeur) |

- **Reprise** : après une coupure, refaire les cellules 1 et 2 puis relancer la même
  cellule. Les runs terminés sont sautés, le run interrompu reprend à sa dernière époque.
- **Verrou** : une étape déjà prise par une autre session refuse de démarrer. Si cette
  session est arrêtée, attendre 15 minutes ou ajouter `--force`.
- **Tirage divergé** : arrêté et noté `diverged` dans son `result.json` ; le réglage
  continue.
- **Test** : `TEST_CONSULTED.json` est écrit avant la lecture ; une seconde lecture est
  refusée. Après une coupure pendant la lecture : `--retry-interrupted-test`.

## Résultats

Tout est écrit dans `MyDrive/srd-degel/runs/`, un dossier par étape, jamais écrasé :

| Dossier | Contenu |
|---|---|
| `*_3_pilot/` | `pilot.json` : durées, apprentissage, budget |
| `*_4_tune_<perte>/` | `trials.json`, un dossier par tirage, `summary.csv`, `best.json` |
| `*_5_final_<perte>/` | un dossier par graine (`best.pt`, `history.csv`, `result.json`) |
| `*_6_eval_<partie>/` | `per_seed.csv`, `summary.csv`, `paired.csv`, `bootstrap.csv`, figures |
| `*_8_classical/` | vecteurs Eigenfaces, Fisherfaces, LBP |
