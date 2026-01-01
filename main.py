#!/usr/bin/env python3
"""Transcendent Purpose Formulation Engine - Author: Pranay M"""
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.prompt import Prompt
from rich.markdown import Markdown
from modules import *

console = Console()

def main():
    console.print(Panel("✨ TRANSCENDENT PURPOSE FORMULATION ENGINE ✨\nDefining Meaning for Advanced Civilizations", style="bold yellow"))
    mods = [("Purpose Generator", PurposeGenerator()), ("Value Synthesizer", ValueSynthesizer()),
            ("Meaning Explorer", MeaningExplorer()), ("Goal Hierarchy", GoalHierarchyBuilder()),
            ("Legacy Planner", LegacyPlanner()), ("Ethical Trajectory", EthicalTrajectoryMapper()),
            ("Existential Questions", ExistentialQuestionAnalyzer()), ("Civilization Compass", CivilizationCompass()),
            ("Transcendence Paths", TranscendencePathwayFinder()), ("Purpose Evaluator", PurposeEvaluator())]
    while True:
        table = Table(title="Purpose Modules")
        for i,(n,_) in enumerate(mods,1): table.add_row(str(i),n)
        table.add_row("0","Exit")
        console.print(table)
        c = Prompt.ask("Select", choices=[str(i) for i in range(len(mods)+1)])
        if c == "0": break
        query = Prompt.ask("Input")
        m = mods[int(c)-1][1]
        result = m.generate_purpose(query) if hasattr(m,'generate_purpose') else m.synthesize_values(query) if hasattr(m,'synthesize_values') else m.explore_meaning(query) if hasattr(m,'explore_meaning') else m.build_hierarchy(query) if hasattr(m,'build_hierarchy') else m.plan_legacy(query,"1000 years") if hasattr(m,'plan_legacy') else m.map_trajectory(query,"ideal") if hasattr(m,'map_trajectory') else m.analyze_question(query) if hasattr(m,'analyze_question') else m.provide_direction(query) if hasattr(m,'provide_direction') else m.find_pathway(query,"transcendence") if hasattr(m,'find_pathway') else m.evaluate_purpose(query)
        console.print(Panel(Markdown(result), title=mods[int(c)-1][0], border_style="yellow"))

if __name__ == "__main__": main()
