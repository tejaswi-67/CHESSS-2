<div align="center">

# ♟️ Obsidian Chess Engine
### *A Fast, Classical Search-Driven Chess Engine*

[![Language](https://img.shields.io/badge/Language-C%2B%2B20-00599C?style=for-the-badge&logo=c%2B%2B&logoColor=white)](https://isocpp.org/)
[![Protocol](https://img.shields.io/badge/Protocol-UCI-2EA44F?style=for-the-badge)](https://www.shredderchess.com/chess-info/features/uci-universal-chess-interface.html)
[![Build](https://img.shields.io/badge/Build-Passing-brightgreen?style=for-the-badge&logo=githubactions&logoColor=white)]()
[![License](https://img.shields.io/badge/License-MIT-blue?style=for-the-badge)](LICENSE)

*An engine built from the ground up using **Negamax with Alpha-Beta Pruning**, **Iterative Deepening**, and **Quiescence Search** to calculate deep tactical lines without falling victim to the horizon effect.*

[Features](#-core-architecture) • [Search Pipeline](#-search-pipeline) • [Quick Start](#-quick-start) • [Benchmarks](#-benchmarks) • [Roadmap](#-roadmap)

</div>

---

## 🧠 Core Architecture

Obsidian focuses on deterministic, high-speed tree search paired with strict move-ordering heuristics to maximize branch cutoffs.

| Component | Role | Benefit |
| :--- | :--- | :--- |
| **Negamax + Alpha-Beta** | Zero-sum adversarial search with fail-soft bounds (`α`, `β`) | Prunes irrelevant subtrees, reducing effective branching factor from ~35 to ~6 |
| **Iterative Deepening** | Progressive depth-first search (`Depth 1 → N`) | Enables strict time management and feeds Principal Variation (PV) moves into the next iteration |
| **Quiescence Search** | Tactical extension at leaf nodes (`depth == 0`) | Evaluates captures, promotions, and checks until a "quiet" position is reached, eliminating the **Horizon Effect** |
| **Move Ordering** | MVV-LVA, Killer Moves, and History Heuristic | Ensures the best move is searched first to trigger immediate beta-cutoffs |

---

## 🔍 Search Pipeline

Every search cycle follows a structured feedback loop where shallow iterations inform deeper ones:

1. **Iterative Deepening Loop**
   Starts at `depth = 1` and increments until time expires or `MAX_DEPTH` is reached. If time runs out mid-search, the engine safely falls back to the best move from the last completed depth.
2. **Alpha-Beta Pruning (Negamax)**
   Maintains a search window `[alpha, beta]` representing the minimum score the maximizing player is assured of and the maximum score the minimizing player is assured of. When `score >= beta`, the remaining sibling nodes are pruned.
3. **Quiescence Search (Q-Search)**
   Instead of calling static evaluation immediately at `depth = 0`, the engine enters Q-Search—examining only tactical moves (captures and queen promotions) with a "stand-pat" baseline to prevent blundering pieces right beyond the search horizon.

---

## 🚀 Quick Start

### Prerequisites
* A modern C++ compiler (`GCC 11+`, `Clang 14+`, or `MSVC`)
* `CMake 3.16+` (or `Make`)
* Any UCI-compatible GUI *(Arena, CuteChess, BanksiaGUI, or Lichess Bot)*

### Build & Run

```bash
# 1. Clone the repository
git clone [https://github.com/yourusername/obsidian-chess.git](https://github.com/yourusername/obsidian-chess.git)
cd obsidian-chess

# 2. Compile with aggressive optimizations
mkdir build && cd build
cmake -DCMAKE_BUILD_TYPE=Release ..
make -j$(nproc)

# 3. Launch the UCI interface
./obsidian
