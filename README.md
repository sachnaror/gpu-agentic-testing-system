# Agentic GPU Testing System

A self-driving GPU test system where plans are defined in `plan.md`, executed by multiple agents, and continuously improved using metrics, logs, and failure analysis.

## Overview

This system transforms traditional GPU testing into an intelligent, agent-driven workflow:

- **Planner Agent**: Reads `plan.md` and breaks it into executable steps
- **Test Executor Agent**: Runs pytest and GPU workloads
- **Monitoring Agent**: Collects GPU stats (nvidia-smi)
- **Failure Injection Agent**: Simulates crashes and overloads
- **Debug Agent**: Analyzes logs and suggests causes
- **Coverage Agent**: Runs pytest-cov and updates reports
- **Security Agent**: Runs security scans (bandit)

## Installation

```bash
pip install -r requirements.txt
```

## Usage

```bash
python cli.py plan
python cli.py run-tests
python cli.py inject-failure
python cli.py generate-report
python cli.py security-scan
```

## Flow

1. Read `plan.md`
2. Planner agent creates execution steps
3. Test agent runs pytest
4. Monitoring agent collects GPU metrics
5. Failure agent injects edge cases
6. Debug agent analyzes logs
7. Coverage agent updates reports
8. System outputs final result

## Memory System

Stores past failures for auto-suggestion:

```json
{
  "failure": "GPU OOM",
  "fix": "Reduce batch size"
}
```

Next time, the system suggests: "Seen this before, likely memory leak"
