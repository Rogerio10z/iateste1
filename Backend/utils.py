import openai
from config import OPENAI_API_KEY

openai.api_key = OPENAI_API_KEY

def gerar_resposta(mensagens):
    response = openai.ChatCompletion.create(
        model="gpt-4o",
        messages=mensagens,
        temperature=0.7,
        max_tokens=500
    )
    return response.choices[0].message.content

def gerar_feedback(resposta_usuario, cargo, nivel, competencias):
    prompt = (
        f"Analise a seguinte resposta de um candidato para o cargo {cargo} ({nivel}) "
        f"com competências {competencias}: {resposta_usuario}. "
        "Dê uma nota de 0 a 10, com pontos fortes e fracos."
    )
    response = openai.ChatCompletion.create(
        model="gpt-4o",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.5,
        max_tokens=200
    )
    return response.choices[0].message.content
