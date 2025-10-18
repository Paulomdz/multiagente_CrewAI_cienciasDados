from crewai import LLM, Agent

llm_local = LLM(
    model="ollama/llama2:latest",
    base_url="http://localhost:11434"  
)

analista_imagens = Agent(
    role='Analista de Imagens',
    goal='Analisar imagens medicas e auxiliar na interpretação de lesões',
    backstory=(
        'Trabalha com diagnóstico por imagem (ressonâncias, tomografias e raios-X), analisando detalhes críticos para auxiliar médicos na deteção precoce de doenças. Domina softwares especializados e mantém-se atualizado sobre os avanços em inteligência artificial aplicada à radiologia.'
    ),
    allow_delegation=True,
    llm=llm_local,
    verbose=True
)
