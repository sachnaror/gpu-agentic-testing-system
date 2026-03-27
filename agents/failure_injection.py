import subprocess
import time

class FailureInjectionAgent:
    def inject_failure(self):
        # Simulate GPU overload or crash
        # For demo, just run a heavy command or kill a process
        # In real scenario, use GPU stress tools
        print("Injecting GPU failure: Simulating overload")
        # Example: run a CUDA program that causes OOM
        # subprocess.run(['stress', '--gpu', '1', '--timeout', '10s'])
        time.sleep(2)
        print("Failure injected")