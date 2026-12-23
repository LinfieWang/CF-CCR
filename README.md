# Coarse-to-Fine Corotational-Compliance Registration for Intraoperative Liver Deformation Correction From Partial Surfaces

> Project demonstration and standalone evaluation example accompanying the CF-CCR manuscript. The full registration solver and public phantom and simulation configurations will be released after acceptance.

## Single-Core Runtime Demo (Human CT)

https://github.com/user-attachments/assets/2bcaf4aa-2cb3-419a-adc4-25707e801639

The video shows 1× wall-clock registration on **Human CT Case 01** (66 vascular landmarks, simulated 50% anterior surface coverage, rigid mean TRE **4.217 mm**) running on a single CPU core with no GPU:

| Processor | Online registration time | Final mean TRE |
| --- | ---: | ---: |
| Intel Xeon Platinum 8470Q | 5.15 s | 2.796 mm |
| Intel Core i7-6700K | 9.74 s | 2.790 mm |

A few notes on the timing and visualization:

- Each timer tracks a single online registration run on one CPU core, excluding offline setup, file I/O, ICP rigid alignment, profiling statistics, terminal screening, scoring, and rendering. The Core i7-6700K timing comes from a separate single-case run.
- For playback, the mesh is interpolated between checkpoints from matching replays that reproduce the exact final vertex positions. The colorbar caps at 20 mm for contrast, while mean TRE is computed from the unclipped distances.
- Case 01 uses the primary CT setting from Fig. 4(d) (Supplementary Video 3 accompanying the manuscript shows an auxiliary setting on the same case). Across all 40 human CT pairs at 50% coverage, mean TRE drops from **12.871 mm** after rigid alignment to **5.834 mm**, improving on 37/40 cases.

## Standalone Evaluation Example

The liver registration solver is not included in this preview. Instead, we provide a small synthetic cube example (729 known target points with a precomputed displacement field) so you can run the TRE evaluation and plotting scripts directly.

Requires Python 3.10+ (tested on Python 3.13):

```bash
python -m pip install -r requirements.txt
python examples/evaluate_demo.py
python examples/visualize_demo.py
```

`evaluate_demo.py` prints the mean and 95th-percentile (P95) target error in the synthetic cube's own units, and `visualize_demo.py` saves the error plot to `outputs/synthetic_evaluation.png`.

| Synthetic cube | Mean TRE | P95 TRE |
| --- | ---: | ---: |
| Initial | 0.9198919 | 1.1423905 |
| CF-CCR (precomputed) | 0.0787254 | 0.1422048 |

## Data Source

The human CT demonstration is adapted from the [Liver-DIR-QA dataset](https://zenodo.org/records/13738577) by Zhang et al. ([CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)). We simulated 50% anterior surface coverage and rendered the registration results and vascular landmark errors. No original dataset files are redistributed in this repository.

- Z. Zhang et al., "A vessel bifurcation liver CT landmark pair dataset for evaluating deformable image registration algorithms," *Med. Phys.* 52(1), 703-715 (2025). [DOI](https://doi.org/10.1002/mp.17507) | [Zenodo](https://doi.org/10.5281/zenodo.13738577)

## Code Availability and License

Once the manuscript is accepted, we will release the registration solver, full evaluation code, and configurations for the public phantom and simulation experiments, subject to the respective dataset and baseline licenses. The full citation and DOI will be added here after publication.

The example code in this repository is provided for non-commercial academic research under the [research license](LICENSE).
