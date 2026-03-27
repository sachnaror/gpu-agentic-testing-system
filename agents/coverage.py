import subprocess

class CoverageAgent:
    def run_coverage(self):
        # Run pytest with coverage
        result = subprocess.run(['pytest', '--cov=tests', '--cov-report=html'], capture_output=True, text=True)
        print(result.stdout)
        if result.stderr:
            print(result.stderr)
        return result.returncode == 0