# MODIFIED: adapted crew bindings from job application flow to industry analysis flow.
from typing import List

from crewai import Agent, Crew, Process, Task
from crewai.agents.agent_builder.base_agent import BaseAgent
from crewai.project import CrewBase, agent, crew, task



@CrewBase
class IndustryAnalysisCrew:
    """Practical CrewAI app: industry analysis research + reporting."""


    agents: List[BaseAgent]
    tasks: List[Task]

    @agent
    def industry_researcher(self) -> Agent:
        return Agent(
            config=self.agents_config["industry_researcher"],  # type: ignore[index]
            verbose=True,
            
        )

    @agent
    def industry_analyst(self) -> Agent:
        return Agent(
            config=self.agents_config["industry_analyst"],  # type: ignore[index]
            verbose=True,
        )

    @task
    def industry_research_task(self) -> Task:
        return Task(
            config=self.tasks_config["industry_research_task"]  # type: ignore[index]
        )

    @task
    def industry_analysis_task(self) -> Task:
        return Task(
            config=self.tasks_config["industry_analysis_task"],  # type: ignore[index]
            output_file="output/industry_analysis.md",
        )

    @crew
    def crew(self) -> Crew:
        return Crew(
            agents=self.agents,
            tasks=self.tasks,
            process=Process.sequential,
            verbose=True,
        )
