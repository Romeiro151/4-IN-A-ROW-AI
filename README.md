# Connect4-AI Engine: Decision-Making & Search Algorithms

This project is an object-oriented Python framework designed for simulating and benchmarking AI search strategies on a Connect 4 game engine[cite: 1, 2]. It demonstrates core Artificial Intelligence and Game Theory principles, including state-space exploration, adversarial heuristics, and stochastic tree search.

## System Architecture

The software follows a modular Model-View-Controller (MVC) and Strategy pattern to cleanly separate domain rules, UI rendering, and AI intelligence:

* **Domain & Engine**: The `Connect4Board` class manages $6 \times 7$ grid state transitions, deep state copies, and multidirectional win checking ($N=4$)[cite: 1]. The `Connect4Game` orchestrates game progression and supports both interactive (Pygame) and high-speed headless execution modes[cite: 2, 3].
* **Abstract Strategy Pattern**: A polymorph base class `Player` enforces a unified interface (`get_move`) across all agents[cite: 7].
* **Presentation Layer**: `Connect4Gui` handles real-time visual rendering, mouse tracking, and frame updates[cite: 3].

## AI Strategy Implementations

The framework implements and evaluates two distinct decision-making paradigms alongside baseline models:

* **Minimax with $\alpha-\beta$ Pruning**: Evaluates depth-limited adversarial search trees while dynamically cutting off non-promising branches[cite: 6]. Positional scoring is computed via center-column weighting and a sliding-window heuristic assessing horizontal, vertical, and diagonal threats[cite: 6].
* **Monte Carlo Tree Search (MCTS)**: Employs stochastic tree expansion guided by the Upper Confidence Bound for Trees (UCB1) formula[cite: 5]. Iterations run through Selection, Expansion, Random Playout Simulations, and Win/Loss Backpropagation[cite: 5].
* **Baseline Agents**: `HumanPlayer` maps Pygame UI click events[cite: 4], while `RandomAIPlayer` provides a uniform random move selection baseline[cite: 8].

## Getting Started

### Prerequisites
```bash
pip install numpy pygame
