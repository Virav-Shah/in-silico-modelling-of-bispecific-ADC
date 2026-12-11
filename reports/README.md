# Optional report builders

These historical helpers turn completed numerical outputs into prose reports, figures or notebook viewers. They are separate from the scientific source code so they do not obscure the modelling and training workflows.

- `src/ml_training/`: regression report and combined CSV/README export.
- `src/pinn_training/`: initial, balanced and single-condition PINN reports.
- `src/mechanism_comparison/`: mechanism figure/report helper and narrative interpretation.
- `reconstruction/`: prototype Markdown/LaTeX report generator.
- `mechanism_figures/`: mixed figure/data-and-slide-text helpers; plot-only versions live under `studies/`.
- `notebook_cells/`: removed report-producing notebook cells. These need variables from the corresponding completed notebook kernel; they are not standalone scripts.

Run a standalone helper from the repository root, for example:

```bash
python reports/src/ml_training/report_trial.py
python reports/src/pinn_training/single_condition_report.py
```

The path bootstrap restores imports from `src/`. These scripts can overwrite figures, write prose inside `results/`, and create or replace notebook viewers. Use a separate working copy for report generation. The main project launcher provides plot-only commands for the figures used in the README; reports are not required to run predictions or training.

Historical reports describe the original experiments and may use older stage labels. Current navigation and instructions are in the root README and `docs/`.
