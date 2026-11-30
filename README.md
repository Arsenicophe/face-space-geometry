# face-space-geometry

How does the training loss arrange faces in the embedding space, and does it help recognise people never seen before?

Master's project (M1 Computer Science, Aix-Marseille Université, SRD 2026/27, group G07).

## What we did

- **Setup**: a ResNet-18 pretrained on ImageNet, fine-tuned on CelebA with a 128-D head on the unit sphere. Four losses are compared under identical conditions (same network, recipe, tuning budget and seeds): Triplet, Contrastive, Normalized softmax and ArcFace.
- **Baselines**: Eigenfaces, Fisherfaces and LBP, plus the pretrained network without face training.
- **Evaluation**: 951 test identities never seen during training or tuning. All choices were made on validation, and the test set was read once.
- **Measures**: retrieval (MAP@R), verification (AUC, TAR at FAR = 10⁻³) and geometry (alignment and uniformity, Wang & Isola 2020). Each loss is run with 3 seeds, with paired confidence intervals and an identity bootstrap.

## Results (test set, MAP@R %)

| Eigenfaces | LBP | Fisherfaces | ImageNet + PCA | Triplet | Contrastive | Norm. softmax | ArcFace |
|---|---|---|---|---|---|---|---|
| 1.1 | 4.2 | 12.9 | 2.5 | 43.5 | 58.3 | 66.7 | **74.2** |

- **Before AI**, photos are spread out but a person's photos are not pulled together.
- **Training on faces** pulls each person together: +31 points over the best classical method.
- **The loss shapes the rest.** Contrastive builds the tightest groups but crowds people together. The best losses balance tight groups with people spread over the whole sphere.

## Repository

| Path | Content |
|---|---|
| `src/facegeom/` | data, models, losses, training, evaluation |
| `scripts/` | pipeline, numbered in execution order (`01_build_cache` → `08_classical`) |
| `configs/` | every setting (data, training ranges, evaluation, classical methods) |
| `notebooks/colab.ipynb` | runs the pipeline on Google Colab ([guide](docs/guide_colab.md)) |
| `docs/protocole.md` | full experimental protocol and decision log (French) |
| `splits/` | identity-disjoint train / validation / test splits |
| `poster/` | poster source and figure generation |

```bash
pip install -e ".[dev]"
pytest -q
```

## Contributors

- Benaidara Arsène Mekondion
- Lonceny Keita
- Claude (Anthropic), AI assistant for code and poster layout

Expert: Stéphane Ayache.
