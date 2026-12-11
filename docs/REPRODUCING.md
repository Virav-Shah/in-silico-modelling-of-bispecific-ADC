# Reproduction guide

Commands below run from the project root unless stated otherwise. For a no-install introduction, use `python3 project.py overview`. Full searches and training overwrite named output files: use a second checkout to preserve reference results.

## Environment

The historical working environment is Python 3.14 with versions pinned in `requirements.txt`. Create a virtual environment and install those dependencies:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python project.py check
```

On Windows use `.venv\Scripts\activate`. A fresh dependency installation has not been validated on every platform. The `environment/` and experiment configuration files record the original runtime.

`project.py` runs commands with the active interpreter and defaults to noninteractive plots and one BLAS thread. Individual scientific scripts generally use multiple ODE workers. When running scripts directly, set `MPLBACKEND=Agg`, `OPENBLAS_NUM_THREADS=1` and `OMP_NUM_THREADS=1` yourself as needed.

## Inspect before rerunning

```bash
python project.py overview
python project.py list
python project.py run pinn-verify
python project.py run pinn-predict --log-rates 4 -2 4 -2
```

The predictor loads saved weights, scaling and training arrays. It returns predictions, not ODE-certified designs. Its biological inputs are fixed. `check` runs project-layout tests, eight reconstruction tests and final checkpoint/partition verification; it does not train or search.

## Notebook route

```bash
jupyter lab notebooks/
```

The five numbered notebooks are ordered as reconstruction, intermediate extensions, robust optimisation, search boundaries, and saved PINN results. Their first code cell finds the checkout root, so their paths work with kernels started in either the root or `notebooks/`.

For notebooks 01–03, Restart Kernel and Run All performs substantial calculations. Notebook 04 defaults to using saved completed search runs; set `REUSE_SAVED_RUNS=False` only if you intend to rerun the study. Notebook 05 only displays existing results. Report-generating cells are isolated in `reports/notebook_cells/`.

## Reconstruction and calibration

```bash
python -m unittest discover -s reconstruction -v
python reconstruction/run.py --grid 5 --nfe 240 --seed 8407
python reconstruction/prototype.py --nfe 576 --seeds 8407 2026
python reconstruction/validate_prototype.py
python reconstruction/calibration_sensitivity.py
```

`run.py` is the initial reconstruction, while `prototype.py` calibrates effective physiology. The fuller calibrated workflow also exists in notebook 01. These are related historical implementations, not interchangeable interfaces. Outputs go to `results/reconstruction/` and `results/calibrated_prototype/`.

## Mechanism comparisons and figures

```bash
python project.py run mechanisms
python project.py run mechanism-plots
python project.py run mechanism-figures
python studies/mechanism_figures/prepare_numbers.py
python studies/mechanism_figures/clear_internalisation.py
python studies/mechanism_figures/internalisation_all_groups.py
python project.py run overview-plots
```

`mechanisms` searches under different biological mechanisms and policies. `mechanism-plots` produces comparison figures, tables and policy summaries. `mechanism-figures` reuses the saved sweep if available and simulates it otherwise. `prepare_numbers.py` exports numerical tables and refreshes provenance.

Additional focused experiments:

```bash
python studies/complex_internalisation/run.py
python studies/complex_internalisation/plot.py
python studies/adc_timecourses/run.py
python studies/adc_timecourses/plot.py
python studies/adc_timecourses/run_low.py
python studies/adc_timecourses/plot_low.py
```

Outputs are in the matching `results/` folders. The time-course study includes its own monospecific comparator; it is distinct from the main reusable model.

## Regression-assisted optimisation

```bash
python project.py run ml-search
python project.py run ml-fair-comparison
python project.py run ml-plots
```

Run in that order. The fair comparison counts model-selection simulations, balancing the total budget at 224 combinations per method/seed. Validation wall time is stored in structured JSON, so no discarded console log is required. Results and per-seed data live in `results/ml_search/`.

## PINN experiments

Initial multi-condition trial:

```bash
python project.py run pinn-data
python project.py run pinn-initial --seconds 360
python src/pinn_training/check_artifacts.py
```

Balanced follow-up, using the initial trial's partitions:

```bash
python project.py run pinn-balanced
python src/pinn_training/balanced_audit.py
python src/pinn_training/balanced_paired_audit.py
python src/pinn_training/balanced_candidate_audit.py
```

Single-condition PINN/GP benchmark:

```bash
python project.py run pinn-single
python project.py run pinn-plots
python project.py run pinn-verify
```

The initial and balanced runs have short, wall-time-based training budgets. The single-condition benchmark has its own configured budget and larger dataset. Hardware and library versions affect the number of updates and resulting weights. To reproduce the recorded predictions, load the included checkpoints rather than expecting new training to recover identical weights.

## Reproducibility boundaries

- Numerical arrays, fitted weights and original configurations are preserved during the project redesign.
- Paths have changed; `docs/history/path_migration.json` maps the earlier layout to the current one.
- Historical manifests retain original source paths and dates as provenance, not as current run commands.
- Checkpoint checks compare the unchanged core ODE source hash with the training configuration.
- A numerically consistent reconstruction is not experimental validation or exact reproduction of the original authors' code.
- Generated figures and validation JSON may contain refreshed runtime metadata if you rerun plotting/audits.

## Optional report generation

Standalone report builders are in `reports/`; read its README first. They are not required for modelling, prediction or the primary plots. Some produce additional notebook viewers or overwrite figures. Use a working copy for optional reports.
