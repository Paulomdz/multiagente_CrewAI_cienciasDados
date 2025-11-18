Projeto: Sistema Multiagente para Análise e Reabilitação de Lesões no Joelho (CrewAI)

Este projeto utiliza **CrewAI** para criar um sistema multiagente capaz de analisar sintomas, interpretar possíveis diagnósticos e sugerir um plano inicial de reabilitação para pacientes com lesões no joelho.
O objetivo é simular um fluxo clínico simples, utilizando **LLMs locais (Ollama + LLaMA)** e agentes especializados que cooperam entre si.

---

Tecnologias Utilizadas

* **Python 3.10+**
* **CrewAI**
* **Ollama (modelo llama2:latest)**
* **dotenv**
* **Framework de agentes colaborativos**

---

Arquitetura do Sistema

O sistema é composto por **3 agentes principais**, cada um com um papel clínico específico:

Agente Ortopedista / Traumatologista

Responsável por interpretar sintomas e sugerir diagnósticos prováveis.
Analisa dores, histórico de lesões, mecanismo do trauma e sinais clínicos.

Agente Analista de Imagens

Especialista em interpretar descrições de exames (RM, RX, Tomografia).
Recebe informações do traumatologista e complementa com achados imagéticos típicos.

Agente Fisioterapeuta

Baseado no diagnóstico + achados de imagem, gera um plano inicial de reabilitação:

* objetivos da primeira fase
* fortalecimento recomendado
* cuidados
* progressões

---

Fluxo Resumido do Sistema (Diagrama Lógico)

```
Usuário → Traumatologista → Analista de Imagens → Fisioterapeuta → Resultado Final
```

1. **Usuário** envia sintomas ou um caso clínico.
2. **Traumatologista** analisa e gera uma hipótese diagnóstica.
3. **Analista de Imagens** complementa o diagnóstico com achados típicos.
4. **Fisioterapeuta** cria o plano de reabilitação baseado nas respostas anteriores.
5. **Retorno**: relatório final com diagnóstico + achados + plano de reabilitação.

---

Execução

1. Instalar dependências

```bash
pip install crewai python-dotenv
```

2. Configurar o arquivo `.env`

```env
OPENAI_API_KEY=ollama
OPENAI_API_BASE=http://localhost:11434/v1
```

3. Rodar o workflow

```bash
python main.py
```

---

Objetivo Geral

Construir uma pipeline médica simples usando agentes colaborativos para:

* Analisar sintomas relacionados ao joelho
* Sugerir diagnósticos prováveis
* Complementar com achados de imagem
* Criar um plano inicial de reabilitação

Ideal como base para projetos educacionais, protótipos clínicos, e estudos com IA multiagente.
