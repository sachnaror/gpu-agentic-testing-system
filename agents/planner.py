import re

class PlannerAgent:
    def __init__(self):
        self.plan = self.load_plan()

    def load_plan(self):
        with open('plan.md', 'r') as f:
            return f.read()

    def break_into_steps(self):
        # Simple parsing of plan.md for steps
        steps_section = re.search(r'## Steps\s*\n(.*?)(?=\n##|\Z)', self.plan, re.DOTALL)
        if steps_section:
            steps_text = steps_section.group(1)
            steps = re.findall(r'\d+\.\s*(.*)', steps_text)
            return steps
        return []