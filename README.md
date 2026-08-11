# Dynamic Monopoly Experiment in oTree

An interactive, web-based economics experiment built with [oTree](https://www.otree.org/) (Python/Django) to study dynamic monopoly pricing, consumer durable goods dynamics, and market expectations across multiple periods.

---

## Overview

In a dynamic monopoly setting, a seller faces buyers across multiple time periods. The seller must account for buyer expectations, intertemporal substitution, and potential durable-goods price skimming or waiting behavior.

This project implements an experimental platform where human subjects or automated agents play as monopolists or buyers across sequential trading rounds to test theoretical market outcomes.

---

## Key Features

* **Multi-Period Market Dynamics:** Models sequential pricing decisions with discount factors ($\delta$) and evolving demand functions.
* **Flexible Player Roles:** Supports Monopolist vs. Buyer interactions or automated computer-buyer baselines.
* **Real-Time Payoff Calculations:** Dynamically updates profits, consumer surplus, and transaction histories after each round.
* **Custom Experimental Controls:** Configurable parameters for number of rounds, initial valuations, production costs, and discount rates via `settings.py`.
* **Data Logging:** Automatically exports session data, decision timestamps, and individual payoffs into CSV/Excel formats for econometric analysis.

---

## Repository Structure

```text
├── dynamic_monopoly/
│   ├── __init__.py          # Page sequence, models, and subsession/group/player logic
│   ├── Decision.html        # Seller/buyer decision interface
│   ├── Results.html         # Round payoff and transaction feedback page
│   ├── Instructions.html    # Participant instructions
│   ├── settings.py              # oTree configuration and session configurations
│   └── requirements.txt         # Project dependencies
└── README.md                # Project documentation
