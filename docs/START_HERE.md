# Start here: a beginner's guide

You do not need a drug-discovery background to understand the structure of this project. Start with the question, then follow one binding design through the workflow.

## The question

An antibody can recognise a molecule on a cell's surface. An ADC attaches a drug payload to that antibody. A bispecific antibody recognises two targets, called T1 and T2 here. These are generic model targets, not a validated target pair for a specific cancer.

The problem is that healthy cells can share these targets. We therefore want a design that affects tumour cells while limiting effects on healthy cells—including a small healthy population that carries both targets.

## Follow one candidate

1. **Choose four numbers.** They say how fast each antibody arm attaches to and detaches from its target.
2. **Simulate the candidate.** The ODE solver tracks drug distribution, binding, uptake, intracellular processing and payload exposure over time.
3. **Calculate outcomes.** The model returns a tumour effect, an overall healthy effect and effects within healthy subgroups.
4. **Check the constraints.** In the final robust study, the candidate must satisfy the assumed healthy-cell limits across three biological input variants.
5. **Compare accepted designs.** One may offer greater tumour activity with more healthy-cell injury; another may offer less of both. The output is a set of trade-offs.

The three biological variants are illustrative sensitivity conditions, not a cohort of measured patients.

## A few terms you will meet

| Term | Meaning in this project |
|---|---|
| ODE | Ordinary differential equation: describes how a quantity changes with time |
| PK | Pharmacokinetics: how the drug moves through and leaves compartments |
| kon / koff | Association and dissociation rates: how quickly a bond forms or breaks |
| KD | koff / kon; a derived affinity measure, not an independently searched variable |
| Avidity | The combined binding behaviour of multiple interactions |
| Internalisation | Movement of surface-bound material into the cell |
| Payload | The drug attached to the antibody |
| NSGA-II | A search algorithm that keeps useful trade-offs between several objectives |
| Pareto set | Designs for which improving one objective requires worsening another, within the evaluated set |
| Surrogate | A learned approximation used to predict an expensive simulation's output |
| GP | Gaussian-process regression, one of the learned predictors tested here |
| PINN | Physics-informed neural network: trained with an equation-residual loss as well as data |
| MAE | Mean absolute error; killing errors are reported in percentage points |
| Checkpoint | A saved trained model that can be loaded without repeating training |

## Choose your reading route

**I only want to understand the project:** read the root README, look at its figures, then read [Experiments](EXPERIMENTS.md). No installation is necessary.

**I want to understand the equations:** read [Model guide](MODEL_GUIDE.md), then notebook 01 and the reusable `src/mechanism_comparison/model.py`. Notebook 02 documents the intermediate extension stage.

**I want to run something small:** run `python project.py overview`. After installing dependencies, run `python project.py check` or the saved-model prediction command in the README.

**I want to repeat the research:** use [Reproducing](REPRODUCING.md). Start with one workflow, keep the original result files in a separate checkout, and understand its input assumptions before changing parameters.

## How to read the plots

- A tumour-killing percentage is a simulated endpoint, not an observed clinical response rate.
- An overall healthy average is weighted across different populations. It can be small even when a rare subgroup has a large effect.
- “Same binding rates” means biology changes while the design is fixed. “Reoptimised” means the search selects a different binding design for that biological condition. These answer different questions.
- A 0.35-percentage-point prediction error is not “99.65% accuracy.” It is the average absolute difference between predicted and simulated percentages.
- The early Emax effect and the later integrated cell-killing endpoint are different quantities. Check which model stage a figure belongs to.

## Why failed experiments are included

The first PINN did not pass the predefined accuracy and physical-consistency checks. Removing it would hide an important part of the work: diagnosing gradient imbalance, revising the network representation and comparing alternative training approaches. A useful research repository records those decisions as well as better-performing runs.
