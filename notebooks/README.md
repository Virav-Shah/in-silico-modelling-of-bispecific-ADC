# Notebooks: read in this order

| Notebook | Purpose | Does Run All perform expensive work? |
|---|---|---|
| [01 — Calibrated reconstruction](01_calibrated_reconstruction.ipynb) | Reconstruct binding/uptake and calibrate effective physiology | Yes: sweeps and searches |
| [02 — Mechanistic extensions](02_mechanistic_extensions.ipynb) | Explore additional biology and subgroup effects | Yes: simulations and searches |
| [03 — Robust optimisation](03_robust_optimisation.ipynb) | Search trade-offs across three assumed conditions | Yes: multiobjective search |
| [04 — Search boundary sensitivity](04_search_boundary_sensitivity.ipynb) | Investigate dependence on rate bounds and budget | Reuses saved runs by default; new runs are expensive |
| [05 — PINN prediction results](05_pinn_prediction_results.ipynb) | View saved single-condition PINN/GP outputs | No training |

Launch with `jupyter lab notebooks/` from the checkout root. The first code cell resolves all result paths from the project root. The historical names V1/V3/V5 refer to research stages, not independent software releases; see the experiment guide for their relationship.
