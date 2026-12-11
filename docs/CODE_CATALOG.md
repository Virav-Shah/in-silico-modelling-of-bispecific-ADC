# Code catalogue

The research Python files is listed below. Files in `reports/` are optional reporting helpers, not part of the scientific execution path. Notebook cells are described separately.

## `reconstruction/calibration_sensitivity.py`

Illustrative landmark-reading uncertainty; ranges are not statistical CIs.

Top-level functions/classes: `main`.

## `reconstruction/model.py`

Mechanistic equations, parameters, state transitions and numerical integration.

Top-level functions/classes: `Parameters`, `densities`, `initial`, `rhs`, `simulate`, `endpoints`.

## `reconstruction/prototype.py`

Calibrate shared effective physiology, optimise candidate rates and assess sensitivity.

Top-level functions/classes: `save_csv`, `evaluate`, `calibrate`, `scenario_params`, `trajectory`, `baseline`, `search`, `audit`, `plot`, `main`.

## `reconstruction/run.py`

Run reconstructed paper workflow. Every output is explicitly non-exact.

Top-level functions/classes: `write_csv`, `trajectories`, `sweep`, `sweeps`, `optimize`, `main`.

## `reconstruction/test_model.py`

Drug/receptor conservation, symmetry, limits, Emax weighting and solver checks.

Top-level functions/classes: `ModelTests`.

## `reconstruction/validate_prototype.py`

Cross-solver and limiting-case validation of generated prototype candidates.

Executes sequentially as a script; inspect its input/output paths before running.

## `src/mechanism_comparison/__init__.py`

Controlled comparisons of processes included in the V5 ADC model.

Executes sequentially as a script; inspect its input/output paths before running.

## `src/mechanism_comparison/model.py`

Mechanistic equations, parameters, state transitions and numerical integration.

Top-level functions/classes: `Scenario`, `density`, `make_rhs`, `KillModel`, `check_inputs`, `integrate`, `assess`.

## `src/mechanism_comparison/plot_results.py`

Recreate scientific figures and numerical comparison outputs from saved results.

Top-level functions/classes: `save`, `make_plots`.

## `src/mechanism_comparison/study.py`

Seeded mechanism/policy optimisation and fixed-design comparisons.

Top-level functions/classes: `evaluate`, `margin`, `front`, `search`, `run_all`.

## `src/ml_training/fair_comparison.py`

Compare equal total ODE budgets including regression model-selection samples.

Top-level functions/classes: `main`.

## `src/ml_training/plot_results.py`

Recreate scientific figures and numerical comparison outputs from saved results.

Top-level functions/classes: `save`, `endpoints`, `box`, `arrow`.

## `src/ml_training/run_trial.py`

Regression model selection, active sampling, direct NSGA-II and held-out evaluation.

Top-level functions/classes: `convert`, `labels`, `ev`, `evaluate`, `lhs`, `arrays`, `feasible`, `front`, `metrics`, `Regressor`, `choose`, `poolgen`, `verified`, `stats`, `main`.

## `src/pinn_training/balanced_audit.py`

Independent checks of trajectory dynamics, beyond enforced accounting.

Top-level functions/classes: `main`.

## `src/pinn_training/balanced_candidate_audit.py`

One-shot ODE audit of proposed candidates; not an optimisation benchmark.

Top-level functions/classes: `main`.

## `src/pinn_training/balanced_model.py`

Nonnegative interval network with inventory accounting and exact initial conditions.

Top-level functions/classes: `BalancedNet`.

## `src/pinn_training/balanced_paired_audit.py`

Compare both predictors on the same union of ODE-audited candidate designs.

Top-level functions/classes: `main`.

## `src/pinn_training/balanced_trial.py`

Balanced physics-loss trial and matched supervised-network comparison.

Top-level functions/classes: `collocation`, `norms`, `fit`, `check`, `main`.

## `src/pinn_training/check_artifacts.py`

Post-run reproducibility, shape, derivative and checkpoint integrity checks.

Top-level functions/classes: `main`.

## `src/pinn_training/data.py`

ODE trajectory generation, partitioning, input configuration and equation checks.

Top-level functions/classes: `trajectory`, `one`, `coordinates`, `generate`, `preflight`.

## `src/pinn_training/physics.py`

Differentiable PyTorch implementation of the ODE and inventory constraints.

Top-level functions/classes: `tensor`, `Physics`.

## `src/pinn_training/plot_single_condition.py`

Recreate the final PINN/GP accuracy, trajectory and training figures without a report.

Top-level functions/classes: `save`, `main`.

## `src/pinn_training/single_condition_predict.py`

Load the two saved checkpoints and predict cell killing from four log rates.

Top-level functions/classes: `predict`.

## `src/pinn_training/single_condition_trial.py`

Final reference-condition PINN and Gaussian-process training/test benchmark.

Top-level functions/classes: `write`, `solve`, `dataset`, `prediction`, `fit_pinn`, `GP`, `main`.

## `src/pinn_training/single_condition_verify.py`

Check checkpoint prediction agreement, partitions, provenance and result viewer.

Top-level functions/classes: `main`.

## `src/pinn_training/train.py`

Initial trajectory PINN, residual loss, checkpoint selection and feasibility gate.

Top-level functions/classes: `endpoints`, `aggregate`, `accuracy`, `TrajectoryNet`, `sample_collocation`, `physical_metrics`, `fit`, `main`.

## `reports/notebook_cells/Bispecific_ADC_Binding_Search_Limits_cell_11.py`

Optional report/notebook-generation helper. Study-specific calculation, plotting or validation helper; see named functions below.

Top-level functions/classes: `render_conclusions`.

## `reports/notebook_cells/Bispecific_ADC_Modelling_cell_26.py`

Optional report/notebook-generation helper. Study-specific calculation, plotting or validation helper; see named functions below.

Top-level functions/classes: `num`, `sci`, `table_row`, `tex_escape`.

## `reports/mechanism_figures/clear_internalisation.py`

Optional report/notebook-generation helper. Study-specific calculation, plotting or validation helper; see named functions below.

Top-level functions/classes: `save`.

## `reports/mechanism_figures/prepare_numbers.py`

Optional report/notebook-generation helper. Study-specific calculation, plotting or validation helper; see named functions below.

Executes sequentially as a script; inspect its input/output paths before running.

## `reports/reconstruction/report_prototype.py`

Optional report/notebook-generation helper. Study-specific calculation, plotting or validation helper; see named functions below.

Top-level functions/classes: `main`.

## `reports/src/mechanism_comparison/interpret.py`

Optional report/notebook-generation helper. Study-specific calculation, plotting or validation helper; see named functions below.

Top-level functions/classes: `write_observations`.

## `reports/src/mechanism_comparison/report.py`

Optional report/notebook-generation helper. Study-specific calculation, plotting or validation helper; see named functions below.

Top-level functions/classes: `save`, `make_report`.

## `reports/src/ml_training/export_data.py`

Optional report/notebook-generation helper. Study-specific calculation, plotting or validation helper; see named functions below.

Executes sequentially as a script; inspect its input/output paths before running.

## `reports/src/ml_training/report_trial.py`

Optional report/notebook-generation helper. Study-specific calculation, plotting or validation helper; see named functions below.

Top-level functions/classes: `save`, `endpoints`, `box`, `arrow`.

## `reports/src/pinn_training/balanced_report.py`

Optional report/notebook-generation helper. Study-specific calculation, plotting or validation helper; see named functions below.

Top-level functions/classes: `save`, `main`.

## `reports/src/pinn_training/report.py`

Optional report/notebook-generation helper. Study-specific calculation, plotting or validation helper; see named functions below.

Top-level functions/classes: `save`, `main`.

## `reports/src/pinn_training/single_condition_report.py`

Optional report/notebook-generation helper. Study-specific calculation, plotting or validation helper; see named functions below.

Top-level functions/classes: `save`, `main`.

## `studies/adc_timecourses/model.py`

Mechanistic equations, parameters, state transitions and numerical integration.

Top-level functions/classes: `Scenario`, `density`, `make_rhs`, `KillModel`, `check_inputs`, `integrate`, `assess`.

## `studies/adc_timecourses/plot.py`

Study-specific calculation, plotting or validation helper; see named functions below.

Executes sequentially as a script; inspect its input/output paths before running.

## `studies/adc_timecourses/plot_low.py`

Study-specific calculation, plotting or validation helper; see named functions below.

Executes sequentially as a script; inspect its input/output paths before running.

## `studies/adc_timecourses/run.py`

Study-specific calculation, plotting or validation helper; see named functions below.

Top-level functions/classes: `run`.

## `studies/adc_timecourses/run_low.py`

Study-specific calculation, plotting or validation helper; see named functions below.

Top-level functions/classes: `run`.

## `studies/complex_internalisation/plot.py`

Study-specific calculation, plotting or validation helper; see named functions below.

Executes sequentially as a script; inspect its input/output paths before running.

## `studies/complex_internalisation/run.py`

Study-specific calculation, plotting or validation helper; see named functions below.

Top-level functions/classes: `run`.

## `studies/plot_overview.py`

Presentation figures drawn from saved notebook results; no new model fitting.

Top-level functions/classes: `save`.

## `studies/mechanism_figures/clear_internalisation.py`

Study-specific calculation, plotting or validation helper; see named functions below.

Top-level functions/classes: `save`.

## `studies/mechanism_figures/internalisation_all_groups.py`

Study-specific calculation, plotting or validation helper; see named functions below.

Executes sequentially as a script; inspect its input/output paths before running.

## `studies/mechanism_figures/make_plots.py`

Study-specific calculation, plotting or validation helper; see named functions below.

Top-level functions/classes: `save`, `compute`, `main`.

## `studies/mechanism_figures/prepare_numbers.py`

Study-specific calculation, plotting or validation helper; see named functions below.

Executes sequentially as a script; inspect its input/output paths before running.

## `project.py`

Dependency-free saved-result overview and a task launcher for scientific scripts. `check` runs layout/model tests and saved-checkpoint verification.

## `tests/test_project_layout.py`

Checks launcher targets, notebook-root detection, source syntax and the model hash used for training.

## Notebooks

| Notebook | Purpose |
|---|---|
| 01_calibrated_reconstruction.ipynb | Calibrated baseline, density/binding sweeps and optimisation. Report cell removed. |
| 02_mechanistic_extensions.ipynb | Intermediate biological extensions, validation, sensitivities and subgroup results. |
| 03_robust_optimisation.ipynb | Final robust multiobjective optimisation and numerical output tables. |
| 04_search_boundary_sensitivity.ipynb | Search-domain sensitivity and convergence; report cell removed. |
| 05_pinn_prediction_results.ipynb | Display saved final experiment without retraining. |
