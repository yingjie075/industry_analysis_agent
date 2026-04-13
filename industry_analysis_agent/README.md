## Execution Flow (Key Part)

Step 1: Receive Input  
- The system accepts `industry_name` as input (for example: Generative AI).

Step 2: Task Decomposition  
- The crew splits work into two sequential tasks:
  - `industry_research_task`
  - `industry_analysis_task`

Step 3: Agent A Execution (`industry_researcher`)  
- The researcher collects structured industry facts:
  - market status
  - value chain/business model patterns
  - demand/supply dynamics
  - policy/technology/macro factors
  - risks and constraints

Step 4: Agent B Execution (`industry_analyst`)  
- The analyst consumes the research context and produces a structured report with:
  - Industry Status
  - Major Players
  - Development Trends

Step 5: Output Result  
- Final report is saved to:
  - `output/industry_analysis.md`




## Modified Parts

- Renamed package and crew to `industry_analysis_crew` / `IndustryAnalysisCrew`
- Updated `agents.yaml` from job-application roles to industry-analysis roles
- Updated `tasks.yaml` to industry analysis workflow and output schema
- Updated runtime input to use `industry_name`
- Switched model configuration for local Ollama usage
