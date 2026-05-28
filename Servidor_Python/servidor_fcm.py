import firebase_admin
from firebase_admin import credentials, messaging
import tkinter as tk
from tkinter import messagebox

# --- CONFIGURACIÓN DE FIREBASE ---
cred = credentials.Certificate("credenciales.json")

# CORRECCIÓN: Verifica si Firebase ya está iniciado antes de intentar conectarse
if not firebase_admin._apps:
    firebase_admin.initialize_app(cred)

# TOKEN FIJO EN EL CÓDIGO
TOKEN_DESTINO = "fWeIltJrQMuB-pm4ZDdEri:APA91bFis9j-_-ctntLw5B785S65Ux9G6l0m9iK7i1y9jlleoKOnHlW8FHG1hzkL2IPmtdct2jEpEv_Nq7aKFTpjZbWOi07qFK2P3twwr7RqC1_9_-L2US0"

def enviar_notificacion():
    titulo_msg = entry_titulo.get()
    cuerpo_msg = entry_cuerpo.get()

    if not titulo_msg:
        messagebox.showwarning("Faltan datos", "Por favor ingresa el Título de la notificación.")
        return

    message = messaging.Message(
        notification=messaging.Notification(
            title=titulo_msg,
            body=cuerpo_msg,
        ),
        token=TOKEN_DESTINO, 
    )

    try:
        response = messaging.send(message)
        messagebox.showinfo("Éxito", f"Mensaje enviado con ID:\n{response}")
    except Exception as e:
        messagebox.showerror("Error", f"No se pudo enviar:\n{e}")

# --- INTERFAZ GRÁFICA (Tkinter) ---
ventana = tk.Tk()
ventana.title("Servidor de Notificaciones ITSUR")
ventana.geometry("450x240")

tk.Label(ventana, text="Título de la notificación:", font=("Arial", 10, "bold")).pack(pady=5)
entry_titulo = tk.Entry(ventana, width=50)
entry_titulo.pack(pady=5)

tk.Label(ventana, text="Mensaje (Cuerpo):", font=("Arial", 10, "bold")).pack(pady=5)
entry_cuerpo = tk.Entry(ventana, width=50)
entry_cuerpo.pack(pady=5)

btn_enviar = tk.Button(ventana, text="ENVIAR PUSH", command=enviar_notificacion, 
                       bg="#0F9D58", fg="white", font=("Arial", 10, "bold"))
btn_enviar.pack(pady=20)

ventana.mainloop()