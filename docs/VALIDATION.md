# Validation of the project redesign

Checked on 11 December 2026 using the existing project Python environment.

## What was changed

Source modules moved from `repo/` to `src/`; notebooks are now numbered under `notebooks/`; saved outputs are grouped under descriptive `results/` folders. Initial reconstruction code moved to `reconstruction/`, optional report builders to `reports/`, and the final mechanism-figure scripts to `studies/mechanism_figures/`.

A dependency-free `project.py` entry point provides an overview, discoverable commands and a combined verification command. Documentation now introduces the project as personal computational research and explains the different modelling and learning stages. No new scientific claims or trained models were added.

## Checks performed

| Check | Result |
|---|---|
| Launcher targets, notebook root resolution, Python syntax and source provenance | Four layout tests passed |
| Reconstruction conservation, weighting, symmetry, zero-dose/target limits, detailed balance and tolerance convergence | Eight scientific tests passed |
| Final PINN and GP checkpoints against saved predictions | Passed at rtol=atol=1e-10 |
| Final data partitions, finite saved outputs and recorded ODE source hash | Passed |
| Saved-result notebook schema and in-process execution | Passed |
| All five notebook schemas | Passed |
| Robust-optimisation notebook definitions and pre-search numerical-check cells | Passed from the new layout |
| ML, PINN and mechanism plot commands | Completed successfully |
| Mechanism-figure, overview, numerical-export and internalisation plotting helpers | Completed successfully using the existing sweep cache |
| Local navigation links in the live Markdown guides | Checked for existing destinations |
| Moved result files, including training arrays and checkpoints | Preserved byte-for-byte from the previous Git commit after testing |

Plotting checks temporarily regenerated figures and metadata. The original recorded outputs were restored afterwards so this change preserves the research record rather than replacing it with newly rendered versions. Historical data/configuration strings can still contain old paths; `docs/history/path_migration.json` maps them to current locations.

## What was not repeated

Full optimisation searches, neural training, and every optional report builder were not rerun. A fresh dependency installation and cross-platform compatibility were not tested. Notebook numerical checks used in-process execution; no full Jupyter-kernel execution of the long workflows was performed.

These checks verify paths, implementation consistency and checkpoint reproducibility. They do not establish biological or clinical validity. See the model and experiment guides for the scientific scope.
