<div align="center">

# Multi-Agent Pathfinding System

### Adaptive Navigation · Reinforcement Learning · Intelligent Coordination

**Final-year BEng (Hons) Software Engineering Research Project**

[![Python](https://img.shields.io/badge/Python-3.11-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Research](https://img.shields.io/badge/Project-Academic%20Research-6366F1?style=for-the-badge)](#research-objectives)
[![MAPF](https://img.shields.io/badge/Domain-Multi--Agent%20Pathfinding-0891B2?style=for-the-badge)](#overview)
[![Status](https://img.shields.io/badge/Status-In%20Development-F59E0B?style=for-the-badge)](#development-roadmap)

[Overview](#overview) · [Architecture](#proposed-system-architecture) · [Getting Started](#getting-started) · [Development Workflow](#development-workflow) · [Research](#experimental-evaluation)

</div>

---

## Overview

Multi-Agent Pathfinding (MAPF) addresses the challenge of coordinating multiple autonomous agents as they navigate a shared environment toward individual destinations while avoiding collisions and conflicts.

This research project investigates how reinforcement learning can support adaptive multi-agent navigation in environments containing static and dynamic obstacles. The project begins with a lightweight 2D simulation environment, providing a controlled platform for implementing, comparing and evaluating navigation strategies before considering higher-fidelity simulation.

> **Research vision:** Develop and evaluate intelligent navigation strategies that enable multiple agents to reach their destinations safely and efficiently under changing environmental conditions.

## Research Objectives

- Design a configurable 2D simulation environment for multi-agent navigation.
- Investigate adaptive path planning using reinforcement learning.
- Evaluate collision avoidance and coordination between autonomous agents.
- Compare learning-based approaches with conventional pathfinding baselines.
- Measure performance under varying agent densities and obstacle configurations.
- Establish reproducible experimental procedures and measurable evaluation criteria.

## Proposed System Architecture

```mermaid
flowchart TD
    A[Scenario Configuration] --> B[2D Simulation Environment]
    B --> C[Agent Observations]
    C --> D[Navigation Policy]
    D --> E[Agent Actions]
    E --> F[Movement and Conflict Resolution]
    F --> B
    F --> G[Rewards and Metrics]
    G --> H[Training and Evaluation]
    H -. Policy Updates .-> D
    B --> I[Visualization]
    H --> J[Experiment Results]
```

The architecture is a proposed design, subject to refinement during implementation and experimental validation.

| Component | Responsibility |
| --- | --- |
| Simulation environment | Grid representation, obstacles and environment state |
| Agent system | Agent positions, destinations, observations and actions |
| Navigation policy | Path planning and learning-based decision making |
| Conflict resolution | Detect and handle invalid movements and agent conflicts |
| Training engine | Manage learning episodes and policy updates |
| Evaluation engine | Collect metrics and compare navigation strategies |
| Visualization | Display simulation state and agent movement |

## Technology Stack

| Technology | Purpose | Status |
| --- | --- | --- |
| Python 3.11 | Core implementation | Local environment established |
| NumPy | Numerical operations and state representations | Available locally |
| PyTorch | Reinforcement learning implementation | Available locally; planned use |
| Pytest | Automated testing | Available locally; planned integration |
| Git / GitHub | Version control and collaboration workflow | Repository setup in progress |
| GitHub Actions | Continuous integration | Planned |
| NVIDIA Isaac Sim | Potential future 3D simulation extension | Optional future work |

## Proposed Repository Structure

```text
adaptive-mapf/
├── .github/
│   └── workflows/       # Continuous integration
├── src/
│   ├── environment/     # Simulation environment
│   ├── agents/          # Autonomous agent logic
│   ├── algorithms/      # Navigation algorithms
│   ├── simulation/      # Simulation execution
│   ├── training/        # Reinforcement learning
│   ├── evaluation/      # Research metrics
│   └── visualization/   # 2D visualization
├── configs/             # Experiment configurations
├── experiments/         # Research experiment definitions
├── tests/               # Unit and integration tests
├── docs/                # Technical and research documentation
├── data/                # Maps and scenario datasets
├── .gitignore
├── requirements.txt     # Dependency specification (planned if absent)
└── README.md
```

This is the intended structure; directories will be introduced as their components are implemented.

## Getting Started

### Prerequisites

- Python 3.11
- Git

### Local setup

```bash
git clone https://github.com/mohamedalisaifudeen/MultiAgent-Parth-Finding-System-Rl.git
cd MultiAgent-Parth-Finding-System-Rl
python3.11 -m venv .venv
source .venv/bin/activate
```

On Windows PowerShell, activate with `.venv\Scripts\Activate.ps1` instead.

Once the dependency manifest is available, install dependencies using:

```bash
python -m pip install -r requirements.txt
```

Simulation execution and training commands will be documented as stable entry points become available.

## Development Workflow

The repository adopts a staged development workflow inspired by professional software engineering practices.

```mermaid
flowchart LR
    F[feature/*] -->|Pull request| D[DEV]
    E[experiment/*] -->|Reviewed changes| D
    D -->|Integration PR| Q[QA]
    Q -->|Validated release PR| P[main / PROD]
    P --> R[Versioned Release]
```

| Branch | Purpose |
| --- | --- |
| `main` | Stable, validated research releases |
| `QA` | Integration testing and experimental validation |
| `DEV` | Active development and feature integration |
| `feature/*` | Individual features |
| `bugfix/*` | Defect corrections |
| `experiment/*` | Isolated research experiments |
| `hotfix/*` | Urgent corrections to stable releases |

### Feature development

```bash
git switch DEV
git pull origin DEV
git switch -c feature/your-feature-name
```

After implementation, review changes before staging and open a pull request into `DEV`. Promote validated changes through `QA` to `main`. Automated quality gates and branch protection are planned.

### Commit conventions

| Prefix | Example |
| --- | --- |
| `feat` | `feat: implement grid environment` |
| `fix` | `fix: resolve agent movement conflict` |
| `test` | `test: add collision detection tests` |
| `docs` | `docs: describe evaluation methodology` |
| `refactor` | `refactor: separate agent state management` |
| `chore` | `chore: configure project dependencies` |
| `experiment` | `experiment: evaluate obstacle density` |

## Experimental Evaluation

The proposed evaluation framework will compare navigation strategies across controlled scenarios using consistent configurations and random seeds.

| Metric | Description |
| --- | --- |
| Success rate | Proportion of agents or scenarios that reach their goals, reported separately |
| Collision count | Number of detected agent-agent or agent-obstacle collisions |
| Makespan | Time steps until all agents reach their goals in successful scenarios |
| Sum of costs | Total arrival-time cost across agents, using a documented cost convention |
| Path efficiency | Travel cost compared with an appropriate reference path |
| Computation time | Time required for planning or policy inference |
| Scalability | Performance as agent count and environment complexity increase |

Planned comparisons include conventional pathfinding baselines and learning-based strategies, with the final methods selected according to the research methodology. No experimental results are claimed at this stage.

### Reproducibility

Experiments will record scenario configurations, random seeds, algorithm parameters, software versions and evaluation results. Failed or timed-out runs will be reported separately to avoid biasing performance comparisons.

## Development Roadmap

| Phase | Deliverable | Status |
| --- | --- | --- |
| 01 | Repository setup and development environment | In progress |
| 02 | Configurable 2D simulation environment | In progress |
| 03 | Agent movement and collision handling | Planned |
| 04 | Conventional pathfinding baselines | Planned |
| 05 | Reinforcement learning integration | Planned |
| 06 | Multi-agent coordination and dynamic scenarios | Planned |
| 07 | Benchmarking and experimental evaluation | Planned |
| 08 | Research documentation and stable release | Planned |
| 09 | Higher-fidelity 3D simulation | Optional future work |

## Academic Context

| | |
| --- | --- |
| Researcher | Muhammed Ali Saifudeen |
| Degree | BEng (Hons) Software Engineering |
| University | University of Westminster |
| Institution | Informatics Institute of Technology (IIT), Sri Lanka |
| Academic year | 2026–2027 |
| Research area | Multi-agent systems, reinforcement learning and pathfinding |

## License and Academic Use

This repository is maintained as part of an undergraduate research project. No open-source license has been selected at this stage. Redistribution and reuse are subject to applicable university requirements and copyright permissions.

---

<div align="center">

**Multi-Agent Pathfinding System**

*Research-driven engineering for intelligent autonomous navigation.*

</div>
