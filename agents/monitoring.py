import subprocess

class MonitoringAgent:
    def collect_gpu_stats(self):
        # Run nvidia-smi to get GPU stats
        result = subprocess.run(['nvidia-smi'], capture_output=True, text=True)
        return result.stdout

    def check_thresholds(self):
        stats = self.collect_gpu_stats()
        # Simple check for usage < 95%
        if '95%' in stats:
            return False
        return True