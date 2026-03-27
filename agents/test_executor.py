import subprocess

class TestExecutorAgent:
    def run_pytest(self):
        # Run pytest in tests directory
        result = subprocess.run(['pytest', 'tests/'], capture_output=True, text=True)
        print(result.stdout)
        if result.stderr:
            print(result.stderr)
        return result.returncode == 0