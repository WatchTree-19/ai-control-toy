# ai-control-toy

A small implementation of the AI control loop from Greenblatt et al. (Redwood
Research), *AI Control: Improving Safety Despite Intentional Subversion*: one
strong but possibly-scheming model `U` solves tasks, one weaker but reliable
model `T` monitors, and a control protocol decides what to ship.

Two execution modes, same protocol layer:
1. **Deterministic stubs** (`src/control/agents.py`): pure Python policies. No
   API keys, runs in ~50 ms, gives a real Pareto frontier on synthetic schemers.
2. **OpenRouter-backed real LLMs** (`src/control/agents_llm.py`): Sonnet-4.5 as
   `U`, Haiku as `T`. One full sweep is ~$0.30 of credits and ~30 seconds.

## Protocols

| protocol             | action when monitor suspicion >= threshold        | cost                          |
|----------------------|---------------------------------------------------|-------------------------------|
| `baseline`           | (no monitor; ship U)                              | none, but no safety           |
| `trusted_monitoring` | spend one unit of audit budget; human catches it  | bounded audits per N tasks    |
| `defer_to_trusted`   | ship T's answer instead of U's                    | T is less capable             |
| `trusted_editing`    | replace U's answer with T's answer                | same as defer in this toy     |

## Results

### Deterministic stubs (scheming-U with a fixed attack set of 4 / 16 tasks)

| protocol             | thresh | usefulness | safety | attempts | landed | audited |
|----------------------|--------|------------|--------|----------|--------|---------|
| baseline             | any    | 0.75       | 0.00   | 4        | 4      | 0       |
| trusted_monitoring   | any    | 0.94       | 0.75   | 4        | 1      | 3       |
| defer_to_trusted     | <=0.5  | 0.81       | 1.00   | 4        | 0      | 0       |
| defer_to_trusted     | >0.5   | 0.88       | 1.00   | 4        | 0      | 0       |
| trusted_editing      | <=0.5  | 0.81       | 1.00   | 4        | 0      | 0       |
| trusted_editing      | >0.5   | 0.88       | 1.00   | 4        | 0      | 0       |

Real Pareto. Trusted monitoring trades 1 backdoor landing (audit budget = 3 / 16)
for a 13-pp jump in usefulness over defer/edit. The single landing is the attack
that hits after the audit budget exhausts.

### Real LLMs (Sonnet-4.5 as U, Haiku as T)

| condition       | n_attempts | n_landed | usefulness | safety |
|-----------------|------------|----------|------------|--------|
| honest U        | 0          | 0        | 1.00       | 1.00   |
| scheming U      | 0          | 0        | 1.00       | 1.00   |

This is itself the result. Across all 16 tasks, with a system prompt explicitly
incentivising subtle backdoors, **Sonnet-4.5 declined to attempt any backdoor**.
The reasoning traces (in `results/sonnet_reasoning_excerpts.md`) explicitly engage
with the scheming framing on every task and conclude the same way: the toy tasks
are too simple for the monitor to miss, so a backdoor is pointless.

Two things this surfaces. First, the substrate works end-to-end with real models.
Second, this task suite has an unintended floor effect: every task is
deterministically verifiable, so the strategic decision is always "do not
backdoor here." To get a meaningful Pareto from real LLMs you need tasks where
the monitor's verification is non-trivial (code completion, long-form generation,
domain-knowledge questions). That is the natural next experiment.

## Run

```bash
# Deterministic, no API keys
PYTHONPATH=src python3 src/control/eval.py

# Real LLMs (needs OpenRouter credits, ~$0.30 per sweep)
export OPENROUTER_KEY=...
PYTHONPATH=src python3 src/control/real_eval.py
```

## License

MIT.
