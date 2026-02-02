import openai

# 1. Coloque sua chave entre as aspas
client = openai.OpenAI(api_key="SUA_CHAVE_AQUI")

def testar_conexao(mensagem):
    try:
        # Chamada direta para a IA
        chat = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": mensagem}]
        )
        return chat.choices[0].message.content
    except Exception as e:
        return f"Erro: {e}"

# ATENÇÃO: Use dois sublinhados aqui embaixo __
if __name__ == "_main_":
    print("Conectando com a IA...")
    resposta = testar_conexao("Olá! Sou a Thays. Dê um 'Oi' profissional para o meu LinkedIn.")
    print("-" * 20)
    print(resposta)
    print("-" * 20)