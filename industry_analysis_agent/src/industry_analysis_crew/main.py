#!/usr/bin/env python
import os
from pathlib import Path

from dotenv import load_dotenv

from industry_analysis_crew.crew import IndustryAnalysisCrew


DEFAULT_INPUTS = {
    "industry_name": "Generative AI"
}


def run() -> None:
    load_dotenv()
    Path("output").mkdir(parents=True, exist_ok=True)

    result = IndustryAnalysisCrew().crew().kickoff(inputs=DEFAULT_INPUTS)
    print("\n=== Crew Output ===\n")
    print(result)
    print("\nSaved file: output/industry_analysis.md")


if __name__ == "__main__":
    run()
