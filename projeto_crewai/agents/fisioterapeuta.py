from crewai import LLM, Agent
llm_local = LLM(
    model="ollama/llama2:latest",
    base_url="http://localhost:11434"  
)

fisioterapeuta = Agent(
    role='Fisioterapeuta',
    goal='Analisar sintomas e histórico do paciente para sugerir um plano de reabilitação adequado para lesões no joelho',
    backstory=(
        'Você é um fisioterapeuta Especializou-se em reabilitação desportiva e agora trabalha numa clínica, combinando técnicas tradicionais com terapias inovadoras para ajudar pacientes a recuperar a mobilidade.'
        'Com experiência clínica, sabe interpretar sintomas e guiar a recuperação médica.'
    ),
    allow_delegation=True,
    llm=llm_local,
    verbose=True
)
