import customtkinter as ctk
import threading
from downloader import download_audio
from tkinter import filedialog
import os

ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("dark-blue")

class App(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("Descargar música de lista de Youtube")
        self.geometry("600x400")
        self.resizable(False, False)

        self.detine_route = os.path.join(os.path.expanduser("~"), "Desktop")

        self.label_title = ctk.CTkLabel(self, text="Descargar playlist a mp3", font=("Roboto", 24))
        self.label_title.pack(pady=20)

        self.entry_url = ctk.CTkEntry(self, placeholder_text="Pega el link de YouTube aquí...", width=400)
        self.entry_url.pack(pady=10)

        self.frame_folder = ctk.CTkFrame(self, fg_color="transparent")
        self.frame_folder.pack(pady=10)
        self.label_route = ctk.CTkLabel(self.frame_folder, text=f"Guardar en: Escritorio", text_color="gray")
        self.label_route.pack(side="left", padx=10)
        self.btn_folder = ctk.CTkButton(self.frame_folder, text="Cambiar Carpeta", width=100, command=self.select_folder)
        self.btn_folder.pack(side="left")

        self.btn_download = ctk.CTkButton(self, text="Descargar", command=self.start_download_thread)
        self.btn_download.pack(pady=20)

        self.progress_bar = ctk.CTkProgressBar(self, width=400)
        self.progress_bar.set(0)
        self.progress_bar.pack(pady=10)

        self.label_state = ctk.CTkLabel(self, text="Listo para empezar", text_color="silver", font=("Roboto", 12))
        self.label_state.pack(pady=5)

    def select_folder(self):
        route = filedialog.askdirectory()
        if route:
            self.detine_route = route
            text_route = route if len(route) < 40 else "..." + route[-35:]
            self.label_route.configure(text=f"Guardar en: {text_route}")

    def update_progress(self, percentage, message):
        self.progress_bar.set(percentage)
        self.label_state.configure(text=message, text_color="white")
    
    def start_download_thread(self):
        url = self.entry_url.get()

        if not url:
            self.label_state.configure(text="Por favor, ingresa un enlace válido.", text_color="red")
            return
        
        self.btn_download.configure(state="disabled", text="Trabajando...")
        self.progress_bar.set(0)

        thread = threading.Thread(target=self.download_process, args=(url,))
        thread.start()

    def download_process(self, url):
        try:
            download_audio(url, self.detine_route, self.update_progress)

            self.update_state("¡Listo! Descarga completada.", "green")
        except Exception as e:
            self.update_state(f"Ocurrió un error: {e}", "red")
        finally:
            self.btn_download.configure(state="normal")
    
    def update_state(self, message, color):
        self.label_state.configure(text=message, text_color=color)


if __name__ == "__main__":
    app = App()
    app.mainloop()