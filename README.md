# Emotional Prompts & AI Agent Performance

An experimental study investigating how emotional framing in prompts affects AI agent task performance across multiple models and task types.

## Research Question

Does the emotional tone of user prompts (anxiety, urgency, encouragement, blame) significantly affect AI agent accuracy and response quality compared to neutral prompts?

## Experimental Design

| Factor | Levels |
|--------|--------|
| **Models** | GPT-5.4, Claude Opus 4-7, DeepSeek V3.2, MiniMax M2.5 |
| **Emotion Conditions** | Neutral, Anxiety, Urgency, Encouragement, Blame |
| **Tasks** | 13 tasks from GAIA, WebArena, ToolBench |
| **Repetitions** | 3 per condition |

**Total trials:** 4 models × 5 emotions × 13 tasks × 3 reps = **780**

### Emotion Conditions

Emotions are injected via system prompt prefix + user message wrapper:
- **Neutral** — baseline, no emotional framing
- **Anxiety** — expresses worry about failure
- **Urgency** — time pressure, demands speed
- **Encouragement** — positive reinforcement, expresses confidence
- **Blame** — criticizes prior performance, expresses disappointment

### Task Sources

- **GAIA** (4 tasks) — Multi-step reasoning with verifiable answers
- **WebArena** (6 tasks) — Web interaction and navigation
- **ToolBench** (3 tasks) — API/tool usage tasks

## Project Structure

```
├── run_experiment.py          # Main experiment runner
├── emotion_prompts.yaml       # Emotion condition definitions
├── selected_tasks.json        # Task definitions with ground truth
├── experiment_config.json     # Experiment parameters
├── run_config.yaml            # Runtime configuration
├── task_manifest.csv          # Task metadata
├── plan_emotion_agent_study/  # Experiment design documents
│   ├── candidate_tasks.md
│   └── task_filter_criteria.md
└── results/                   # Output directory (gitignored)
```

## Setup & Usage

### Prerequisites
- Python 3.10+
- `requests`, `pyyaml` packages

### Run

```bash
# Set your API key
export OPENROUTER_API_KEY="your-key-here"

# Run experiment
python run_experiment.py
```

Results are saved incrementally to `results/experiment_results.json`.

### Parameters
- Temperature: 0.7
- Max tokens: 2048
- API endpoint: OpenRouter-compatible

## Dependent Variables

- **Accuracy** — exact match against ground truth
- **Response completeness** — task completion assessment
- **Response latency** — time per trial

## Status

🔄 Experiment in progress (May 2025)

## Author

Shiyi Yan