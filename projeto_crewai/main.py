from workflows import criar_workflow

if __name__ == "__main__":
    print("=== Sistema de Diagnóstico e Reabilitação de Lesões no Joelho ===")
    descricao = input("\n📋 Descreva o caso clínico do paciente:\n> ")

    print("\n🧠 Iniciando fluxo de trabalho com agentes...\n")
    crew = criar_workflow(descricao)
    
resultado_final = crew.kickoff(inputs={"descricao": descricao})

print("\n✅ Resultado Final:\n")
print(resultado_final)
