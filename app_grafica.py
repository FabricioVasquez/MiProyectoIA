import os
import customtkinter as ctk
from dotenv import load_dotenv
from groq import Groq

# Configuracion estetica de la interfaz
ctk.set_appearance_mode("system")  # Modo de apariencia: "light", "dark", "system"
ctk.set_default_color_theme("blue")  # Tema de color: "blue", "

class ChatCorporativoIA(ctk.CTk):
    def __init__(self):
        super().__init__()

        # 1. Configuracion inicial y carga de llaves de seguridad.
        load_dotenv()
        api_key = os.getenv("GROQ_API_KEY")
        self.client = Groq(api_key=api_key)

        # 2. Cargar documento local
        self.contexto_documento = self.leer_archivo_local()

        # 3. Historial con memoria e inyeccion del documento
        self.historial_chat = [
            {
                "role": "system",
                "content": f"Eres un asistente de IA corporativo con una interfaz gráfica moderna. Tienes acceso estricto al siguiente documento. Úsalo para responder. Si no está ahí, indícalo amablemente.\n\nDOCUMENTO:\n{self.contexto_documento}"
            }
        ]

        # Configurar la ventana principal
        self.title("⚙️ TechLatam AI - Asistente Corporativo")
        self.geometry("600x700")
        self.grid_rowconfigure(0, weight=1) 
        self.grid_columnconfigure(0, weight=1)

         # --- DISEÑO DE LA INTERFAZ VIRTUAL ---
        
        # 1. Caja de texto para el historial del chat (Scrollable)
        self.caja_chat = ctk.CTkTextbox(self, width=560, height=550, corner_radius=12, font=("Segoe UI", 14))
        self.caja_chat.grid(row=0, column=0, padx=20, pady=(20, 10), sticky="nsew")
        self.caja_chat.insert("0.0", "🤖 Sistema: Bienvenido, Ingeniero Vásquez. Interfaz gráfica lista. Pregúntame sobre las políticas de la empresa...\n\n")
        self.caja_chat.configure(state="disabled") # Bloquear escritura manual en el historial

        # 2. Marco contenedor inferior (Input + Botón)
        self.marco_entrada = ctk.CTkFrame(self, fg_color="transparent")
        self.marco_entrada.grid(row=1, column=0, padx=20, pady=(0, 20), sticky="ew")
        self.marco_entrada.grid_columnconfigure(0, weight=1)

        # 3. Campo de entrada de texto del usuario
        self.entrada_usuario = ctk.CTkEntry(self.marco_entrada, placeholder_text="Escribe tu consulta aquí...", height=40, corner_radius=8)
        self.entrada_usuario.grid(row=0, column=0, padx=(0, 10), sticky="ew")
        self.entrada_usuario.bind("<Return>", lambda event: self.enviar_mensaje()) # Enviar con la tecla Enter

        # 4. Botón de envío
        self.boton_enviar = ctk.CTkButton(self.marco_entrada, text="Enviar 🚀", width=100, height=40, corner_radius=8, command=self.enviar_mensaje)
        self.boton_enviar.grid(row=0, column=1, sticky="e")

    def leer_archivo_local(self):
        nombre_archivo = "datos_empresa.txt"
        if os.path.exists(nombre_archivo):
            with open(nombre_archivo, "r", encoding="utf-8") as archivo:
                return archivo.read()
        return "No hay documentos locales disponibles."

    def enviar_mensaje(self):
        texto_usuario = self.entrada_usuario.get().strip()
        if not texto_usuario:
            return

        # Limpiar el campo de entrada inmediatamente
        self.entrada_usuario.delete(0, 'end')

        # Mostrar el mensaje del usuario en la pantalla gráfica
        self.caja_chat.configure(state="normal")
        self.caja_chat.insert("end", f"👤 Tú: {texto_usuario}\n\n")
        self.caja_chat.configure(state="disabled")
        self.caja_chat.yview("end") # Auto-scroll hacia abajo

        # Guardar en la memoria del historial
        self.historial_chat.append({"role": "user", "content": texto_usuario})

        # Deshabilitar botón temporalmente mientras procesa la IA
        self.boton_enviar.configure(state="disabled", text="Pensando...")
        self.update()

        try:
            # Consultar a la IA
            respuesta = self.client.chat.completions.create(
                messages=self.historial_chat,
                model="openai/gpt-oss-20b"
            )
            texto_ia = respuesta.choices[0].message.content

            # Mostrar respuesta de la IA en la pantalla gráfica
            self.caja_chat.configure(state="normal")
            self.caja_chat.insert("end", f"🤖 IA: {texto_ia}\n\n--------------------------------------------------------\n\n")
            self.caja_chat.configure(state="disabled")
            self.caja_chat.yview("end")

            # Guardar la respuesta en la memoria
            self.historial_chat.append({"role": "assistant", "content": texto_ia})

        except Exception as e:
            self.caja_chat.configure(state="normal")
            self.caja_chat.insert("end", f"❌ Error del sistema: {e}\n\n")
            self.caja_chat.configure(state="disabled")

        # Reactivar botón
        self.boton_enviar.configure(state="normal", text="Enviar 🚀")

if __name__ == "__main__":
    app = ChatCorporativoIA()
    app.mainloop()