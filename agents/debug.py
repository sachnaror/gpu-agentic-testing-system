import json
import os

class DebugAgent:
    def analyze_logs(self):
        # Read logs or memory for past failures
        if os.path.exists('memory.json'):
            with open('memory.json', 'r') as f:
                memory = json.load(f)
            # Simple suggestion based on memory
            if memory:
                return f"Past failure: {list(memory.keys())[0]}, Suggested fix: {list(memory.values())[0]}"
        return "No known issues found"

    def suggest_root_cause(self, error):
        # Basic pattern matching
        if "OOM" in error:
            return "Memory leak detected"
        elif "crash" in error:
            return "GPU driver issue"
        return "Unknown issue"