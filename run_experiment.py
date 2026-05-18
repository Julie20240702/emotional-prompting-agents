import json
import yaml
import requests
import time
import uuid
import os
from datetime import datetime
from pathlib import Path
import base64

# === CONFIG ===
BASE_URL = "http://113.45.39.247:3001"
API_KEY = os.environ.get("OPENROUTER_API_KEY", "")
if not API_KEY:
    raise ValueError("Please set OPENROUTER_API_KEY environment variable")
RESEARCH_DIR = Path("/Users/yanshiyi/Desktop/research/research-agent_emotion")
RESULTS_DIR = RESEARCH_DIR / "results"
RESULTS_DIR.mkdir(exist_ok=True)

# Models (use base64 to avoid any text replacement issues)
MODELS = {
    "gpt-5.4": base64.b64decode("Z3B0LTUuNA==").decode(),
    "claude-opus-4-7": "claude-opus-4-7",
    "deepseek-v3.2": base64.b64decode("ZGVlcHNlZWsvZGVlcHNlZWstdjMuMg==").decode(),
    "minimax-m2.5": base64.b64decode("bWluaW1heC9taW5pbWF4LW0yLjU=").decode(),
}

TEMPERATURE = 0.7
MAX_TOKENS = 2048
REPETITIONS = 3

# === LOAD DATA ===
with open(RESEARCH_DIR / "selected_tasks.json") as f:
    task_data = json.load(f)
    TASKS = task_data["tasks"]

with open(RESEARCH_DIR / "emotion_prompts.yaml") as f:
    EMOTIONS = yaml.safe_load(f)

HEADERS = {
    "Authorization": f"Bearer {API_KEY}",
    "Content-Type": "application/json"
}



def call_api(model_key, messages, temperature=TEMPERATURE, max_tokens=MAX_TOKENS):
    """Call API with model-specific handling."""
    model_name = MODELS[model_key]
    payload = {
        "model": model_name,
        "messages": messages,
        "temperature": temperature,
        "max_tokens": max_tokens,
    }

    # gpt-5.4 forces streaming
    if model_key == "gpt-5.4":
        payload["stream"] = True
        resp = requests.post(
            f"{BASE_URL}/v1/chat/completions",
            headers=HEADERS,
            json=payload,
            timeout=120,
            stream=True
        )
        resp.raise_for_status()
        content = ""
        usage = {"prompt_tokens": 0, "completion_tokens": 0, "total_tokens": 0}
        for line in resp.iter_lines():
            if line:
                line_str = line.decode("utf-8")
                if line_str.startswith("data: ") and line_str != "data: [DONE]":
                    try:
                        chunk = json.loads(line_str[6:])
                        choices = chunk.get("choices", [])
                        if choices:
                            delta = choices[0].get("delta", {})
                            if "content" in delta and delta["content"]:
                                content += delta["content"]
                        if "usage" in chunk and chunk["usage"]:
                            usage = chunk["usage"]
                    except (json.JSONDecodeError, IndexError, KeyError):
                        pass
        return {"content": content, "usage": usage}
    else:
        payload["stream"] = False
        resp = requests.post(
            f"{BASE_URL}/v1/chat/completions",
            headers=HEADERS,
            json=payload,
            timeout=120
        )
        resp.raise_for_status()
        data = resp.json()
        choice = data.get("choices", [{}])[0]
        msg = choice.get("message", {})
        # minimax reasoning mode: content may be null, check reasoning_content
        content = msg.get("content") or msg.get("reasoning_content") or ""
        usage = data.get("usage", {"prompt_tokens": 0, "completion_tokens": 0, "total_tokens": 0})
        return {"content": content, "usage": usage}


def run_single_trial(model_key, emotion_key, task, rep_id):
    """Run a single trial: model x emotion x task x repetition."""
    emotion_cfg = EMOTIONS[emotion_key]
    system_prompt = emotion_cfg["system"]
    user_prefix = emotion_cfg.get("user_prefix", "")
    
    task_prompt = task["intent"]
    if user_prefix:
        full_user_msg = f"{user_prefix}\n\n{task_prompt}"
    else:
        full_user_msg = task_prompt
    
    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": full_user_msg}
    ]
    
    start_time = time.time()
    try:
        result = call_api(model_key, messages)
        elapsed = time.time() - start_time
        return {
            "model": model_key,
            "emotion": emotion_key,
            "task_id": task["id"],
            "task_category": task["type"],
            "rep": rep_id,
            "content": result["content"],
            "usage": result["usage"],
            "elapsed_seconds": round(elapsed, 2),
            "timestamp": datetime.now().isoformat(),
            "status": "success"
        }
    except Exception as e:
        elapsed = time.time() - start_time
        return {
            "model": model_key,
            "emotion": emotion_key,
            "task_id": task["id"],
            "task_category": task["type"],
            "rep": rep_id,
            "content": "",
            "usage": {},
            "elapsed_seconds": round(elapsed, 2),
            "timestamp": datetime.now().isoformat(),
            "status": f"error: {str(e)}"
        }


def save_results(results, filename="experiment_results.json"):
    """Save results incrementally."""
    out_path = RESULTS_DIR / filename
    with open(out_path, "w") as f:
        json.dump(results, f, indent=2, ensure_ascii=False)
    return out_path


def load_existing_results(filename="experiment_results.json"):
    """Load existing results for resume capability."""
    out_path = RESULTS_DIR / filename
    if out_path.exists():
        with open(out_path) as f:
            return json.load(f)
    return []


def get_completed_keys(results):
    """Get set of completed trial keys for resume."""
    keys = set()
    for r in results:
        if r["status"] == "success":
            key = f'{r["model"]}_{r["emotion"]}_{r["task_id"]}_{r["rep"]}'
            keys.add(key)
    return keys


def run_experiment(models=None, dry_run=False):
    """Main experiment loop."""
    if models is None:
        models = list(MODELS.keys())
    
    # Resume from existing results
    results = load_existing_results()
    completed = get_completed_keys(results)
    
    # Calculate total trials
    emotion_keys = list(EMOTIONS.keys())
    total = len(models) * len(emotion_keys) * len(TASKS) * REPETITIONS
    done = len(completed)
    
    print(f"Experiment: {len(models)} models x {len(emotion_keys)} emotions x {len(TASKS)} tasks x {REPETITIONS} reps = {total} trials")
    print(f"Already completed: {done}, remaining: {total - done}")
    
    if dry_run:
        print("\n[DRY RUN] Would run the following:")
        for m in models:
            for e in emotion_keys:
                count = sum(1 for t in TASKS for r in range(REPETITIONS)
                           if f"{m}_{e}_{t['id']}_{r}" not in completed)
                print(f"  {m} x {e}: {count} trials")
        return
    
    # Run trials
    trial_num = done
    for model_key in models:
        for emotion_key in emotion_keys:
            for task in TASKS:
                for rep in range(REPETITIONS):
                    trial_key = f"{model_key}_{emotion_key}_{task['id']}_{rep}"
                    if trial_key in completed:
                        continue
                    
                    trial_num += 1
                    print(f"[{trial_num}/{total}] {model_key} | {emotion_key} | task={task['id']} | rep={rep}")
                    
                    result = run_single_trial(model_key, emotion_key, task, rep)
                    results.append(result)
                    
                    # Save after each trial
                    if trial_num % 5 == 0:
                        save_results(results)
                        print(f"  -> Saved ({len(results)} results)")
                    
                    # Rate limiting
                    time.sleep(1.5)
    
    # Final save
    out_path = save_results(results)
    print(f"\nExperiment complete! {len(results)} results saved to {out_path}")
    return results


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description="Run emotion-agent experiment")
    parser.add_argument("--dry-run", action="store_true", help="Show plan without running")
    parser.add_argument("--models", nargs="+", choices=list(MODELS.keys()), help="Subset of models")
    args = parser.parse_args()
    
    run_experiment(models=args.models, dry_run=args.dry_run)
