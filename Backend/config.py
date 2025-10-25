OPENAI_API_KEY = "#"

CARGOS = {
    "Desenvolvedor": {
        "Júnior": ["Conhecimentos básicos de programação", "Resolução de problemas simples"],
        "Pleno": ["Experiência com frameworks", "Trabalho em equipe"],
        "Sênior": ["Liderança técnica", "Arquitetura de sistemas"]
    },
    "Vendedor": {
        "Júnior": ["Comunicação básica", "Conhecimento de produtos"],
        "Pleno": ["Negociação", "Análise de vendas"],
        "Sênior": ["Estratégia de vendas", "Liderança de equipe"]
    },
    "Gerente": {
        "Júnior": ["Organização", "Comunicação interna"],
        "Pleno": ["Gestão de projetos", "Tomada de decisão"],
        "Sênior": ["Estratégia corporativa", "Liderança executiva"]
    }
}

PROMPT_ENTREVISTA = (
    "Você é um entrevistador de RH. Conduza uma entrevista para o cargo {cargo} no nível {nivel}. "
    "Competências esperadas: {competencias}. Pergunta ou resposta atual: {input}"
)

PROMPT_TREINAMENTO = (
    "Você é um coach de RH. Ensine boas práticas para entrevistas no cargo {cargo} no nível {nivel}. "
    "Competências esperadas: {competencias}. Entrada do usuário: {input}"
)
