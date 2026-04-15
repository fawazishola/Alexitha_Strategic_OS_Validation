# Alexitha Strategic OS Validation
## Multi-Agent Scheduling, Strategic Disclosure, and Welfare-Preserving Interventions in Axiom OS

## Purpose

This repository validates **Alexitha** as an embedded strategic reasoning agent inside **Axiom OS**.

The core research question is:

> Can an operating system be governed by an agent that models processes, daemons, and users as utility-bearing strategic actors, then use deterministic game-theoretic reasoning to preserve long-run system welfare?

This repository operationalizes that question through:

- **Tenet-backed equilibrium computation**
- **OS-level scheduling contention games**
- **strategic disclosure policies**
- **repeated daemon interaction modeling**
- **mechanism-design interventions**
- **live local Alexitha runtime embodiment**

The goal is not merely to show that a language exists.

The goal is to validate whether **Alexitha functions as a meaningful strategic systems governor**, where equilibrium logic directly shapes real scheduling and resource allocation decisions.

---

## Research Foundations

This validation platform is grounded in three complementary research artifacts:

- **Tenet** → equilibrium modeling, repeated strategic interaction, and mechanism design
- **Alexitha** → embedded operating-system agent architecture for utility-aware scheduling and strategic interventions
- **Imitation Is Not Intelligence** → formal argument for deterministic verification over statistical imitation in novel system states

Together, these papers define the theoretical, architectural, and epistemic foundations of Alexitha as a strategic reasoning governor inside Axiom OS.

---

## What Is Being Validated

This repository validates four synchronized layers:

### 1. Strategic equilibrium reasoning
Alexitha computes equilibria over:
- CPU contention
- memory bargaining
- repeated I/O cooperation
- daemon persistence conflicts
- intervention-induced equilibrium shifts

### 2. Welfare-preserving scheduler actions
Equilibrium solutions are bridged into:
- process priority updates
- fairness corrections
- anti-starvation interventions
- disclosure escalation
- mechanism penalties and rewards

### 3. Strategic disclosure policies
Alexitha decides how much system state to reveal under:
- low uncertainty
- bounded uncertainty
- adversarial process behavior
- user diagnostic overload

### 4. Live runtime embodiment
A local Alexitha model runtime is included so the strategic agent can be directly interrogated under simulated contention states.

---

## Why This Matters

Traditional operating systems optimize scheduling through static heuristics.

This repository explores a different hypothesis:

> scheduling itself can be treated as a repeated multi-agent game.

Under this framing:
- processes become strategic agents
- long-lived daemons form repeated interactions
- disclosure becomes an information-design problem
- scheduler interventions become mechanism design
- system health becomes long-run social welfare

Alexitha is therefore not simply a model hosted inside an OS.

It is an **embedded strategic governor**.

---

## Validation Flow

Recommended evaluation path:

1. Read `docs/zinovi_alignment.md`
2. Inspect `tenet_models/intervention_scheduler.tenet`
3. Review `scheduler/welfare_monitor.py`
4. Run the deterministic validation suite
5. Run the live Alexitha runtime
6. Compare equilibrium shifts before and after intervention

---

## One-Command Demo

```bash
python scripts/run_full_agent_scheduler_demo.py