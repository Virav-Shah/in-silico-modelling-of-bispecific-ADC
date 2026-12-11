# Model guide

This guide describes the implemented model. Its illustrative parameters are computational assumptions, not clinical recommendations.

## What is adjustable?

A design is a four-element vector:

```text
[log10(kon1), log10(koff1), log10(kon2), log10(koff2)]
```

Association rates enter in M^-1 s^-1 and dissociation rates in s^-1. KD1 = koff1 / kon1 and KD2 = koff2 / kon2, in M. The on/off rates remain distinct because equilibrium affinity alone does not capture time-dependent competition between binding, dissociation and uptake.

The principal search domain uses association rates 10²–10⁷ M^-1 s^-1 and dissociation rates 10⁻⁵–10² s^-1. These are assumed search limits. The boundary study explores their influence; they are not experimentally established engineering limits.

## What happens inside the simulation?

1. Antibody enters a central compartment during a two-hour infusion, exchanges with a peripheral compartment and is cleared.
2. Antibody binds T1 or T2 from solution. A singly bound antibody can engage the other target on the same cell.
3. Receptors turn over, while complexes internalise. Later models use separate uptake rates for the three bound configurations.
4. Internalised material can recycle, process or degrade. Payload can be released prematurely, move across cell membranes and be lost intracellularly.
5. Payload exposure supplies the pharmacodynamic readout.

The later model distinguishes intact and payload-free antibody. Its core state has 87 quantities; the PINN trajectory representation tracks 97 by adding five accumulated killing effects and five exposure integrals. Consult `make_rhs`, `integrate`, and `Physics` for the exact ordering and equations.

## Which populations are represented?

There is one tumour population plus four healthy populations: neither target, T1 only, T2 only and both targets. Healthy-population effects use weights 0.79, 0.10, 0.10 and 0.01. A 1% healthy population with an 80% within-group effect contributes about 0.8 percentage points to the overall average. This is why a low average does not imply low effects in every subgroup.

The weights describe the model's populations. They are not an independently measured patient distribution in this project.

## Two effect definitions

**Early reconstruction and intermediate extension:** an Emax-style readout relates internalised ADC or payload to an effect fraction. The calibrated physiology is fitted to approximate uptake landmarks read from the paper.

**Later robust/mechanism model:** accumulated concentration-dependent killing is integrated through time. In outline, the instantaneous kill rate uses `kmax × payload / (C50 + payload)`, and the accumulated hazard gives the killing fraction. Its reference maximum rate is 0.08 h^-1.

These are different endpoints. Comparing percentages between stages without naming the endpoint would conflate a modelling change with an improvement in efficacy.

## Important reference inputs

The final reusable model uses a 4 µmol dose over 2 h, reference internalisation rates 0.2 / 4 / 2 h^-1, a 96 h linker half-life, membrane exchange 0.1 h^-1, intracellular payload loss 0.01 h^-1, C50 of 4 µM and maximum killing rate 0.08 h^-1. These values mix carried-forward assumptions and calibrated quantities; read the stored input provenance before treating a value as literature-reported.

The robust calculation evaluates every binding design under three fixed input variants. It maximises the lowest tumour response and minimises the highest overall healthy response and worst healthy-subgroup response. A candidate must meet overall healthy killing ≤0.95% and subgroup killing ≤10% in every variant.

## What the tests can establish

Conservation, symmetry, limiting-case checks, independent-solver comparisons and Torch/NumPy derivative agreement test implementation consistency. They do not establish that the assumed biology predicts experiments correctly.

The core reusable ODE file is preserved byte-for-byte during repository reorganisation. Its hash matches the saved training configuration, allowing checkpoints and their simulation source to be connected.

## Useful entry points

- `reconstruction/model.py`: the initial reconstruction, in seconds internally.
- `notebooks/01_calibrated_reconstruction.ipynb`: fuller calibrated baseline workflow.
- `notebooks/02_mechanistic_extensions.ipynb`: intermediate biological extensions.
- `src/mechanism_comparison/model.py`: reusable later model, using hours internally and converting binding-rate inputs.
- `src/pinn_training/physics.py`: differentiable equation implementation and material accounting.
- `results/robust_optimisation/input_provenance.csv`: input provenance for the robust study.
