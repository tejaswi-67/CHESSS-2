<div align="center">

```text
██╗  ██╗██╗ ██████╗ ██╗  ██╗███████╗██████╗ ███████╗███╗   ██╗ ██████╗ ██╗███╗   ██╗███████╗
██║  ██║██║██╔════╝ ██║  ██║██╔════╝██╔══██╗██╔════╝████╗  ██║██╔════╝ ██║████╗  ██║██╔════╝
███████║██║██║  ███╗███████║█████╗  ██████╔╝█████╗  ██╔██╗ ██║██║  ███╗██║██╔██╗ ██║█████╗  
██╔══██║██║██║   ██║██╔══██║██╔══╝  ██╔══██╗██╔══╝  ██║╚██╗██║██║   ██║██║██║╚██╗██║██╔══╝  
██║  ██║██║╚██████╔╝██║  ██║███████╗██║  ██║███████╗██║ ╚████║╚██████╔╝██║██║ ╚████║███████╗
╚═╝  ╚═╝╚═╝ ╚═════╝ ╚═╝  ╚═╝╚══════╝╚═╝  ╚═╝╚══════╝╚═╝  ╚═══╝ ╚═════╝ ╚═╝╚═╝  ╚═══╝╚══════╝
```

# ♟️ HIGHERENGINE
### **A High-Speed, Terminal-Based Python Chess Engine**

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=FFD43B)
![UI](https://img.shields.io/badge/Interface-Terminal%20CLI-1E1E1E?style=for-the-badge&logo=gnubash&logoColor=4EAA25)
![Search](https://img.shields.io/badge/Search-Alpha--Beta%20%2B%20Q--Search-FF4B4B?style=for-the-badge)
![Deepening](https://img.shields.io/badge/Loop-Iterative%20Deepening-FF9800?style=for-the-badge)
![License](https://img.shields.io/badge/License-MIT-00C853?style=for-the-badge)

**HigherEngine** is a pure-Python, terminal-based chess engine powered by **Minimax with Alpha-Beta Pruning**, **Iterative Deepening**, and **Quiescence Search**—built to calculate sharp tactical lines and render a rich, colored chessboard straight in your command line.

[Core Architecture](#-core-architecture) • [Search Pipeline](#-search-pipeline) • [Terminal Preview](#-terminal-preview) • [Quick Start](#-quick-start) • [Performance](#-performance--benchmarks) • [Roadmap](#-roadmap)

</div>

---

## 🧠 Core Architecture

**HigherEngine** pairs classical adversarial tree search with strict move-ordering heuristics to overcome Python's interpreter overhead and maximize branch cutoffs.

| Module | Algorithm / Technique | Purpose |
| :--- | :--- | :--- |
| **`search.py`** | **Minimax + Alpha-Beta Pruning** | Eliminates suboptimal branches using fail-soft `[alpha, beta]` bounds, cutting the effective branching factor |
| **`search.py`** | **Iterative Deepening** | Searches `Depth 1 → N` incrementally for strict time control and Principal Variation (PV) move feeding |
| **`search.py`** | **Quiescence Search (Q-Search)** | Extends search at leaf nodes (`depth == 0`) through noisy capture sequences to eliminate the **Horizon Effect** |
| **`ordering.py`** | **MVV-LVA & Killer Moves** | Prioritizes winning captures (*Most Valuable Victim - Least Valuable Aggressor*) to trigger instant beta-cutoffs |
| **`cli.py`** | **ANSI Colored Terminal UI** | Renders high-contrast Unicode pieces, highlighted last-move squares, and live search telemetry |

---

## 🔍 Search Pipeline

Every move **HigherEngine** plays passes through a three-stage feedback loop:

1. **Iterative Deepening Loop**
   Starts at `depth = 1` and increments (`1, 2, 3...`) until the time budget expires or `MAX_DEPTH` is reached. If the clock runs out mid-search, the engine safely falls back to the best move from the last completed depth while feeding the Principal Variation (PV) into the next iteration.
2. **Minimax with Alpha-Beta Pruning**
   Tracks `[alpha, beta]` score bounds down the game tree. Whenever a branch proves worse than an already-discovered alternative (`score >= beta` or `score <= alpha`), remaining sibling nodes are pruned immediately.
3. **Quiescence Search (Horizon Protection)**
   Instead of calling static evaluation blindly at `depth == 0` in the middle of a piece trade, **HigherEngine** enters Q-Search—evaluating captures and promotions using a **Stand-Pat** baseline until the position stabilizes into a "quiet" tactical state.

---

## 🖥️ Terminal Preview

Play directly in your terminal with ANSI-colored squares, Unicode chess pieces, and live search telemetry using standard algebraic or coordinate notation (`e2e4`, `Nf3`, `O-O`):

```text
  ╔════════════════════════╗
8 ║ ♜  ♞  ♝  ♛  ♚  ♝  ♞  ♜ ║   Engine    : HigherEngine v1.0
7 ║ ♟  ♟  ♟  ♟  .  ♟  ♟  ♟ ║   Depth     : 5 (Q-Depth: 8)
6 ║ .  .  .  .  .  .  .  . ║   Eval      : +0.35 (White slightly better)
5 ║ .  .  .  .  ♟  .  .  . ║   Nodes     : 48,920 (2.1s)
4 ║ .  .  .  .  ♙  .  .  . ║   PV Line   : e2e4 e7e5 g1f3 b8c6 f1b5
3 ║ .  .  .  .  .  ♘  .  . ║   Last Move : g1 -> f3
2 ║ ♙  ♙  ♙  ♙  .  ♙  ♙  ♙ ║
1 ║ ♖  ♘  ♗  ♕  ♔  ♗  .  ♖ ║
  ╚════════════════════════╝
    a  b  c  d  e  f  g  h

Your move (or 'undo' / 'hint' / 'quit'): 
```

---

## 🚀 Quick Start

### Prerequisites
* **Python 3.10+** (or **PyPy 3.10+** for maximum search speed)
* A terminal with **UTF-8** and **ANSI color** support *(Windows Terminal, iTerm2, GNOME Terminal, or VS Code Terminal)*

### Installation & Launch

```bash
# 1. Navigate to the project directory
cd higherengine

# 2. Create and activate a virtual environment
python -m venv venv
source venv/bin/activate        # Linux / macOS
# venv\Scripts\activate         # Windows

# 3. Install dependencies
pip install -r requirements.txt

# 4. Start the game
python main.py
```

### CLI Options

```bash
# Play as Black with a 3-second thinking limit per move
python main.py --color black --time 3.0

# Fixed search depth mode
python main.py --depth 5
```

### In-Game Commands

| Command | Action |
| :--- | :--- |
| `e2e4` / `Nf3` | Enter a move in coordinate or Standard Algebraic Notation (SAN) |
| `hint` | Ask **HigherEngine** to calculate and suggest the best move for your position |
| `undo` | Take back your last full move pair |
| `fen` | Print the current board state in Forsyth-Edwards Notation |
| `quit` | Exit the terminal session |

---

## ⚡ Performance & Benchmarks

Tested across standard tactical positions on single-threaded execution:

| Runtime | Search Speed (NPS) | Effective Branching Factor | Typical Tactical Depth (3s) |
| :--- | :--- | :--- | :--- |
| **CPython 3.11** | ~18k – 25k nodes/sec | `~5.8` (with MVV-LVA) | `Depth 4–5` (+ Q-Search) |
| **PyPy 3.10** | ~75k – 110k nodes/sec | `~5.8` (with MVV-LVA) | `Depth 6–7` (+ Q-Search) |

> **Tip:** Running `pypy3 main.py` boosts search throughput by **3x–5x** with zero code modifications.

---

## 📂 Project Structure

```text
higherengine/
├── main.py              # CLI entry point, argument parsing, and game loop
├── search.py            # Iterative Deepening, Alpha-Beta Minimax, and Quiescence Search
├── ordering.py          # MVV-LVA, PV-move sorting, and Killer Move heuristics
├── evaluation.py        # Material balance and Piece-Square Table (PST) scoring
├── cli.py               # ANSI color rendering, Unicode board display, and telemetry panel
├── requirements.txt     # Project dependencies
└── LICENSE              # MIT License
```

---

## 🗺️ Roadmap

- [x] Minimax with fail-soft Alpha-Beta Pruning
- [x] Iterative Deepening with strict time management
- [x] Quiescence Search (Capture & Promotion extensions with Stand-Pat)
- [x] Colored Terminal UI with Unicode pieces and live search telemetry
- [ ] **Transposition Table** using Zobrist Hashing
- [ ] **Tapered Evaluation** (Midgame & Endgame Piece-Square Tables)
- [ ] **Late Move Reductions (LMR)** & **Null Move Pruning (NMP)**
- [ ] **UCI Protocol Mode** (`--uci`) for external GUI compatibility

---

## 🤝 Contributing & License

Contributions, evaluation improvements, and terminal UI enhancements are welcome.  
Distributed under the **MIT License**.
