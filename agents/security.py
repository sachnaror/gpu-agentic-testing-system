import subprocess

class SecurityAgent:
    def run_scan(self):
        # Run bandit for security scan
        result = subprocess.run(['bandit', '-r', '.'], capture_output=True, text=True)
        print(result.stdout)
        if result.stderr:
            print(result.stderr)
        return result.returncode == 0