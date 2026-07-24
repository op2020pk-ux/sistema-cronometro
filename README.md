# Sistema Cronómetro OP

Este es un sistema para llevar el tiempo.

## 🔐 Menú principal

Permite iniciar la ejecución del programa mostrando una ventana principal con el título "Sistema de Cronómetro", un logotipo representativo y un botón interactivo para configurar la conexión.

![Imagen de Inicio del Sistema](Img_Sistema/Menu_Principal.png)

## Conexión

Ventana de configuración donde el usuario ingresa su nombre y define el tiempo en minutos que va a estar conectado, validando los datos antes de pasar al cronómetro.

![Imagen de Inicio del Sistema](Img_Sistema/Conexion.png)


## Cronómetro

Muestra de forma dinámica el nombre del usuario, el tiempo asignado, un cronómetro en formato de alta precisión (horas, minutos, segundos y milisegundos) y controles para iniciar, detener, reiniciar o ver la información del desarrollador. También actualiza alertas visuales e imágenes según el tiempo restante.

![Imagen de Nueva Venta](Img_Sistema/Cronometro.png)

## Desarrollador

Muestra los datos profesionales y de contacto de Omar Pinto (estudiante de PNF Informática), permitiendo además la comunicación directa por correo electrónico o el acceso mediante contraseña al código fuente del sistema.

![Imagen de Historial de Ventas](Img_Sistema/Desarrollador.png)

## Código Fuente

Ventana protegida por contraseña de seguridad que muestra el contenido completo del script principal del sistema mediante un área de texto con desplazamiento, permitiendo además copiar todo el código fuente directamente al portapapeles.

![Imagen de Stock](Img_Sistema/Codigo_Fuente.png)

## 🛠️ Tecnologías y Herramientas Implementadas

El desarrollo de este sistema se fundamenta en un ecosistema robusto de tecnologías para el uso inmediato del escritorio para garantizar escalabilidad y rendimiento:

* **Entorno y Edición:**
  * **Python** para la gestión de servicios.
  * **Tkinter** para la interfaz gráfica.
  * **Visual Studio Code** como entorno de desarrollo integrado.

* **Librerías Implementadas:**
  ```python
  import tkinter as tk
  from tkinter import messagebox, simpledialog, scrolledtext
  import webbrowser
  from PIL import Image, ImageTk 
  import os
  import sys

---
* SISTEMA 100% OPERATIVO Y GRATUITO.
* Facil de usar e instalar.
* Version 1.0.2

* Desarrollado por: Omar Pinto*
* Año: 2026*
