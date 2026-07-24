import tkinter as tk
from tkinter import messagebox, simpledialog, scrolledtext
import webbrowser
from PIL import Image, ImageTk  # Necesario para redimensionar la imagen
import os
import sys

# Función auxiliar para obtener rutas compatibles con el .exe y el .py


def obtener_ruta_recurso(relativo):
    try:
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relativo)

# Función auxiliar para cargar y redimensionar iconos a 35x35


def cargar_icono(ruta, master=None):
    try:
        ruta_completa = obtener_ruta_recurso(ruta)
        imagen_original = Image.open(ruta_completa)
        imagen_redimensionada = imagen_original.resize(
            (35, 35), Image.Resampling.LANCZOS
        )
        return ImageTk.PhotoImage(imagen_redimensionada, master=master)
    except Exception as e:
        print(f"No se pudo cargar la imagen {ruta}: {e}")
        return None

# Función para obtener la ruta del archivo de código fuente compatible con PyInstaller


def obtener_ruta_script():
    if getattr(sys, 'frozen', False):
        base_path = sys._MEIPASS
    else:
        base_path = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(base_path, "main.py")


# --------- # MENÚ PRINCIPAL (VENTANA 1) # --------- #


class VentanaPrincipal:

    def __init__(self, root):
        self.root = root
        self.root.title("Menú Principal")
        self.root.geometry("360x310")
        self.root.resizable(False, False)
        self.root.config(bg="#34495e")

        self.label_titulo = tk.Label(
            root,
            text="Sistema de Cronómetro",
            font=("Arial", 20, "bold"),
            fg="white",
            bg="#34495e",
        )
        self.label_titulo.pack(pady=(20, 10))

        try:
            ruta_logo = obtener_ruta_recurso("Iconos/Tiempo.ico")
            imagen_original = Image.open(ruta_logo)
            imagen_redimensionada = imagen_original.resize(
                (90, 100), Image.Resampling.LANCZOS
            )
            self.imagen_logo = ImageTk.PhotoImage(
                imagen_redimensionada, master=root)

            self.label_imagen = tk.Label(
                root, image=self.imagen_logo, bg="#34495e"
            )
            self.label_imagen.pack(pady=5)
        except Exception as e:
            print(f"No se pudo cargar la imagen: {e}")

        self.label_sub = tk.Label(
            root,
            text="Seleccione una opción para continuar",
            font=("Arial", 11),
            fg="#bdc3c7",
            bg="#34495e",
        )
        self.label_sub.pack(pady=5)

        self.icono_config = cargar_icono("Iconos/Reloj_Arena.ico", root)

        self.btn_nuevo_usuario = tk.Button(
            root,
            text=" Configurar Conexión",
            image=self.icono_config,
            compound=tk.LEFT,
            font=("Arial", 12, "bold"),
            bg="#2ecc71",
            fg="white",
            bd=2,
            relief="raised",
            width=220,
            anchor="w",
            padx=10,
            command=self.abrir_configuracion,
        )
        self.btn_nuevo_usuario.pack(pady=15)

    def abrir_configuracion(self):
        self.root.withdraw()
        root_config = tk.Toplevel(self.root)
        VentanaConfigurarTiempo(root_config, self.root)


# --------- # VENTANA CONFIGURAR TIEMPO DE CONEXIÓN # --------- #


class VentanaConfigurarTiempo:

    def __init__(self, root, ventana_anterior=None):
        self.root = root
        self.ventana_anterior = ventana_anterior
        self.root.title("Configurar Conexión")
        self.root.geometry("360x240")
        self.root.resizable(False, False)
        self.root.config(bg="#34495e")
        self.root.grab_set()

        self.icono_atras = cargar_icono("Iconos/Volver.ico", root)

        if self.icono_atras:
            self.btn_atras = tk.Button(
                root,
                image=self.icono_atras,
                bg="#34495e",
                bd=0,
                activebackground="#34495e",
                command=self.regresar_menu,
            )
            self.btn_atras.place(x=10, y=10)

        self.label_bienvenida = tk.Label(
            root,
            text="¡Bienvenido al sistema!",
            font=("Arial", 14, "bold"),
            fg="white",
            bg="#34495e",
        )
        self.label_bienvenida.pack(pady=(15, 5))

        self.label_nombre = tk.Label(
            root,
            text="Ingresa tu nombre:",
            font=("Arial", 11),
            fg="#bdc3c7",
            bg="#34495e",
        )
        self.label_nombre.pack(pady=2)

        self.entry_nombre = tk.Entry(
            root, font=("Arial", 12), width=20, justify="center"
        )
        self.entry_nombre.pack(pady=5)

        self.label_pregunta = tk.Label(
            root,
            text="¿Cuánto tiempo va a estar conectado? (minutos)",
            font=("Arial", 11),
            fg="#bdc3c7",
            bg="#34495e",
        )
        self.label_pregunta.pack(pady=2)

        self.entry_tiempo = tk.Entry(
            root, font=("Arial", 12), width=10, justify="center"
        )
        self.entry_tiempo.pack(pady=5)

        self.icono_iniciar_cron = cargar_icono("Iconos/Iniciar.ico", root)

        self.btn_iniciar_cron = tk.Button(
            root,
            text=" Iniciar Cronómetro",
            image=self.icono_iniciar_cron,
            compound=tk.LEFT,
            font=("Arial", 11, "bold"),
            bg="#2ecc71",
            fg="white",
            bd=2,
            relief="raised",
            width=220,
            anchor="w",
            padx=10,
            command=self.ir_al_cronometro,
        )
        self.btn_iniciar_cron.pack(pady=10)

    def regresar_menu(self):
        self.root.destroy()
        if self.ventana_anterior:
            self.ventana_anterior.deiconify()

    def ir_al_cronometro(self):
        nombre_usuario = self.entry_nombre.get().strip()
        tiempo_str = self.entry_tiempo.get().strip()

        if not nombre_usuario:
            messagebox.showerror(
                "Error",
                "Por favor ingrese su nombre.",
                parent=self.root,
            )
            return

        if not tiempo_str.isdigit() or int(tiempo_str) <= 0:
            messagebox.showerror(
                "Error",
                "Por favor ingrese un tiempo válido en minutos.",
                parent=self.root,
            )
            return

        minutos_conectado = int(tiempo_str)
        self.root.destroy()

        root_crono = tk.Toplevel()
        CronometroApp(root_crono, nombre_usuario,
                      minutos_conectado, self.ventana_anterior)


# --------- # CRONÓMETRO (VENTANA 2) # --------- #


class CronometroApp:

    def __init__(self, root, nombre_usuario="Usuario", minutos_conectado=0, ventana_principal=None):
        self.root = root
        self.nombre_usuario = nombre_usuario
        self.minutos_conectado = minutos_conectado
        self.ventana_principal = ventana_principal

        self.root.title(f"Cronómetro - {self.nombre_usuario}")
        self.root.geometry("450x360")
        self.root.resizable(False, False)
        self.root.config(bg="#34495e")
        self.root.grab_set()

        self.icono_atras = cargar_icono("Iconos/Volver.ico", root)

        if self.icono_atras:
            self.btn_atras = tk.Button(
                root,
                image=self.icono_atras,
                bg="#34495e",
                bd=0,
                activebackground="#34495e",
                command=self.regresar_a_configuracion,
            )
            self.btn_atras.place(x=10, y=10)

        self.label_info_usuario = tk.Label(
            root,
            text=f"Usuario: {self.nombre_usuario} | Tiempo asignado: {self.minutos_conectado} min",
            font=("Arial", 11, "bold"),
            fg="#f1c40f",
            bg="#34495e",
        )
        self.label_info_usuario.pack(pady=(15, 0))

        self.frame_tiempo = tk.Frame(root, bg="#34495e")
        self.frame_tiempo.pack(pady=15)

        self.icono_reloj_arena = cargar_icono("Iconos/Calendario.ico", root)

        if self.icono_reloj_arena:
            self.label_reloj_arena = tk.Label(
                self.frame_tiempo,
                image=self.icono_reloj_arena,
                bg="#34495e",
            )
            self.label_reloj_arena.pack(side=tk.LEFT, padx=5)

        self.label_tiempo = tk.Label(
            self.frame_tiempo,
            text="00:00:00.000",
            font=("Consolas", 32, "bold"),
            fg="white",
            bg="#34495e",
        )
        self.label_tiempo.pack(side=tk.LEFT, padx=5)

        self.frame_inferior = tk.Frame(root, bg="#34495e")
        self.frame_inferior.pack(pady=10, padx=10, fill="x", anchor="w")

        self.frame_botones = tk.Frame(self.frame_inferior, bg="#34495e")
        self.frame_botones.pack(side=tk.LEFT, anchor="w")

        self.tiempo_acumulado = 0
        self.corriendo = False
        self.inicio_tiempo = 0
        self.actualizacion_id = None
        self.estado_alerta_actual = None

        self.icono_mas = cargar_icono("Iconos/Mas.ico", root)
        self.icono_alto = cargar_icono("Iconos/Alto.ico", root)
        self.icono_reiniciar = cargar_icono("Iconos/Reiniciar.ico", root)
        self.icono_desarrollador = cargar_icono("Iconos/hacker.ico", root)

        self.btn_iniciar = tk.Button(
            self.frame_botones,
            text=" Iniciar",
            image=self.icono_mas,
            compound=tk.LEFT,
            font=("Arial", 11, "bold"),
            bg="#2ecc71",
            fg="white",
            bd=2,
            relief="raised",
            width=160,
            anchor="w",
            padx=10,
            command=self.iniciar,
        )
        self.btn_iniciar.pack(pady=5, anchor="w")

        self.btn_detener = tk.Button(
            self.frame_botones,
            text=" Detener",
            image=self.icono_alto,
            compound=tk.LEFT,
            font=("Arial", 11, "bold"),
            bg="#e74c3c",
            fg="white",
            bd=2,
            relief="raised",
            width=160,
            anchor="w",
            padx=10,
            command=self.detener,
        )
        self.btn_detener.pack(pady=5, anchor="w")

        self.btn_reiniciar = tk.Button(
            self.frame_botones,
            text=" Reiniciar",
            image=self.icono_reiniciar,
            compound=tk.LEFT,
            font=("Arial", 11, "bold"),
            bg="#3498db",
            fg="white",
            bd=2,
            relief="raised",
            width=160,
            anchor="w",
            padx=10,
            command=self.reiniciar,
        )
        self.btn_reiniciar.pack(pady=5, anchor="w")

        self.btn_desarrollador = tk.Button(
            self.frame_botones,
            text=" Desarrollador",
            image=self.icono_desarrollador,
            compound=tk.LEFT,
            font=("Arial", 11, "bold"),
            bg="#c0158f",
            fg="white",
            bd=2,
            relief="raised",
            width=160,
            anchor="w",
            padx=10,
            command=self.desarrollador,
        )
        self.btn_desarrollador.pack(pady=5, anchor="w")

        self.frame_alerta = tk.Frame(self.frame_inferior, bg="#34495e")
        self.frame_alerta.pack(side=tk.LEFT, padx=(30, 0), anchor="center")

        self.label_imagen_alerta = tk.Label(self.frame_alerta, bg="#34495e")
        self.label_imagen_alerta.pack()

        self.label_texto_alerta = tk.Label(
            self.frame_alerta,
            text="",
            font=("Arial", 10, "bold"),
            fg="#f5f503",
            bg="#34495e",
        )
        self.label_texto_alerta.pack(pady=(5, 0))

        self.actualizar_imagen_tiempo(self.minutos_conectado)

    def actualizar_imagen_tiempo(self, minutos_restantes):

        if minutos_restantes <= 1:
            ruta_img = "Iconos/Llorando.ico"
            texto = "TE RESTA MENOS DE 1 Min"
            nuevo_estado = 1

        elif minutos_restantes <= 5:
            ruta_img = "Iconos/5-minutos.ico"
            texto = "TE RESTA MENOS DE 5 Min"
            nuevo_estado = 5

        elif minutos_restantes <= 10:
            ruta_img = "Iconos/10-minutos.ico"
            texto = "TE RESTA MENOS DE 10 Min"
            nuevo_estado = 10

        elif minutos_restantes <= 30:
            ruta_img = "Iconos/30-minutos.ico"
            texto = "TE RESTA MENOS DE 30 Min"
            nuevo_estado = 30

        else:
            ruta_img = "Iconos/hacker.ico"
            texto = "GRACIAS POR SU TIEMPO"
            nuevo_estado = 999

        if self.estado_alerta_actual != nuevo_estado:
            self.estado_alerta_actual = nuevo_estado

            try:
                ruta_completa = obtener_ruta_recurso(ruta_img)
                img = Image.open(ruta_completa)
                img = img.resize((100, 100), Image.Resampling.LANCZOS)
                self.img_dinamica = ImageTk.PhotoImage(img, master=self.root)
                self.label_imagen_alerta.config(image=self.img_dinamica)
                self.label_texto_alerta.config(text=texto)

            except Exception as e:
                print(f"No se pudo cargar la imagen de alerta {ruta_img}: {e}")

# ----------------- # INFORMACION DEL DESARROLLADOR # ----------------- #

    def desarrollador(self):
        # Ocultamos la ventana del cronómetro antes de abrir la del desarrollador
        self.root.withdraw()

        ventana_dev = tk.Toplevel(self.root)
        ventana_dev.title("Información del Desarrollador")
        ventana_dev.geometry("450x560")
        ventana_dev.resizable(False, False)
        ventana_dev.config(bg="#34495e")
        ventana_dev.grab_set()

        # Si se cierra esta ventana con la "X" o el botón atrás, volvemos a mostrar el cronómetro
        def cerrar_dev():
            self.root.deiconify()
            ventana_dev.destroy()

        ventana_dev.protocol("WM_DELETE_WINDOW", cerrar_dev)

        # Cargar el icono de atrás
        self.icono_atras_dev = cargar_icono("Iconos/Volver.ico", ventana_dev)

        if self.icono_atras_dev:
            self.btn_atras_dev = tk.Button(
                ventana_dev,
                image=self.icono_atras_dev,
                bg="#34495e",
                bd=0,
                activebackground="#34495e",
                command=cerrar_dev,
            )
            self.btn_atras_dev.place(x=10, y=10)

        # Botón de ver código fuente ubicado correctamente en el lado superior derecho
        self.icono_ver_codigo = cargar_icono(
            "Iconos/Proteger_Codigo.ico", ventana_dev)

        if self.icono_ver_codigo:
            self.btn_ver_codigo = tk.Button(
                ventana_dev,
                image=self.icono_ver_codigo,
                bg="#34495e",
                bd=0,
                activebackground="#34495e",
                command=lambda: self.verificar_contrasena_codigo(ventana_dev),
            )
            self.btn_ver_codigo.place(x=395, y=10)

        label_titulo_dev = tk.Label(
            ventana_dev,
            text="Acerca del Desarrollador",
            font=("Arial", 16, "bold"),
            fg="white",
            bg="#34495e",
        )
        label_titulo_dev.pack(pady=(15, 10))

        try:
            ruta_graduado = obtener_ruta_recurso("Iconos/graduado.ico")
            imagen_pil = Image.open(ruta_graduado).resize(
                (90, 90), Image.Resampling.LANCZOS
            )
            self.foto_perfil = ImageTk.PhotoImage(
                imagen_pil, master=ventana_dev)
            label_img = tk.Label(
                ventana_dev, image=self.foto_perfil, bg="#34495e", bd=0
            )
        except Exception:
            label_img = tk.Label(
                ventana_dev,
                text="[Sin Foto]",
                font=("Arial", 9),
                bg="#2c3e50",
                fg="white",
                width=12,
                height=5,
            )
        label_img.pack(pady=5)

        label_nombre = tk.Label(
            ventana_dev,
            text="Omar Pinto",
            font=("Arial", 14, "bold"),
            fg="#ecf0f1",
            bg="#34495e",
        )
        label_nombre.pack()

        label_rol = tk.Label(
            ventana_dev,
            text="Desarrollador de Software OP",
            font=("Arial", 10, "italic"),
            fg="#bdc3c7",
            bg="#34495e",
        )
        label_rol.pack(pady=(0, 10))

        frame_detalles = tk.Frame(
            ventana_dev, bg="#2c3e50", bd=1, relief="solid")
        frame_detalles.pack(fill="x", padx=30, pady=5)

        def agregar_detalle(clave, valor):
            f = tk.Frame(frame_detalles, bg="#2c3e50")
            f.pack(fill="x", padx=10, pady=4)
            tk.Label(
                f,
                text=clave,
                font=("Arial", 10, "bold"),
                fg="#3498db",  # Corregido de #398db a #3498db
                bg="#2c3e50",
                width=10,
                anchor="w",
            ).pack(side="left")
            tk.Label(
                f,
                text=valor,
                font=("Arial", 10),
                fg="white",
                bg="#2c3e50",
                anchor="w",
            ).pack(side="left", fill="x", expand=True)

        # Datos detallados
        agregar_detalle("Correo:", "op2020pk@gmail.com")
        agregar_detalle("WhatsApp:", "+58 412-3679938")
        agregar_detalle("Ubicación:", "La Victoria, Aragua, Venezuela.")
        agregar_detalle("Perfil:", "Estudiante PNF Informática.")
        agregar_detalle("Lenguajes:", "Python")
        agregar_detalle("Editor de texto:", "VSC - Visual Studio Code")
        agregar_detalle("Tecnologías:", "Tkinter.")
        agregar_detalle("Desarrollado el:", "Miercoles 22 julio 2026")
        agregar_detalle("Version:", "1.0.0")

        self.icono_correo = cargar_icono(
            "Iconos/Correo_Electronico.ico", ventana_dev)

        btn_correo = tk.Button(
            ventana_dev,
            text=" Contactar por imeil",
            image=self.icono_correo,
            compound=tk.LEFT,
            font=("Arial", 10, "bold"),
            bg="#27ae60",
            fg="white",
            activebackground="#219653",
            activeforeground="white",
            bd=0,
            padx=10,
            pady=5,
            command=lambda: webbrowser.open("mailto:op2020pk@gmail.com"),
        )
        btn_correo.pack(pady=(10, 10))

    def verificar_contrasena_codigo(self, ventana_dev):
        password = simpledialog.askstring(
            "Seguridad",
            "Ingrese la contraseña de desarrollador:",
            show="*",
            parent=ventana_dev,
        )

        if password == "20175020":
            self.mostrar_codigo_fuente(ventana_dev)
        elif password is not None:
            messagebox.showerror(
                "Acceso Denegado",
                "PARA VER EL CODIGO FUENTE COMUNIQUESE CON EL DESARROLLADOR DEL SISTEMA, GRACIAS",
                parent=ventana_dev,
            )

    def mostrar_codigo_fuente(self, ventana_dev):
        # Ocultamos la ventana de información del desarrollador antes de abrir el código fuente
        ventana_dev.withdraw()

        ventana_codigo = tk.Toplevel(self.root)
        ventana_codigo.title("Código Fuente del Sistema")
        ventana_codigo.geometry("700x500")
        ventana_codigo.resizable(False, False)
        ventana_codigo.config(bg="#2c3e50")
        ventana_codigo.grab_set()

        # Al cerrar esta ventana, volvemos a mostrar la ventana del desarrollador
        def cerrar_codigo():
            ventana_dev.deiconify()
            ventana_codigo.destroy()

        ventana_codigo.protocol("WM_DELETE_WINDOW", cerrar_codigo)

        self.icono_atras_dev = cargar_icono(
            "Iconos/Volver.ico", ventana_codigo)

        if self.icono_atras_dev:
            self.btn_atras_dev = tk.Button(
                ventana_codigo,
                image=self.icono_atras_dev,
                bg="#2c3e50",
                bd=0,
                activebackground="#2c3e50",
                command=cerrar_codigo,
            )
            self.btn_atras_dev.place(x=10, y=10)

        self.icono_copiar = cargar_icono("Iconos/Copiar.ico", ventana_codigo)

        def copiar_codigo_portapapeles():
            try:
                ruta_script = obtener_ruta_script()
                with open(ruta_script, "r", encoding="utf-8") as archivo:
                    contenido = archivo.read()
                ventana_codigo.clipboard_clear()
                ventana_codigo.clipboard_append(contenido)
                messagebox.showinfo(
                    "Copiado",
                    "¡Código fuente copiado al portapapeles!",
                    parent=ventana_codigo,
                )
            except Exception as e:
                messagebox.showerror(
                    "Error",
                    f"No se pudo copiar el código: {e}",
                    parent=ventana_codigo,
                )

        btn_copiar = tk.Button(
            ventana_codigo,
            text=" Copiar Código",
            image=self.icono_copiar,
            compound=tk.LEFT,
            font=("Arial", 9, "bold"),
            bg="#2980b9",
            fg="white",
            bd=1,
            relief="raised",
            padx=5,
            command=copiar_codigo_portapapeles,
        )
        btn_copiar.place(x=550, y=10)

        label_titulo = tk.Label(
            ventana_codigo,
            text="Código Fuente del Sistema",
            font=("Arial", 12, "bold"),
            fg="white",
            bg="#2c3e50",
        )
        label_titulo.pack(pady=10)

        texto_codigo = scrolledtext.ScrolledText(
            ventana_codigo,
            wrap=tk.WORD,
            font=("Consolas", 10),
            bg="#1e1e1e",
            fg="#dcdcdc",
            bd=0,
        )
        texto_codigo.pack(fill=tk.BOTH, expand=True, padx=15, pady=10)

        try:
            ruta_script = obtener_ruta_script()
            with open(ruta_script, "r", encoding="utf-8") as archivo:
                contenido = archivo.read()
                texto_codigo.insert(tk.END, contenido)
        except Exception as e:
            texto_codigo.insert(
                tk.END, f"No se pudo cargar el código fuente: {e}"
            )

        texto_codigo.config(state=tk.DISABLED)

# ------------------------------------------------- #

    def regresar_a_configuracion(self):
        self.detener()
        self.root.destroy()
        if self.ventana_principal:
            self.ventana_principal.deiconify()
        else:
            root_config = tk.Tk()
            VentanaConfigurarTiempo(root_config)

    def actualizar(self):
        if self.corriendo:
            tiempo_actual = (
                self.tiempo_acumulado
                + int(self.root.tk.call("clock", "milliseconds"))
                - self.inicio_tiempo
            )

            tiempo_limite_ms = self.minutos_conectado * 60 * 1000

            if tiempo_actual >= tiempo_limite_ms:
                self.detener()
                self.tiempo_acumulado = 0
                self.label_tiempo.config(text="00:00:00.000")
                self.actualizar_imagen_tiempo(0)
                messagebox.showinfo(
                    "Tiempo Finalizado",
                    f"SU TIEMPO DE CONEXION PARA {self.nombre_usuario} SE A AGOTADO.",
                    parent=self.root,
                )
                return

            milisegundos = tiempo_actual % 1000
            segundos = (tiempo_actual // 1000) % 60
            minutos = (tiempo_actual // (1000 * 60)) % 60
            horas = tiempo_actual // (1000 * 60 * 60)

            tiempo_formateado = (
                f"{horas:02d}:{minutos:02d}:{segundos:02d}.{milisegundos:03d}"
            )
            self.label_tiempo.config(text=tiempo_formateado)

            minutos_transcurridos = tiempo_actual // (1000 * 60)
            minutos_restantes = self.minutos_conectado - minutos_transcurridos

            self.actualizar_imagen_tiempo(minutos_restantes)

            self.actualizacion_id = self.root.after(10, self.actualizar)

    def iniciar(self):
        if not self.corriendo:
            self.corriendo = True
            self.inicio_tiempo = int(
                self.root.tk.call("clock", "milliseconds"))
            self.actualizar()

    def detener(self):
        if self.corriendo:
            self.corriendo = False
            self.tiempo_acumulado += (
                int(self.root.tk.call("clock", "milliseconds"))
                - self.inicio_tiempo
            )
            if self.actualizacion_id:
                self.root.after_cancel(self.actualizacion_id)

    def reiniciar(self):
        self.corriendo = False
        self.tiempo_acumulado = 0
        if self.actualizacion_id:
            try:
                self.root.after_cancel(self.actualizacion_id)
            except Exception:
                pass
        self.label_tiempo.config(text="00:00:00.000")
        self.actualizar_imagen_tiempo(self.minutos_conectado)


if __name__ == "__main__":
    root = tk.Tk()
    app = VentanaPrincipal(root)
    root.mainloop()
