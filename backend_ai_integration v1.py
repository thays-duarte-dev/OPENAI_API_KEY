import openai

# 1. Coloque sua chave real aqui dentro das aspas
CHAVE_API = "SUA_CHAVE_AQUI"

client = openai.OpenAI(api_key=CHAVE_API)

def gerar_insight_tech(prompt):
    try:
        # Chamada direta para a inteligência da OpenAI
        execucao = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": prompt}]
        )
        return execucao.choices[0].message.content
    except Exception as erro:
        return f"Nota: Verifique a conexão ou a chave. Detalhe: {erro}"

if __name__ == "__main__":
    print("🚀 Iniciando integrador inteligente da Thays...")
    
    # O que a IA vai responder para o seu print do LinkedIn
    pergunta = "Dê uma dica de ouro para uma desenvolvedora autodidata que busca sua primeira vaga de R$ 5k."
    
    resposta = gerar_insight_tech(pergunta)
    
    print("-" * 30)
    print(f"RESPOSTA DA IA: \n{resposta}")
    print("-" * 30)