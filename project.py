"""Small, dependency-free entry point to the project's existing research scripts."""
from pathlib import Path
import argparse
import json
import os
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
# Labels describe work; source modules keep their scientific implementation names.
TASKS = {
    'mechanisms': ('Run the mechanism/policy optimisation study', 'src', ['-m', 'mechanism_comparison.study']),
    'mechanism-plots': ('Plot saved mechanism comparisons', 'src', ['-m', 'mechanism_comparison.plot_results']),
    'overview-plots': ('Plot the earlier subgroup result and robust Pareto front', '.', ['studies/plot_overview.py']),
    'mechanism-figures': ('Plot mechanism sweeps; simulate only if the sweep cache is missing', '.', ['studies/mechanism_figures/make_plots.py']),
    'ml-search': ('Run regression-assisted and direct searches', '.', ['src/ml_training/run_trial.py']),
    'ml-fair-comparison': ('Equalise the simulation budgets after ml-search', '.', ['src/ml_training/fair_comparison.py']),
    'ml-plots': ('Plot the saved regression/direct-search comparison', '.', ['src/ml_training/plot_results.py']),
    'pinn-data': ('Generate or reuse the initial PINN datasets', '.', ['src/pinn_training/data.py']),
    'pinn-initial': ('Train the initial multi-condition PINN', '.', ['src/pinn_training/train.py']),
    'pinn-balanced': ('Train the balanced PINN and supervised comparator', '.', ['src/pinn_training/balanced_trial.py']),
    'pinn-single': ('Generate data and train the single-condition PINN and GP', '.', ['src/pinn_training/single_condition_trial.py']),
    'pinn-plots': ('Plot the saved single-condition experiment', '.', ['src/pinn_training/plot_single_condition.py']),
    'pinn-verify': ('Verify saved checkpoints, predictions and data partitions', '.', ['src/pinn_training/single_condition_verify.py']),
    'pinn-predict': ('Predict with saved PINN/GP models; requires --log-rates a b c d', '.', ['src/pinn_training/single_condition_predict.py']),
}


def overview():
    """Read small result summaries; no numerical packages or training required."""
    print('Bispecific ADC Design Lab — saved experiment overview\n')
    v5 = json.loads((ROOT / 'results/robust_optimisation/summary.json').read_text())
    print(f"Robust search: {v5['verified_feasible_designs']:,} feasible designs; "
          f"{v5['pareto_designs']:,} observed Pareto designs; "
          f"{v5['example_requirement_subset_count']} pass the example selection filter.")
    result = json.loads((ROOT / 'results/pinn_single_condition/results.json').read_text())
    for method in ('PINN', 'GP'):
        metrics = result['metrics'][method]
        values = [metrics[k]['mae_pp'] for k in ('tumour', 'overall_healthy', 'worst_subgroup')]
        print(f'{method} held-out MAE (tumour / overall healthy / worst subgroup): '
              + ' / '.join(f'{v:.3f}' for v in values) + ' percentage points')
    print('\nThese are simulated outcomes, not clinical predictions.\n'
          'Start reading: docs/START_HERE.md\n'
          'Experiments and limitations: docs/EXPERIMENTS.md\n'
          'Available commands: python project.py list')


def run(args, cwd=ROOT):
    env = os.environ.copy()
    env.setdefault('MPLBACKEND', 'Agg')
    env.setdefault('OPENBLAS_NUM_THREADS', '1')
    env.setdefault('OMP_NUM_THREADS', '1')
    env.setdefault('PYTHONDONTWRITEBYTECODE', '1')
    subprocess.run([sys.executable, *args], cwd=cwd, env=env, check=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest='command', required=True)
    sub.add_parser('overview', help='Read saved headline results without installing dependencies')
    sub.add_parser('list', help='List research tasks and whether they train or plot')
    sub.add_parser('check', help='Run layout/model tests and verify saved final checkpoints')
    task = sub.add_parser('run', help='Run one task; training/search tasks may overwrite saved outputs')
    task.add_argument('task', choices=TASKS)
    task.add_argument('arguments', nargs=argparse.REMAINDER)
    args = parser.parse_args()
    if args.command == 'overview':
        overview()
    elif args.command == 'list':
        for name, (description, _, _) in TASKS.items():
            print(f'{name:22} {description}')
    elif args.command == 'check':
        run(['-m', 'unittest', 'discover', '-s', 'tests', '-v'])
        run(['-m', 'unittest', 'discover', '-s', 'reconstruction', '-v'])
        run(['src/pinn_training/single_condition_verify.py'])
    else:
        _, cwd, command = TASKS[args.task]
        extra = args.arguments[1:] if args.arguments[:1] == ['--'] else args.arguments
        run([*command, *extra], ROOT / cwd)


if __name__ == '__main__':
    main()
