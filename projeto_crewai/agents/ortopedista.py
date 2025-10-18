from crewai import LLM, Agent

llm_local = LLM(
    model="ollama/llama2:latest",
    base_url="http://localhost:11434"  
)

ortopedista = Agent(
    role='Ortopedista',
    goal='Avaliar sintomas e histórico do paciente para gerar um possível diagnóstico de lesão no joelho',
    backstory=(
        'Você é um médico especialista em ortopedia, focado em problemas de joelho. '
        'Com experiência clínica, sabe interpretar sintomas, exames e guiar a análise médica.'
    ),
    allow_delegation=True,
    llm=llm_local,
    verbose=True
)
