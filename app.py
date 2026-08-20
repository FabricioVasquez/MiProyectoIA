import os
from dotenv import load_dotenv
from groq import Groq

# 1. Cargar la variable de entorno desde el archivo .env de forma segura
load_dotenv()
api_key = os.getenv("GROQ_API_KEY")

# 2. Inicializar el cliente oficial de Groq
client = Groq(api_key=api_key)

# 3. Configurar la peticion al modelo Llama 3
respuesta = client.chat.completions.create(
    messages=[
        {
            "role": "system",
            "content": "Eres un asistente experto en ingenieria de sistemas de Latinoamerica.",
        },
        {
            "role": "user",
            "content": "¿Cuales son los 3 conceptos clave de IA aplicados a la ingeneria de sitemas?",
        },
    ],
    model="openai/gpt-oss-20b", # Modelo gratuito de Meta de alta Velocidad
)

# 4. Imprimir la respuesta de la IA en la consoal
print("\n--- Respuesta de la Inteligencia Artificial ---\n")
print(respuesta.choices[0].message.content)
