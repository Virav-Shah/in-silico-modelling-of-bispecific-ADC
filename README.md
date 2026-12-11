# Bispecific ADC Design Lab

### From mechanistic simulation to binding-rate optimisation and physics-informed learning

A personal computational research project by **Virav Shah** exploring a question in antibody–drug conjugate design:

> How can a drug bind two targets strongly enough to affect tumour cells, while limiting its effects on healthy cells that share those targets?

This repository follows my work from reconstructing a published model to extending its biology, searching for selective binding designs, and testing whether machine learning can help. It includes the working code, notebooks, saved numerical results, training data, model checkpoints, and the unsuccessful experiments that informed later changes.

**New to the topic?** Read [Start here](docs/START_HERE.md). **Want the technical details?** Read the [model guide](docs/MODEL_GUIDE.md) and [experiment walkthrough](docs/EXPERIMENTS.md). **Want to run it?** Follow [reproduction instructions](docs/REPRODUCING.md).

---

## The idea in plain language

An **antibody–drug conjugate (ADC)** combines an antibody with a drug payload. The antibody recognises a target on a cell, and uptake into the cell can deliver the payload. A **bispecific** antibody can recognise two different targets.

That sounds selective, but healthy cells may carry one or both targets too. Strong binding is not automatically better: it can also increase delivery to healthy cells. The useful design depends on how quickly the antibody attaches, detaches, enters cells, releases payload, and interacts with different cell populations.

I model these processes with **ordinary differential equations (ODEs)**, then search over four adjustable binding rates. The goal is to understand trade-offs—not to claim a clinically validated drug design.

## What I built

| Stage | Question I explored | Implementation | What it contributes |
|---|---|---|---|
| 1. Reconstruction | Can I reconstruct the paper's modelling workflow? | [Reconstruction code](reconstruction/) and [notebook 01](notebooks/01_calibrated_reconstruction.ipynb) | Two-compartment exposure, binding, uptake, calibration, sweeps and consistency tests |
| 2. Biological extensions | What changes when intracellular handling is more explicit? | [Extended model](src/mechanism_comparison/model.py) and [notebook 02](notebooks/02_mechanistic_extensions.ipynb) | Separate internalisation rates, recycling, payload release, movement and loss |
| 3. Robust optimisation | Which binding designs balance efficacy and subgroup effects across input variants? | [Notebook 03](notebooks/03_robust_optimisation.ipynb) | Three-objective search, verified candidates, Pareto trade-offs and example filters |
| 4. Mechanism and boundary studies | Does a preferred design depend on biology, safety criteria or search bounds? | [Mechanism study](src/mechanism_comparison/study.py), [studies](studies/), [notebook 04](notebooks/04_search_boundary_sensitivity.ipynb) | Fixed-design versus reoptimised comparisons and limits on interpretation |
| 5. ML-assisted search | Can a regression model help choose which ODE simulations to run? | [ML pipeline](src/ml_training/) | GP/ExtraTrees selection, active sampling and an equal-budget direct-search comparison |
| 6. Physics-informed learning | Can a network learn useful predictions while incorporating the ODEs? | [PINN pipeline](src/pinn_training/) and [notebook 05](notebooks/05_pinn_prediction_results.ipynb) | Initial failure analysis, balanced losses, and a final PINN/GP prediction benchmark |

## How the pieces connect

```mermaid
flowchart LR
    A[Paper and explicit assumptions] --> B[Mechanistic ODE model]
    B --> C[Binding-rate search]
    C --> D[Trade-off designs and subgroup checks]
    B --> E[Simulated training labels]
    E --> F[Regression-assisted search]
    E --> G[PINN and GP prediction experiments]
    F --> D
    G --> H[Held-out and physical-consistency checks]
```

The ODE model is the source of training labels. The learning experiments use **simulated outcomes**, not patient data or LLM-invented response labels. Predictions still need ODE verification before they can be treated as feasible designs in this model.

## Explore the results in two minutes

You can browse the linked figures and tables on GitHub without installing anything. If you have Python, you can also print the saved headline results using only its standard library:

```bash
git clone https://github.com/Virav-Shah/in-silico-modelling-of-bispecific-ADC.git
cd in-silico-modelling-of-bispecific-ADC
python3 project.py overview
```

This reads existing JSON files. It does **not** train a model or run an optimisation.

### 1. Selectivity is a trade-off

The robust search produced **2,101 verified feasible designs**, including **1,634 observed Pareto designs**. Applying one example filter—tumour killing ≥20%, overall healthy killing ≤0.2%, and worst healthy-subgroup killing ≤5%—retained **140 designs**. These counts are results of the recorded finite search, not a proof of a global optimum.

![Observed trade-offs between tumour activity, healthy-cell effects and joint affinities](results/robust_optimisation/selectivity_pareto.png)

[Summary](results/robust_optimisation/summary.json) · [Candidate rates](results/robust_optimisation/pareto_binding_rates.csv) · [Example filtered set](results/robust_optimisation/illustrative_requirements_subset.csv)

### 2. A low average can hide a large subgroup effect

Healthy cells are split into populations with neither target, T1 only, T2 only, or both targets. An overall average can conceal a substantial effect on the small dual-positive group. I therefore made subgroup effects visible and compared optimisation with and without a subgroup constraint.

![Overall-average versus subgroup-aware design selection](results/mechanism_figures/plots/05_overall_average_vs_subgroup_protection.png)

This figure uses the extended model. Earlier reconstruction results use a different effect definition; their numbers should not be mixed directly with this comparison. [Model versions and endpoints](docs/MODEL_GUIDE.md#two-effect-definitions)

### 3. ML-assisted search is a tested pilot, not an assumed speed-up

The regression experiment compares assisted search against direct NSGA-II using **224 ODE combinations per method and seed**, including model-selection samples in the ML budget. It records prediction errors, candidate feasibility, search coverage and runtime. Three seeds share the same held-out test set.

![Regression-assisted and direct-search comparison](results/ml_search/search_comparison.png)

[Full results](results/ml_search/results.json) · [Experiment explanation](docs/EXPERIMENTS.md#5-regression-assisted-search)

### 4. Better endpoint predictions do not guarantee correct trajectories

The final single-condition experiment used **512 training**, **64 validation**, and **128 held-out test** binding-rate combinations. Its saved results give:

| Held-out mean absolute error | PINN | Gaussian process |
|---|---:|---:|
| Tumour killing | 0.355 percentage points | 0.587 percentage points |
| Overall healthy killing | 0.029 percentage points | 0.210 percentage points |
| Worst healthy-subgroup killing | 0.550 percentage points | 0.867 percentage points |

The PINN has lower endpoint errors here, but its binding and payload trajectories remain inaccurate. It also receives trajectory supervision and a different training budget from the GP. This does not isolate the benefit of physics loss, establish general superiority, or compare PINN search against NSGA-II.

[Accuracy table](results/pinn_single_condition/accuracy_table.csv) · [Trajectory comparison](results/pinn_single_condition/binding_and_payload.png) · [Saved-result notebook](notebooks/05_pinn_prediction_results.ipynb)

## Repository map

```text
in-silico-modelling-of-bispecific-ADC/
├── project.py           Simple commands for browsing, checking and running experiments
├── README.md            Project story, results and starting points
├── docs/                Beginner guide, model explanation, experiment guide, reproduction
├── notebooks/           Five numbered notebooks in learning order
├── reconstruction/      Initial ODE reconstruction, calibration and scientific tests
├── src/
│   ├── mechanism_comparison/  Reusable extended model and mechanism studies
│   ├── ml_training/           Regression-assisted optimisation
│   └── pinn_training/         Trajectory networks, physics loss, training and audits
├── studies/             Focused internalisation, time-course and plotting workflows
├── results/             Saved data, numerical evidence, figures and model checkpoints
├── reports/             Optional historical report-generation code
├── references/          Source paper, supplement and project presentation
├── environment/         Recorded runtime information
├── tests/               Checks for project paths and source provenance
└── requirements.txt     Exact dependencies recorded in the working environment
```

[Code catalogue](docs/CODE_CATALOG.md) · [Results/data guide](results/README.md) · [Project result map](docs/RESULTS_MAP.md)

## Install and run

The recorded environment uses **Python 3.14**. The dependency file pins the original working versions; it is a reproducibility record, not a claim that all Python versions or platforms are supported.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python project.py check
```

On Windows, activate the environment with `.venv\Scripts\activate`. The launcher uses the active Python interpreter and supplies noninteractive plotting defaults.

Try saved-model inference:

```bash
python project.py run pinn-predict --log-rates 4 -2 4 -2
```

The input order is **log10(kon1), log10(koff1), log10(kon2), log10(koff2)**. In this example each association rate is 10⁴ M⁻¹ s⁻¹ and each dissociation rate is 10⁻² s⁻¹. The prediction helper uses one fixed reference biology; it does not accept arbitrary patient parameters or certify feasibility.

Regenerate figures without retraining:

```bash
python project.py run ml-plots
python project.py run pinn-plots
python project.py run mechanism-plots
```

See all available tasks with `python project.py list`. Read [the full reproduction guide](docs/REPRODUCING.md) before running searches or training: those tasks can take substantial time and overwrite their saved output files. Use a separate checkout to preserve the reference results.

## What I learned—and what this project does not establish

- Binding affinity alone is insufficient: association, dissociation, uptake and payload handling interact.
- Population averages and subgroup outcomes answer different questions.
- Adding biology changes the model's assumptions and preferred designs; it does not automatically improve selectivity.
- Simulations can supply training data, but low prediction error is not the same as physical correctness.
- The initial PINN failed its feasibility checks. Those results are retained because they explain the later architecture and loss-balancing changes.
- All conclusions depend on assumed or calibrated inputs, the simulated scenarios, finite search budgets, and selected endpoints. There is no experimental or clinical validation here.
- Future directions include measured biological inputs, independent experimental comparisons, tumour heterogeneity, broader biological generalisation and antibody-engineering constraints. They are not completed features.

## Research basis and attribution

The starting point is Stoddard et al. (2026), *Model-optimized bispecific antibodies improve the selectivity of antibody–drug conjugates for tumors*, DOI **10.20935/AcadDrug8407**. The [reference folder](references/) contains the original article and supplement. This project is an independent reconstruction and extension, not the authors' implementation or an exact numerical replication.

OpenAI LLM assistance supported code development and documentation. Biological assumptions, calibration choices and simulated outputs are documented so they can be inspected separately from published evidence.

The repository has not been assigned a software licence. Included papers and third-party artwork retain their original rights and attribution. See [validation and provenance](docs/VALIDATION.md) for the checks performed on this organisation of the project.
