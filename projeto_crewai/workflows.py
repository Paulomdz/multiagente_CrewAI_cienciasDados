from crewai import Crew, Task
from agents.ortopedista import ortopedista
from agents.analista_imagens import analista_imagens
from agents.fisioterapeuta import fisioterapeuta

def criar_workflow(descricao_problema):
    # Tarefa 1: Análise clínica do ortopedista
    tarefa_ortopedista = Task(
        description=(
            f"Você recebeu a seguinte descrição clínica de um paciente:\n\n"
            f"{descricao_problema}\n\n"
            f"Avalie a situação e identifique possíveis lesões no joelho. "
            "Seu objetivo é gerar um parecer médico inicial com base no histórico e sintomas."
        ),
        expected_output="Parecer médico preliminar com possíveis diagnósticos.",
        agent=ortopedista,
    )

    # Tarefa 2: Análise das imagens médicas
    tarefa_imagens = Task(
        description=(
            "Com base no parecer do ortopedista e nas imagens médicas fornecidas, "
            "avalie se há lesões estruturais no joelho do paciente (ligamentos, cartilagem, etc). "
            "Você deve fornecer um laudo técnico que complemente o diagnóstico clínico."
        ),
        expected_output="Relatório técnico com análise das imagens e indicação de lesões estruturais.",
        agent=analista_imagens,
    )

    # Tarefa 3: Plano de reabilitação pelo fisioterapeuta
    tarefa_fisioterapia = Task(
        description=(
            "Com base no diagnóstico do ortopedista e no laudo técnico das imagens, "
            "crie um plano de reabilitação progressiva para o paciente. "
            "Inclua fases, duração aproximada e foco principal de cada fase."
        ),
        expected_output="Plano de reabilitação estruturado e progressivo.",
        agent=fisioterapeuta,
    )

    crew = Crew(
        agents=[ortopedista, analista_imagens, fisioterapeuta],
        tasks=[tarefa_ortopedista, tarefa_imagens, tarefa_fisioterapia],
        model="ollama/llama2:latest",
        verbose=True,
    )

    return crew
