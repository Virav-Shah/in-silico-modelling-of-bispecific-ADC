# Saved results and data

These files are the computational record of the project. The repository is around 306 MB because it retains training arrays, predictions and fitted models. They allow verification without repeating expensive data generation or training.

| Folder | What it contains | Start with |
|---|---|---|
| `reconstruction/` | Initial-model sweeps, numerical scenarios and calibrated notebook figures | `manifest.json`, `figures/` |
| `calibrated_prototype/` | Calibration, candidate searches, sensitivities and solver validation | `configuration.json`, `results.json`, `validation.json` |
| `mechanistic_extensions/` | Intermediate-model results and subgroup effects | `selected_designs.csv`, `stage_comparison.csv` |
| `robust_optimisation/` | Three-condition search, Pareto designs and filtered selections | `summary.json`, `inputs.json`, `pareto_binding_rates.csv` |
| `search_boundaries/` | Rate-domain sensitivity, convergence and tight checks | `summary.json`, `study_configuration.json`, `run_comparison.csv` |
| `mechanism_comparison/` | One-process-at-a-time studies and policy comparisons | `mechanism_results.json`, `policy_results.json` |
| `mechanism_figures/` | Accessible mechanism figures and supporting numerical tables | `plots/`, `data/` |
| `overview/` | Overview figures drawn from earlier and robust-model results | `plots/` |
| `complex_internalisation/` | Common versus separate uptake-rate experiments | `results.json` |
| `adc_timecourses/` | Bispecific/monospecific trajectory comparisons | `trajectories.json`, `trajectories_low_reference.json` |
| `ml_search/` | Regression/direct-search data, predictions, timings and outcomes | `results.json`, `simulated_dataset.csv` |
| `pinn_initial/` | Initial PINN datasets, weights and failure diagnostics | `pilot_results.json`, `diagnostics.json` |
| `pinn_balanced/` | Revised PINN versus supervised network, predictions and audits | `results.json`, `dynamics_audit.json` |
| `pinn_single_condition/` | Final PINN/GP partitions, checkpoints, predictions and accuracy | `accuracy_table.csv`, `results.json`, `configuration.json` |

## File formats

- **JSON:** structured configurations, metrics, candidate records and provenance. Readable as text.
- **CSV:** tables of rates, outcomes, comparisons or flattened simulated data.
- **NPZ:** NumPy arrays, including trajectories, predictions and scaling. Retained for checkpoint verification.
- **PT / joblib:** trained PyTorch and scikit-learn model checkpoints. Use the provided prediction helpers with the recorded dependencies.
- **PNG / SVG:** scientific figures; PNG for quick viewing, SVG for vector editing.

## Read values in context

The early Emax readout differs from the later integrated killing endpoint. Always check the generating experiment. Errors reported in `mae_pp` are percentage points, not percentage accuracy. Candidate vectors usually store base-10 logarithms of four binding rates; table columns may instead store physical rates or KD in µM.

Partitioning is by whole binding-rate design. PINN arrays contain multiple time samples per design; counting those samples as independent train/test designs would misrepresent the experiment. All response labels are simulated by the ODE solver.

Folders contain reference outputs and also receive regenerated outputs from their respective scripts. Reruns can change files. Preserve a clean checkout if you want to compare a new experiment against the recorded baseline.
