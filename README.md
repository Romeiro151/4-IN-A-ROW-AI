# Connect4-AI Engine: Decision-Making & Search Algorithms

This project is an object-oriented Python framework designed for simulating and benchmarking AI search strategies on a Connect 4 game engine. It demonstrates core Artificial Intelligence and Game Theory principles, including state-space exploration, adversarial heuristics, and stochastic tree search.

## System Architecture

The software follows a modular Model-View-Controller (MVC) and Strategy pattern to cleanly separate domain rules, UI rendering, and AI intelligence:

* **Domain & Engine**: The `Connect4Board` class manages $6 \times 7$ grid state transitions, deep state copies, and multidirectional win checking ($N=4$). The `Connect4Game` orchestrates game progression and supports both interactive (Pygame) and high-speed headless execution modes.
* **Abstract Strategy Pattern**: A polymorph base class `Player` enforces a unified interface (`get_move`) across all agents.
* **Presentation Layer**: `Connect4Gui` handles real-time visual rendering, mouse tracking, and frame updates.
## AI Strategy Implementations

The framework implements and evaluates two distinct decision-making paradigms alongside baseline models:

* **Minimax with $\alpha-\beta$ Pruning**: Evaluates depth-limited adversarial search trees while dynamically cutting off non-promising branches.
* Positional scoring is computed via center-column weighting and a sliding-window heuristic assessing horizontal, vertical, and diagonal threats.
* **Monte Carlo Tree Search (MCTS)**: Employs stochastic tree expansion guided by the Upper Confidence Bound for Trees (UCB1) formula.
* Iterations run through Selection, Expansion, Random Playout Simulations, and Win/Loss Backpropagation.
* **Baseline Agents**: `HumanPlayer` maps Pygame UI click events, while `RandomAIPlayer` provides a uniform random move selection baseline.

## Getting Started

### Prerequisites
```bash
pip install numpy pygame
