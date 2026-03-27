import typer
from agents.planner import PlannerAgent
from agents.test_executor import TestExecutorAgent
from agents.monitoring import MonitoringAgent
from agents.failure_injection import FailureInjectionAgent
from agents.debug import DebugAgent
from agents.coverage import CoverageAgent
from agents.security import SecurityAgent
import json

app = typer.Typer()

@app.command()
def plan():
    """Load plan.md and prepare steps"""
    planner = PlannerAgent()
    steps = planner.break_into_steps()
    typer.echo(f"Loaded plan with steps: {steps}")

@app.command()
def run_tests():
    """Run GPU tests"""
    executor = TestExecutorAgent()
    executor.run_pytest()
    typer.echo("Running GPU tests...")

@app.command()
def inject_failure():
    """Inject GPU failure"""
    injector = FailureInjectionAgent()
    injector.inject_failure()
    typer.echo("Injecting GPU failure")

@app.command()
def monitor():
    """Monitor GPU metrics"""
    monitor = MonitoringAgent()
    stats = monitor.collect_gpu_stats()
    typer.echo(f"GPU Stats: {stats}")

@app.command()
def debug():
    """Analyze logs and suggest fixes"""
    debugger = DebugAgent()
    analysis = debugger.analyze_logs()
    typer.echo(f"Debug Analysis: {analysis}")

@app.command()
def coverage():
    """Run coverage and update report"""
    cov = CoverageAgent()
    cov.run_coverage()
    typer.echo("Coverage report updated")

@app.command()
def security_scan():
    """Run security scan"""
    sec = SecurityAgent()
    sec.run_scan()
    typer.echo("Security scan completed")

@app.command()
def generate_report():
    """Generate final report"""
    # Collect all data and generate report
    typer.echo("Generating final report...")

if __name__ == "__main__":
    app()
