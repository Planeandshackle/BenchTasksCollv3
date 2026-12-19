# Evaluation script for activity-logger
import os, sys

task_name = "activity-logger"
base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
required = ["docs/task.md", "docs/agent_system_prompt.md"]
missing = [p for p in required if not os.path.isfile(os.path.join(base, p))]
if missing:
    print("FAIL missing files:", missing)
    sys.exit(1)
print("PASS: task", task_name, "scaffold present")
