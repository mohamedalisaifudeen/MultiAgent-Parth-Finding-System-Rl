
<div align="center">

# Adaptive Multi-Agent Pathfinding

### In Dynamic Constraints Using Distributed Learning

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![PyTorch](https://img.shields.io/badge/PyTorch-EE4C2C?style=for-the-badge&logo=pytorch&logoColor=white)
![Research](https://img.shields.io/badge/Type-Academic_Research-7B2FBE?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-In_Development-orange?style=for-the-badge)

**Decentralised Intelligence · Adaptive Navigation · Byzantine Resilience**

Final Year Research Project  
BEng (Hons) Software Engineering  
University of Westminster | Informatics Institute of Technology

---

[Overview](#overview) •
[Research Problem](#research-problem) •
[Research Contribution](#proposed-research-contribution) •
[Architecture](#conceptual-architecture) •
[Evaluation](#experimental-evaluation) •
[Roadmap](#development-roadmap)

</div>

---

## Overview

This research investigates decentralised multi-agent pathfinding (MAPF) in dynamic and unreliable environments using distributed learning.

The proposed framework aims to enable autonomous agents to navigate towards their respective goals while adapting to dynamic obstacles, heterogeneous movement constraints, limited communication and unreliable or Byzantine participants.

Unlike coordination approaches that treat all participating agents as equally reliable, this research investigates a trust-adaptive learning architecture in which agents independently assess the quality of peer contributions and dynamically adjust their reliance on shared information.

The framework will be developed and evaluated within a configurable simulation environment.

> **Project Status:** Active research and development. The mechanisms and experimental configurations described below represent the proposed research design, not completed or validated results.

---

## Research Problem

Real-world multi-agent systems operate under conditions that challenge conventional pathfinding and coordination approaches.

| Challenge | Description |
| :--- | :--- |
| Dynamic environments | Obstacles may appear, disappear or change position during navigation. |
| Agent heterogeneity | Agents may have different movement capabilities and sensing ranges. |
| Partial observability | Agents make decisions using limited local information. |
| Communication constraints | Information exchange is affected by bandwidth limitations, latency and packet loss. |
| Byzantine behaviour | Some agents may provide unreliable, inconsistent or deliberately corrupted information. |
| Scalability | Coordination must remain effective as the number of participating agents increases. |

The central research problem is maintaining effective coordination under these combined constraints without depending on a trusted central controller.

---

## Proposed Research Contribution

The proposed framework introduces two interconnected research mechanisms.

### 01 — Quality-Aware Weight Merging (QAWM)

A decentralised aggregation mechanism designed to assign different levels of importance to peer contributions based on locally estimated reliability.

The proposed quality estimation incorporates:

- **Consistency:** Agreement between peer reports and local observations.
- **Utility:** Estimated contribution of a peer to the receiving agent's local learning performance.
- **Peer Agreement:** Consistency with information received from neighbouring agents.

Quality scores are continuously updated to reflect changes in agent reliability.

The framework investigates whether reliability-weighted aggregation can improve robustness compared with uniform merging, outlier exclusion and conventional robust aggregation methods.

### 02 — Trust-Adaptive Mutual-Information Regularisation (TA-MIR)

A complementary learning mechanism designed to regulate an agent's dependence on information received from neighbouring agents.

When estimated neighbour reliability decreases, the regularisation mechanism increases the penalty associated with excessive dependence on peer information.

When neighbours are considered reliable, the mechanism permits greater cooperation.

The objective is to investigate whether adaptive reliance regularisation provides additional robustness beyond QAWM alone, particularly under simulated stealthy and colluding Byzantine behaviour.

---

## Conceptual Architecture

```mermaid
flowchart TD

    ENV["Dynamic Multi-Agent Environment"]

    ENV --> OBS["Local Observations"]
    OBS --> AGENT["Decentralised Learning Agent"]

    PEERS["Neighbouring Agents"] <-->|Peer Information| COM["Communication Protocol"]

    COM --> QUALITY["Local Quality Estimation"]

    QUALITY --> C["Consistency"]
    QUALITY --> U["Utility"]
    QUALITY --> P["Peer Agreement"]

    C --> QAWM["Quality-Aware Weight Merging"]
    U --> QAWM
    P --> QAWM

    QUALITY --> TRUST["Neighbour Trust Estimation"]
    TRUST --> TAMIR["Trust-Adaptive MI Regularisation"]

    QAWM --> AGENT
    TAMIR --> AGENT

    AGENT --> ACTION["Navigation Action"]
    ACTION --> ENV

    ENV --> METRICS["Experimental Evaluation"]

    style QAWM fill:#1d4ed8,color:#ffffff,stroke:#60a5fa
    style TAMIR fill:#7c3aed,color:#ffffff,stroke:#a78bfa
    style AGENT fill:#047857,color:#ffffff,stroke:#34d399
    style ENV fill:#334155,color:#ffffff
```

The proposed architecture follows a decentralised training and decentralised execution (DTDE) approach.

Each agent maintains its local decision-making process and exchanges relevant information with eligible neighbouring agents.

---

## Research Objectives

- Design a decentralised multi-agent pathfinding framework under dynamic constraints.
- Develop a locally computed, label-free peer reliability mechanism.
- Investigate quality-aware policy weight aggregation.
- Develop trust-adaptive mutual-information regularisation.
- Investigate communication-efficient, stale-tolerant coordination.
- Evaluate robustness under simulated agent faults and communication constraints.
- Analyse scalability and identify conditions under which the proposed mechanisms fail to outperform existing approaches.

---

## Simulation Environment

The initial implementation focuses on a two-dimensional grid-based simulation.

The proposed environment will support:

| Capability | Planned Support |
| :--- | :---: |
| Configurable grid layouts | Yes |
| Multiple autonomous agents | Yes |
| Individual start and goal positions | Yes |
| Static obstacles | Yes |
| Dynamic obstacles | Yes |
| Heterogeneous agent capabilities | Yes |
| Local agent observations | Yes |
| Collision detection | Yes |
| Communication delay | Yes |
| Packet loss | Yes |
| Synthetic agent faults | Yes |
| Configurable experimental scenarios | Yes |

The simulation environment provides a controlled platform for reproducible research experiments.

Physical robot deployment and real-world UAV testing are outside the scope of this project.

---

## Experimental Evaluation

The proposed framework will be evaluated through controlled comparative experiments and ablation studies.

### Experimental Variables

| Parameter | Proposed Configuration |
| :--- | :--- |
| Number of agents | 20, 50, 100, 200 |
| Byzantine agent proportion | 0%, 10%, 20%, 30% |
| Communication delay | 100 ms, 500 ms, 1000 ms |
| Packet loss | Configurable |
| Map complexity | Configurable |
| Dynamic obstacle density | Configurable |
| Agent capabilities | Heterogeneous |

### Evaluation Metrics

| Metric | Purpose |
| :--- | :--- |
| Success Rate | Measure successful goal completion without collisions. |
| Path Efficiency | Evaluate travel distance and time relative to reference paths. |
| Communication Overhead | Measure message frequency and bandwidth consumption. |
| Convergence Latency | Measure the time required for coordination to stabilise. |
| Scalability | Evaluate performance degradation as fleet size increases. |
| False Down-weighting | Assess whether honest but atypical agents are incorrectly considered unreliable. |

### Comparative Baselines

The research proposes comparisons against the following approaches:

| Method | Category |
| :--- | :--- |
| CBS / ECBS | Classical centralised pathfinding |
| QMIX | Centralised training with decentralised execution |
| PRIMAL | Learning-based decentralised pathfinding |
| Uniform Weight Merging | Unweighted aggregation |
| Outlier Exclusion | Reliability-based exclusion |
| Trimmed Mean | Robust aggregation |
| Geometric Median | Robust aggregation |
| QAWM | Proposed quality-aware aggregation |
| QAWM + TA-MIR | Proposed combined framework |

The evaluation will investigate both the benefits and limitations of the proposed mechanisms.

---

## Research Applications

Potential application domains motivating this research include:

- Autonomous warehouse robot fleets.
- Automated guided vehicles (AGVs).
- UAV fleet coordination.
- Autonomous logistics systems.
- Disaster-response robotics.
- Distributed autonomous navigation.

These domains motivate the research. The project itself is evaluated through simulation rather than operational deployment.

---

## Technology Stack

<div align="center">

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![PyTorch](https://img.shields.io/badge/PyTorch-EE4C2C?style=for-the-badge&logo=pytorch&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-013243?style=for-the-badge&logo=numpy&logoColor=white)
![Git](https://img.shields.io/badge/Git-F05032?style=for-the-badge&logo=git&logoColor=white)
![GitHub](https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white)
![GitHub Actions](https://img.shields.io/badge/GitHub_Actions-2088FF?style=for-the-badge&logo=githubactions&logoColor=white)

</div>

The proposed implementation uses Python-based simulation, reinforcement learning and numerical computing technologies.

The final selection of supporting frameworks and libraries will evolve during implementation.

---

## Development Roadmap

- [ ] Phase 01 — Simulation environment development
- [ ] Phase 02 — Agent observation and action modelling
- [ ] Phase 03 — Local reinforcement learning
- [ ] Phase 04 — Distributed communication protocol
- [ ] Phase 05 — Synthetic fault simulation
- [ ] Phase 06 — Quality-Aware Weight Merging
- [ ] Phase 07 — Trust-Adaptive Mutual-Information Regularisation
- [ ] Phase 08 — Baseline implementation
- [ ] Phase 09 — Comparative experiments and ablation studies
- [ ] Phase 10 — Research analysis and documentation

---

## Software Development Lifecycle

This repository follows a structured software development workflow with separate development, quality assurance and production branches.

```mermaid
flowchart LR

    F["Feature Branch"] --> D["DEV"]
    E["Experiment Branch"] --> D
    B["Bugfix Branch"] --> D

    D -->|Integration| Q["QA"]
    Q -->|Validated Release| P["main / PROD"]

    style D fill:#2563eb,color:#ffffff
    style Q fill:#d97706,color:#ffffff
    style P fill:#059669,color:#ffffff
```

### Branching Strategy

| Branch | Purpose |
| :--- | :--- |
| `main` | Stable and validated research releases |
| `QA` | Quality assurance and experimental validation |
| `DEV` | Active development and integration |
| `feature/*` | New feature implementation |
| `experiment/*` | Experimental algorithm development |
| `bugfix/*` | Bug resolution |
| `hotfix/*` | Critical release corrections |
| `docs/*` | Documentation updates |

### Commit Conventions

| Prefix | Purpose |
| :--- | :--- |
| `feat:` | New functionality |
| `fix:` | Bug fixes |
| `refactor:` | Code restructuring |
| `test:` | Automated tests |
| `docs:` | Documentation |
| `experiment:` | Research experiments |
| `perf:` | Performance improvements |
| `chore:` | Repository maintenance |
| `ci:` | Continuous integration configuration |

### Engineering Practices

The project aims to adopt:

- Feature-based development.
- Pull request-based integration.
- Automated unit and integration testing.
- Continuous integration.
- Version-controlled experiment configurations.
- Structured release management.
- Reproducible experimental workflows.

---

## Getting Started

Clone the repository:

```bash
git clone https://github.com/mohamedalisaifudeen/MultiAgent-Parth-Finding-System-Rl.git

cd MultiAgent-Parth-Finding-System-Rl
```

Switch to the development branch:

```bash
git switch DEV
```

Create a Python virtual environment:

```bash
python3.11 -m venv .venv
```

Activate the environment on macOS or Linux:

```bash
source .venv/bin/activate
```

Dependency installation and simulation execution instructions will be updated as the implementation progresses.

---

## Research Reproducibility

The experimental methodology aims to support reproducible evaluation through:

- Controlled random seeds.
- Version-controlled experiment configurations.
- Separate training, validation and evaluation scenarios.
- Consistent baseline comparison conditions.
- Recorded simulation parameters.
- Structured experimental logs.
- Comparative and ablation analysis.

Experimental findings will be documented following implementation and evaluation.

---

## Research Scope and Limitations

This project investigates decentralised coordination within a simulated environment.

The proposed threat model assumes an honest majority within each local agent neighbourhood.

The research does not claim formal Byzantine fault-tolerance guarantees, mathematical convergence guarantees or readiness for safety-critical physical deployment.

The effectiveness of the proposed mechanisms remains subject to empirical evaluation.

---

## Academic Information

| | |
| :--- | :--- |
| **Researcher** | Muhammed Ali Saifudeen |
| **Supervisor** | Hasindu Ramanayake |
| **Programme** | BEng (Hons) Software Engineering |
| **Institution** | Informatics Institute of Technology |
| **University** | University of Westminster |
| **Project Type** | Final Year Research Project |
| **Research Area** | Multi-Agent Reinforcement Learning and Distributed Intelligence |

---

<div align="center">

### Adaptive Intelligence. Distributed Coordination. Resilient Autonomy.

**Adaptive Multi-Agent Pathfinding in Dynamic Constraints Using Distributed Learning**

Final Year Research Project

Copyright © 2026 Muhammed Ali Saifudeen

</div>
