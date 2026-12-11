# Experiment walkthrough

This page explains the sequence of work, what each experiment tests and where to inspect its evidence. Folder names describe the experiment; historical filenames inside them are preserved for traceability.

## 1. Reconstructing and calibrating a baseline

**Question:** Can the modelling workflow be reconstructed from the article and supplement?

The initial implementation couples drug exposure, sequential binding, receptor turnover, uptake and an Emax-style effect. Tests check conservation, symmetry and limits. A follow-up calibrates effective cell burden and intracellular volume to approximate uptake landmarks from the paper, then searches binding-rate combinations.

**Learned:** calibration can align selected landmarks, but that does not recover the authors' full implementation or validate every assumption.

- Read: `notebooks/01_calibrated_reconstruction.ipynb`.
- Code: `reconstruction/model.py`, `prototype.py`, `test_model.py`.
- Evidence: `results/reconstruction/`, `results/calibrated_prototype/`.

## 2. Adding biological mechanisms

**Question:** What happens when uptake and intracellular fate are modelled in more detail?

The intermediate extension adds separate internalisation rates, recycling, linker shedding and payload movement. The later model distinguishes intact and payload-free material and integrates a concentration-dependent kill rate. One-process-at-a-time experiments compare changing a biological rate with keeping binding fixed, then reoptimising binding under the same limits.

**Learned:** faster delivery can increase effects in tumour and healthy cells together. Reoptimisation can compensate for a biological change; similar final tumour outcomes do not imply identical preferred binding rates.

- Read: `notebooks/02_mechanistic_extensions.ipynb` and `docs/MODEL_GUIDE.md`.
- Code: `src/mechanism_comparison/model.py`, `study.py` and `studies/`.
- Evidence: `results/mechanistic_extensions/`, `results/mechanism_comparison/`, `results/mechanism_figures/`.

## 3. Robust, subgroup-aware optimisation

**Question:** Can designs be selected without hiding a large effect in a small healthy subgroup?

Each candidate is simulated under three assumed biological variants. The search considers tumour activity, overall healthy killing and worst healthy-subgroup killing. Feasibility requires overall healthy killing ≤0.95% and subgroup killing ≤10% under every variant. Additional example requirements can then filter the accepted designs.

**Result:** the recorded search has 2,101 verified feasible designs, 1,634 observed Pareto designs and 140 designs passing the example 20% / 0.2% / 5% filter. The best minimum tumour response is about 44.88% across the three variants; this is not directly comparable to early-model Emax percentages.

- Code: `notebooks/03_robust_optimisation.ipynb`.
- Evidence: `results/robust_optimisation/summary.json`, rate/outcome tables and candidate JSON.
- Interpretation: these are best-found trade-offs under the given inputs, bounds and budget, not universally optimal antibody affinities.

## 4. Search boundaries and additional studies

**Question:** How strongly do rate bounds and biological conditions influence the apparent solutions?

The boundary study compares original, expanded and reference-informed search domains. It records convergence, tight integrations and numerical endpoint checks. Additional studies examine common versus separate internalisation rates and bispecific/monospecific time courses.

**Learned:** solutions near search boundaries and small differences between finite searches need cautious interpretation. A restricted parameter slice is not a full four-dimensional acceptable affinity range.

- Code: `notebooks/04_search_boundary_sensitivity.ipynb`, `studies/complex_internalisation/`, `studies/adc_timecourses/`.
- Evidence: `results/search_boundaries/`, `results/complex_internalisation/`, `results/adc_timecourses/`.

## 5. Regression-assisted search

**Question:** Can a learned endpoint predictor help select which expensive ODE evaluations to perform?

Latin-hypercube samples cover the four logarithmic binding rates. GP and ExtraTrees regressors are compared using validation data. The selected regressor proposes additional candidates, which are evaluated with the ODE model. A fair-budget step charges model-selection simulations to ML and gives both methods 224 combinations per seed.

The outputs include three search seeds, a shared 32-design validation set, a shared 64-design test set, candidate errors, tighter checks, trade-off coverage and runtime. Shared tests mean predictions from three fits are not three independent test datasets.

**Learned:** an ML model can guide sampling, but its predictions do not certify constraints. The small pilot does not establish superiority over a longer direct search with local refinement.

- Code: `src/ml_training/run_trial.py`, `fair_comparison.py`, `plot_results.py`.
- Evidence: `results/ml_search/results.json`, `predictions_*.json`, `simulated_dataset.csv`, `search_comparison.png`.

## 6. Initial and balanced PINNs

**Question:** Can trajectory supervision and equation residuals produce a usable surrogate for this stiff system?

The first experiment represents 97 quantities over 129 time points and three biological conditions. It uses a feasibility gate before attempting a downstream search. Its saved results show why training was stopped: endpoint error, physical-consistency problems and severe imbalance between losses.

The follow-up uses a revised nonnegative representation, material accounting, interval-based trajectories and gradient-balanced equation groups. It compares the PINN with a supervised network under matched data, architecture and wall-time budgets, then performs additional audits.

**Learned:** enforcing some structural properties does not guarantee accurate dynamics. These early runs remain part of the research record, not hidden failed drafts.

- Code: `src/pinn_training/data.py`, `physics.py`, `train.py`, `balanced_model.py`, `balanced_trial.py`, and the audit scripts.
- Evidence: `results/pinn_initial/`, `results/pinn_balanced/`.

## 7. Final single-condition PINN versus GP

**Question:** How accurately do the revised PINN and a GP predict killing within one fixed biological condition?

This experiment uses 512 training, 64 validation and 128 new held-out test binding designs. The PINN learns trajectories and endpoints with a physics term; the GP learns endpoints. The four rates vary, while biology stays fixed.

The PINN has lower held-out endpoint MAE in this run: 0.355 / 0.029 / 0.550 percentage points for tumour / overall healthy / worst subgroup, versus 0.587 / 0.210 / 0.867 for GP. However, binding/payload trajectories remain inaccurate. Different supervision and fitting cost mean the improvement cannot be attributed specifically to the physics term.

**Important distinction:** this is a prediction benchmark, not a PINN-versus-NSGA-II optimisation benchmark. No optimisation search was run in this final comparison. It does not establish accuracy on arbitrary biological conditions.

- Code: `src/pinn_training/single_condition_trial.py`, `single_condition_predict.py`, `single_condition_verify.py`.
- Evidence: `results/pinn_single_condition/` and `notebooks/05_pinn_prediction_results.ipynb`.

## What remains future work

Measured inputs and independent experiments would be required to assess biological validity. Further computational work could examine tumour heterogeneity, new biological conditions, better trajectory fidelity, and constraints on engineering the selected binding rates. These ideas are not implemented results in this repository.
