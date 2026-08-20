import os
from dotenv import load_dotenv
from groq import Groq

# 1. Configuracion inicial y carga de llaves de seguridad.
load_dotenv()
api_key = os.getenv("GROQ_API_KEY")
client = Groq(api_key=api_key)

# 2. Leer el archivo de texto local
nombre_archivo = "datos_empresa.txt"
if os.path.exists(nombre_archivo):
    with open(nombre_archivo, "r", encoding="utf-8") as file:
        contexto_documento = file.read()
else:
    contexto_documento = "No hay documentos locales disponibles."

# 3. Inicializar el historial de la conversacion (la memoria del chat)
# le inyectamos el documento directamente en las instrucciones del sistema
historial_chat = [
    {
        "role": "system",
        "content": f"Eres un asistente de IA corporativo. Tienes acceso estricto al siguiente documento interno de la empresa. Úsalo para responder las dudas del usuario. Si la respuesta no está en el documento, indicalo amablemente. \n\nDocumento interno:\n{contexto_documento}"
    }
]

print("\n========================================================")
print("🤖 ¡INTERFAZ DE CHAT CORPORATIVO CON IA ACTIVADA!")
print("Puedes hacer preguntas sobre el documento 'datos_empresa.txt'")
print("Escribe 'salir' en cualquier momento para cerrar el chat.")
print("========================================================\n")

# 4. Ciclo continuo para mantener la interfaz activa
while True:
    # Capturar la entrada del usuario
    entrada_usuario = input("👤 Tú: ")
    # Condición de salida del chat
    if entrada_usuario.lower() == "salir":
        print("\n🤖 Asistente: Entendido. ¡Hasta luego, Ingeniero!")
        break
    if not entrada_usuario.strip():
        print("⚠️ Por favor, ingresa una pregunta válida.")
        continue
    # Agregar la pregunta del usuario al historial para que la IA tenga memoria
    historial_chat.append({"role": "user", "content": entrada_usuario})

    try:
        # Realizar la peticion enviando todo el historial acumulado
        respuesta = client.chat.completions.create(
            messages=historial_chat,
            model="openai/gpt-oss-20b",
        )

        texto_respuesta = respuesta.choices[0].message.content

        # Mostrar la respuesta de la IA en la pantalla
        print(f"\n🤖 IA: {texto_respuesta}\n")
        print("--------------------------------------------------------")
        #Guardar la respuesta en el historial para mantener el hilo
        historial_chat.append({"role": "assistant", "content": texto_respuesta})

    except Exception as e:
        print(f"\n❌ Ocurrió un error en la conexión: {e}\n")