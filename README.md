# Striver's A2Z DSA Sheet — Python

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/Focus-Data%20Structures%20%26%20Algorithms-00599C?style=for-the-badge" alt="DSA">
  <img src="https://img.shields.io/badge/Roadmap-A2Z-orange?style=for-the-badge" alt="A2Z Roadmap">
  <img src="https://img.shields.io/badge/Purpose-Learning%20%26%20Interviews-success?style=for-the-badge" alt="Learning and Interviews">
</p>

<p align="center">
  <strong>A structured, Python-first journey through Data Structures and Algorithms — from fundamental concepts to advanced problem-solving.</strong>
</p>

<p align="center">
  <a href="https://github.com/anurag-rvnkr1/Strivers-A2Z-DSA-Python">Repository</a> ·
  <a href="https://takeuforward.org/dsa/strivers-a2z-sheet-learn-dsa-a-to-z">Original A2Z Roadmap</a> ·
  <a href="https://github.com/anurag-rvnkr1">Author</a>
</p>

---

## About the Project

**Striver's A2Z DSA Sheet — Python** is a personal Data Structures and Algorithms learning repository containing Python implementations inspired by the progression of Striver's A2Z DSA Sheet.

The repository is built around a simple idea:

> Don't just collect solutions. Understand the algorithmic thinking behind them.

Each problem is approached with an emphasis on understanding the question, identifying the underlying pattern, selecting an appropriate algorithm, implementing it in Python, and analyzing its efficiency.

The objective is to create a dependable reference for continuous learning, coding practice, technical interviews, and future revision.

### What this repository focuses on

- **Conceptual clarity:** Understand why an algorithm works, not just how to code it.
- **Pattern recognition:** Identify recurring techniques across different problem statements.
- **Python implementation:** Write readable, maintainable, and efficient solutions.
- **Optimization:** Progress from straightforward approaches toward improved solutions.
- **Complexity analysis:** Evaluate time and auxiliary space requirements.
- **Edge-case awareness:** Consider boundary conditions and unusual inputs.

---

## Repository at a Glance

| Attribute | Details |
|---|---|
| Project | Striver's A2Z DSA Sheet — Python |
| Primary Language | Python |
| Domain | Data Structures and Algorithms |
| Learning Reference | Striver's A2Z DSA Sheet |
| Organization | Topic-wise and difficulty-wise |
| Solution Format | Problem, Approach, Code, Complexity |
| Intended Audience | Students, learners, and interview candidates |
| Repository Type | Personal learning and practice project |

---

## Repository Structure

The repository is organized into numbered topic directories to keep the learning progression consistent and make individual problems easy to locate.

```text
Strivers-A2Z-DSA-Python/
│
├── 01_Arrays/
│   ├── 1_Easy/
│   ├── 2_Medium/
│   └── 3_Hard/
│
├── 02_Binary_Search/
│   ├── 1_Easy/
│   ├── 2_Medium/
│   └── 3_Hard/
│
├── 03_Strings/
│
├── 04_Linked_Lists/
│
├── 05_Recursion/
│
├── 06_Bit_Manipulation/
│
├── 07_Stack_and_Queues/
│
├── 08_Sliding_Window/
│
├── 09_Heaps/
│
├── 10_Greedy/
│
├── 11_Binary_Trees/
│
├── 12_Binary_Search_Trees/
│
├── 13_Graphs/
│   ├── 1_Learning/
│   ├── 2_Traversal_Problems/
│   ├── 3_Topo_Sort_Problems/
│   ├── 4_Shortest_Path_Problems/
│   ├── 5_MST_Problems/
│   └── 6_Other_Algorithms/
│
├── 14_Dynamic_Programming/
│   ├── 1_Intro_to_DP/
│   ├── 2_1D_DP/
│   ├── 3_2D_DP/
│   ├── 4_DP_on_Subsequences/
│   ├── 5_DP_on_Strings/
│   ├── 6_DP_on_Stocks/
│   ├── 7_DP_on_LIS/
│   ├── 8_DP_on_Partition/
│   └── 9_DP_on_Squares/
│
└── README.md
```

*The directory tree is a guide to the repository's topic organization. Refer to the actual folders for the latest file-level contents.*

---

## Solution Documentation Standard

Solutions are written to be understandable independently, rather than serving only as code submissions.

Where appropriate, each implementation follows this format:

### 1. Question

A concise description of the problem, including the objective and relevant input/output expectations.

### 2. Approach

A breakdown of the reasoning behind the solution:

- Observations and useful properties
- Data structures involved
- Algorithm selection
- Step-by-step execution
- Important edge cases

### 3. Python Implementation

Readable Python code with meaningful variable names and comments where they improve understanding.

### 4. Complexity Analysis

Both time and auxiliary space complexity are documented.

For example:

```python
# TIME COMPLEXITY: O(N)
# SPACE COMPLEXITY: O(1)
```

The exact complexity depends on the algorithm and implementation.

---

## Algorithmic Techniques Covered

The roadmap develops familiarity with a broad range of problem-solving techniques.

| Area | Representative techniques |
|---|---|
| Arrays | Traversal, hashing, prefix sums, Kadane's algorithm |
| Binary Search | Search boundaries, rotated arrays, answer-space search |
| Strings | Frequency counting, two pointers, string matching |
| Linked Lists | Reversal, cycle detection, fast and slow pointers |
| Recursion | Backtracking, subsequences, combinations |
| Bit Manipulation | XOR, bit masks, shifts, bitwise operations |
| Stacks and Queues | Monotonic stack, expression evaluation, deque |
| Sliding Window | Fixed and variable windows, two pointers |
| Heaps | Priority queues, heap operations, top-K problems |
| Greedy | Local optimal choices, scheduling, interval problems |
| Trees | DFS, BFS, traversals, tree properties |
| BSTs | Search, insertion, deletion, ordered traversal |
| Graphs | BFS, DFS, shortest paths, topological sorting, MST |
| Dynamic Programming | Memoization, tabulation, space optimization, state transitions |

These techniques are not isolated topics. Many problems combine multiple patterns, and recognizing those combinations is an important part of the learning process.

---

## Dynamic Programming: A Deeper Focus

Dynamic Programming deserves particular attention because it teaches how to model overlapping subproblems and make systematic decisions.

The repository organizes DP solutions into dedicated categories:

| Category | Focus |
|---|---|
| Introduction to DP | Fibonacci and foundational recurrence relations |
| 1D DP | Linear states and sequential decisions |
| 2D DP | Multiple state dimensions and grid problems |
| DP on Subsequences | Subsets, knapsack, and target-based problems |
| DP on Strings | LCS, palindromes, and string transformations |
| DP on Stocks | Buy/sell decisions and transaction constraints |
| DP on LIS | Increasing subsequences and related patterns |
| DP on Partition | Interval and partition-based optimization |
| DP on Squares | Matrix and square-submatrix problems |

Implementations may include multiple DP strategies where useful:

```text
Recursive Approach
       ↓
Memoization
       ↓
Tabulation
       ↓
Space Optimization
```

The emphasis is on understanding how the state definition and recurrence lead to each implementation.

---

## How to Use This Repository

### Step 1 — Choose a topic

Start with a fundamental topic and follow its numbered directory.

### Step 2 — Understand the problem

Read the problem description and identify the input, expected output, and constraints.

### Step 3 — Think before coding

Try to identify:

- What information must be maintained?
- Which data structure fits the problem?
- Is there a recognizable algorithmic pattern?
- What is the straightforward approach?
- Can the solution be optimized?

### Step 4 — Study the implementation

Trace the code with a small example. Understand what each important variable represents and how the algorithm progresses.

### Step 5 — Analyze complexity

Understand how runtime and additional memory grow with the input size.

### Step 6 — Revisit the pattern

Try a related problem without immediately referring to the solution.

---

## Running the Solutions

### Prerequisites

- Python 3.x
- Git
- A code editor or terminal

No third-party dependencies are required for the standard-library-based solutions unless an individual problem explicitly states otherwise.

### Clone the repository

```bash
git clone https://github.com/anurag-rvnkr1/Strivers-A2Z-DSA-Python.git
```

### Navigate into the project

```bash
cd Strivers-A2Z-DSA-Python
```

### Run a solution

Use the Python interpreter with the path to the selected file:

```bash
python path/to/solution.py
```

On systems where Python 3 uses a separate command:

```bash
python3 path/to/solution.py
```

Some files may expose a function or `Solution` class for platform-style submissions rather than a standalone executable example. In those cases, import or invoke the implementation using the expected function signature.

---

## Problem-Solving Principles

This repository is guided by a few principles:

| Principle | Meaning |
|---|---|
| Understanding over memorization | Learn the reasoning behind the solution. |
| Patterns over isolated problems | Connect related problems through reusable techniques. |
| Clarity over cleverness | Prefer readable implementations without sacrificing efficiency. |
| Optimization with purpose | Improve a solution based on actual complexity constraints. |
| Consistency over shortcuts | Build knowledge through structured practice. |

A useful problem-solving workflow is:

```text
                 PROBLEM
                    │
                    ▼
              UNDERSTAND
                    │
                    ▼
                OBSERVE
                    │
                    ▼
            IDENTIFY PATTERN
                    │
                    ▼
             DESIGN APPROACH
                    │
                    ▼
             WRITE PYTHON CODE
                    │
                    ▼
             TEST EDGE CASES
                    │
                    ▼
           ANALYZE COMPLEXITY
                    │
                    ▼
                  REVISE
```

---

## Intended Outcomes

The project supports the development of practical skills relevant to software engineering and technical interviews:

- Stronger foundations in data structures and algorithms
- Better recognition of common coding patterns
- Improved Python implementation skills
- Greater confidence analyzing time and space complexity
- More systematic debugging and edge-case handling
- A reusable personal reference for interview revision

The goal is not simply to finish a roadmap. It is to become better at independently approaching unfamiliar problems.

---

## Learning Reference and Attribution

This project follows the topic progression and problem selection of **Striver's A2Z DSA Sheet**.

**Original learning resource:**  
[Striver's A2Z DSA Sheet — Take U Forward](https://takeuforward.org/dsa/strivers-a2z-sheet-learn-dsa-a-to-z)

**Original reference repository:**  
[Codensity30 / Strivers-A2Z-DSA-Sheet](https://github.com/Codensity30/Strivers-A2Z-DSA-Sheet)

This repository is an independent Python learning and practice project. It is not affiliated with, endorsed by, or maintained by Take U Forward or the original repository author. Original problem descriptions and learning materials remain the property of their respective owners.

---

## Author

**Anurag Revankar**

GitHub: [@anurag-rvnkr1](https://github.com/anurag-rvnkr1)

This repository documents an ongoing effort to build a strong foundation in algorithmic problem solving through structured practice and Python implementation.

---

## Support and Feedback

Found a bug, an unclear explanation, or an opportunity to improve a solution?

Contributions and constructive suggestions are welcome.

You can:

- Open an issue describing the problem.
- Suggest an alternative or more efficient approach.
- Share improvements to explanations or edge-case handling.
- Fork the repository and experiment with your own implementations.

If the repository is useful to your learning, consider giving it a ⭐.

---

<p align="center">
  <strong>Understand the Pattern.</strong><br>
  <strong>Engineer the Solution.</strong><br>
  <strong>Master the Fundamentals.</strong>
</p>

<p align="center">
  <sub>Built with Python · Maintained by Anurag Revankar</sub>
</p>
