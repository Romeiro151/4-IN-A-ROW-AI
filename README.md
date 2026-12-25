# Connect 4 AI: Minimax vs Monte Carlo Tree Search

A Connect 4 game in **Python** where two classic Artificial Intelligence algorithms can play against each other, against a person or against a random player. The game can be shown in a window made with Pygame, or run without graphics.

University project for an Artificial Intelligence course.

## Contents

- [Overview](#overview)
- [Architecture](#architecture)
- [Minimax](#minimax)
- [Monte Carlo Tree Search](#monte-carlo-tree-search)
- [Results](#results)
- [Running the game](#running-the-game)
- [Project structure](#project-structure)
- [Known limitations](#known-limitations)
- [What this project taught](#what-this-project-taught)

## Overview

| Player | How it chooses a move |
| :--- | :--- |
| **Minimax** | Looks a fixed number of moves ahead and assumes that the opponent always plays well |
| **MCTS** | Plays many random games from the current position and chooses the most explored move |
| **Random** | Chooses any valid column. Used as a baseline |
| **Human** | Clicks on a column in the window |

## Architecture

```mermaid
flowchart TB
    G[Connect4Game: game loop] --> B[Connect4Board: rules]
    G --> U[Connect4Gui: window]
    G --> P[Player: common interface]
    P --> H[Human]
    P --> R[Random]
    P --> M[Minimax]
    P --> T[MCTS]
```

- The rules of the game do not depend on the window, so the algorithms can test moves on copies of the board.
- Every player has the same method, `get_move(board)`. The game loop does not need to know which type of player is playing.

## Minimax

Minimax builds a tree of possible moves. On its own turns it picks the best score, and on the opponent's turns it assumes the worst one. By default, it looks **5 moves ahead**.

**Alpha-beta pruning** skips the branches that cannot change the decision, which saves time without changing the result.

When the search stops before the end of a game, the position gets a score:

| Situation | Score |
| :--- | ---: |
| Win | +100000 |
| Own three pieces and one empty space in a group of four | +100 |
| Own two pieces and two empty spaces | +10 |
| Each own piece in the centre column | +6 |
| Opponent's two pieces and two empty spaces | -10 |
| Opponent's three pieces and one empty space | -80 |
| Defeat | -100000 |

Groups of four are checked horizontally, vertically and on both diagonals.

## Monte Carlo Tree Search

MCTS does not use a table of scores. It repeats four steps, **1000 times** per move by default:

```mermaid
flowchart LR
    S[Selection] --> E[Expansion]
    E --> M[Simulation]
    M --> K[Backpropagation]
    K --> S
```

1. **Selection:** goes down the tree, using the UCB1 formula to balance moves with good results and moves that were tried less often.
2. **Expansion:** adds one new move to the tree.
3. **Simulation:** plays random moves until the game ends.
4. **Backpropagation:** updates the visits and the results of every position on the path. A win counts as 1 and a draw as 0.5.

At the end, it plays the move with the most visits.

## Results

Matches with the default settings, with each player starting half of the games:

| Match | Games | Result |
| :--- | :---: | :--- |
| Minimax vs MCTS | 20 | Minimax won 20 |
| Minimax vs Random | 10 | Minimax won 10 |
| MCTS vs Random | 10 | MCTS won 10 |

Both algorithms took about half a second or less per move on average. Minimax was clearly stronger with these settings. This is a small test, and other depths or numbers of iterations could give different results.

## Running the game

```bash
git clone https://github.com/Romeiro151/4-IN-A-ROW-AI.git
cd 4-IN-A-ROW-AI/Projecto2_Alpha4
pip install numpy pygame
python Connect4Game.py
```

By default, Minimax plays against MCTS. To change the players, edit the end of `Connect4Game.py`. For example, to play against Minimax:

```python
p1 = HumanPlayer(piece=1)
p2 = MinimaxAIPlayer(piece=2, max_depth=5)
```

To run a game without the window, use `headless=True` in `run_game`. This mode does not work with a human player, because moves are chosen with the mouse.

## Project structure

| File | Content |
| :--- | :--- |
| `Connect4Game.py` | Game loop and choice of players |
| `Connect4Board.py` | Board, valid moves and detection of a win |
| `Connect4Gui.py` | Window and mouse |
| `Player.py` | Common interface of the players |
| `MinimaxAIPlayer.py` | Minimax, alpha-beta pruning and position score |
| `MCTSAIPlayer.py` | Monte Carlo Tree Search |
| `HumanPlayer.py`, `RandomPlayer.py` | Human and random players |

## What this project taught

- How Minimax and alpha-beta pruning work in a game with two players.
- How a good position score affects the decisions of an algorithm.
- How MCTS uses random games to compare moves.
- How a common interface makes it easy to compare different algorithms.
