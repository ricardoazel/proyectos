import tkinter as tk
from tkinter import ttk, scrolledtext
from PIL import Image, ImageTk
import os
import sys

class EventoGraficacion:
    def __init__(self, fecha, titulo, descripcion, imagen_path=""):
        self.fecha = fecha
        self.titulo = titulo
        self.descripcion = descripcion
        self.imagen_path = imagen_path

class AplicacionLineaTiempo:
    def __init__(self, root):
        self.root = root
        self.root.title("Evolución de la Graficación por Computadora")
        self.root.geometry("1200x800")
        self.root.configure(bg="#2c3e50")
        
        # Configurar estilo
        self.style = ttk.Style()
        self.style.theme_use('clam')
        self.style.configure('TFrame', background='#2c3e50')
        self.style.configure('TLabel', background='#2c3e50', foreground='white')
        self.style.configure('TButton', background='#3498db', foreground='white')
        self.style.configure('Title.TLabel', font=('Arial', 16, 'bold'))
        self.style.configure('Event.TLabel', font=('Arial', 12, 'bold'))
        
        # Crear widgets
        self.crear_widgets()
        
        # Cargar eventos
        self.eventos = self.cargar_eventos()
        
        # Mostrar primer evento
        self.mostrar_evento(0)
    
    def crear_widgets(self):
        # Frame principal
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Configurar grid
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        main_frame.rowconfigure(1, weight=1)
        
        # Título
        title_label = ttk.Label(main_frame, text="Evolución de la Graficación por Computadora", style='Title.TLabel')
        title_label.grid(row=0, column=0, columnspan=2, pady=(0, 20))
        
        # Lista de eventos
        event_list_frame = ttk.Frame(main_frame)
        event_list_frame.grid(row=1, column=0, sticky=(tk.N, tk.S, tk.W), padx=(0, 10))
        
        self.event_listbox = tk.Listbox(event_list_frame, width=30, height=20, bg="#34495e", fg="white", 
                                       selectbackground="#3498db", font=('Arial', 10))
        self.event_listbox.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
        scrollbar = ttk.Scrollbar(event_list_frame, orient=tk.VERTICAL, command=self.event_listbox.yview)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.event_listbox.config(yscrollcommand=scrollbar.set)
        
        self.event_listbox.bind('<<ListboxSelect>>', self.on_event_select)
        
        # Frame de detalles del evento
        detail_frame = ttk.Frame(main_frame)
        detail_frame.grid(row=1, column=1, sticky=(tk.N, tk.S, tk.E, tk.W), padx=(10, 0))
        detail_frame.columnconfigure(0, weight=1)
        detail_frame.rowconfigure(1, weight=1)
        
        # Fecha y título
        self.fecha_label = ttk.Label(detail_frame, text="", style='Event.TLabel')
        self.fecha_label.grid(row=0, column=0, sticky=tk.W, pady=(0, 5))
        
        self.titulo_label = ttk.Label(detail_frame, text="", style='Title.TLabel')
        self.titulo_label.grid(row=1, column=0, sticky=tk.W, pady=(0, 10))
        
        # Imagen
        self.imagen_label = ttk.Label(detail_frame, text="[Imagen no disponible]", background='#34495e', 
                                     foreground='white', anchor=tk.CENTER)
        self.imagen_label.grid(row=2, column=0, sticky=(tk.W, tk.E), pady=(0, 10))
        
        # Descripción
        desc_frame = ttk.Frame(detail_frame)
        desc_frame.grid(row=3, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        desc_frame.columnconfigure(0, weight=1)
        desc_frame.rowconfigure(0, weight=1)
        
        self.desc_text = scrolledtext.ScrolledText(desc_frame, wrap=tk.WORD, width=50, height=10, 
                                                  bg="#34495e", fg="white", font=('Arial', 10))
        self.desc_text.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        self.desc_text.config(state=tk.DISABLED)
        
        # Frame de fuentes
        sources_frame = ttk.Frame(main_frame)
        sources_frame.grid(row=2, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(20, 0))
        
        sources_label = ttk.Label(sources_frame, text="Fuentes Utilizadas:", style='Event.TLabel')
        sources_label.grid(row=0, column=0, sticky=tk.W, pady=(0, 10))
        
        self.sources_text = scrolledtext.ScrolledText(sources_frame, wrap=tk.WORD, width=100, height=6, 
                                                     bg="#34495e", fg="white", font=('Arial', 10))
        self.sources_text.grid(row=1, column=0, sticky=(tk.W, tk.E))
        self.sources_text.config(state=tk.DISABLED)
        
        # Cargar fuentes
        self.cargar_fuentes()
    
    def cargar_eventos(self):
        eventos = [
            EventoGraficacion("1943-1946", "ENIAC (EE.UU.)", 
                             "Primera computadora electrónica de propósito general, utilizada para cálculos numéricos militares y científicos.",
                             os.path.join("img", "primera_computadora.jpg")),
            
            EventoGraficacion("1949", "Whirlwind (MIT)", 
                             "Primer computador en mostrar imágenes en una pantalla CRT, usado para simulaciones de radar.",
                             os.path.join("img", "Whirlwind-pocitac-1.jpg")),
            
            EventoGraficacion("1951", "UNIVAC I", 
                             "Una de las primeras computadoras comerciales; aunque orientada a cálculos, abrió la puerta a aplicaciones gráficas posteriores.",
                             os.path.join("img", "250px-UnivacII.jpg")),
            
            EventoGraficacion("1958", "Tennis for Two", 
                             "William Higinbotham crea Tennis for Two, uno de los primeros videojuegos experimentales con osciloscopio.",
                             os.path.join("img", "268.jpg")),
            
            EventoGraficacion("1963", "Sketchpad (Ivan Sutherland)", 
                             "Primer programa de diseño asistido por computadora (CAD), con lápiz óptico. Marca el inicio de los gráficos interactivos.",
                             os.path.join("img", "_105829113_1-1.jpg")),
            
            EventoGraficacion("1968", "The Mother of All Demos", 
                             "Douglas Engelbart muestra ventanas, gráficos, hipertexto y ratón en una demostración revolucionaria.",
                             os.path.join("img", "hero-image.fill.size_1248x702.v1623374381.jpg")),
            
            EventoGraficacion("1971", "Modelo de sombreado Gouraud", 
                             "Mejora el realismo interpolando colores entre vértices.",
                             os.path.join("img", "Gouraudshading00.jpg")),
            
            EventoGraficacion("1975", "Modelo Phong", 
                             "Introduce reflejos especulares, paso crucial hacia el fotorrealismo.",
                             os.path.join("img", "09_lighting6.jpg")),
            
            EventoGraficacion("1975", "Tetera de Utah (Martin Newell)", 
                             "Modelo de referencia en la investigación de gráficos.",
                             os.path.join("img", "image-asset.jpg")),
            
            EventoGraficacion("1977", "Star Wars", 
                             "Primeras películas con CGI: 'Star Wars' (1977) usa gráficos por computadora para efectos visuales.",
                             os.path.join("img", "25-de-mayo-1977-Se-estrena-la-primer-película-de-Star-Wars-personajes-principales.jpg")),
            
            EventoGraficacion("1980", "Ray Tracing (Whitted)", 
                             "Simula reflexión y refracción.",
                             os.path.join("img", "ray-tracing-image-1.jpg")),
            
            EventoGraficacion("1982", "Película Tron", 
                             "Pionera en uso extensivo de gráficos 3D.",
                             os.path.join("img", "19028526.jpg")),
            
            EventoGraficacion("1984", "Radiosity", 
                             "Iluminación más realista en escenas complejas.",
                             os.path.join("img", "Radiosity_Comparison.jpg")),
            
            EventoGraficacion("1986", "Ecuación del renderizado (Kajiya)", 
                             "Base del renderizado físicamente correcto.",
                             os.path.join("img", "kajiya-400x214.jpg")),
            
            EventoGraficacion("1988", "RenderMan (Pixar)", 
                             "Estándar en la industria del cine.",
                             os.path.join("img", "719px-Pixar_Renderman_(2020,_Onward).jpg")),
            
            EventoGraficacion("1992", "OpenGL 1.0", 
                             "API estándar para gráficos portables.",
                             os.path.join("img", "screenshot1.jpg")),
            
            EventoGraficacion("1993", "Videojuego Doom", 
                             "Revoluciona la industria con 3D en tiempo real.",
                             os.path.join("img", "TQ5DQ53P25DSVK7IHSFWXDRSKQ.jpg")),
            
            EventoGraficacion("1995", "Toy Story", 
                             "Primer largometraje 100% animado por computadora.",
                             os.path.join("img", "s-l500.jpg")),
            
            EventoGraficacion("1996", "Direct3D", 
                             "Se consolida en entornos Windows.",
                             os.path.join("img", "TH800_9784297123659.jpg")),
            
            EventoGraficacion("1999-2000", "GPUs programables", 
                             "GeForce 256 y shaders en DirectX 8: el hardware acelera la transición al 3D avanzado.",
                             os.path.join("img", "eVNvSaNFRfAhd-728x410.jpg")),
            
            EventoGraficacion("2001", "Shrek", 
                             "Gana el primer Óscar a mejor película animada.",
                             os.path.join("img", "shrek-still-2.jpg")),
            
            EventoGraficacion("2006", "GPU Computing", 
                             "Las GPUs se usan no solo para gráficos sino para cómputo masivo.",
                             os.path.join("img", "61THkXaHMbL.jpg")),
            
            EventoGraficacion("2008", "Iron Man", 
                             "Efectos visuales hiperrealistas con CGI y captura de movimiento.",
                             os.path.join("img", "iron_man_awesome.jpg")),
            
            EventoGraficacion("2010", "Expansión de 3D en videojuegos y cine", 
                             "Auge de motores como Unity y Unreal Engine.",
                             os.path.join("img", "los_motores_propios_de_videojuegos_estxn_en_crisis_por_el_auge_de_unreal_engine_version1729561110821.png_278508242.jpg")),
            
            EventoGraficacion("2011", "WebGL 1.0", 
                             "Gráficos 3D en navegadores.",
                             os.path.join("img", "f8d4342d2303ce07bf23f80df20403ad.jpg")),
            
            EventoGraficacion("2013-2016", "PBR (Physically Based Rendering)", 
                             "Se vuelve estándar en motores gráficos.",
                             os.path.join("img", "le-pbr-la-revolution-silencieuse-mais-bien-visible-ME3050382331_1__w830.jpg")),
            
            EventoGraficacion("2016", "Vulkan", 
                             "API de bajo nivel de alto rendimiento.",
                             os.path.join("img", "vulkansc-news-ecosystem-jul24.jpg")),
            
            EventoGraficacion("2018-2020", "Ray Tracing en tiempo real", 
                             "GPUs RTX y DXR lo hacen posible en videojuegos.",
                             os.path.join("img", "Que-es-el-Ray-Tracing-o-trazado-de-rayos-y-como-funciona-como-activar-ray-tracing-1024x576.jpg")),
            
            EventoGraficacion("2020", "NeRF (Neural Radiance Fields)", 
                             "Representación de escenas 3D a partir de fotografías usando IA.",
                             os.path.join("img", "neural-radiance-fields-sampling.jpg")),
            
            EventoGraficacion("2023", "WebGPU", 
                             "API moderna para gráficos y cómputo en navegadores.",
                             os.path.join("img", "webgpu01.jpg")),
            
            EventoGraficacion("2023", "3D Gaussian Splatting", 
                             "Técnica de representación neural rápida y eficiente.",
                             os.path.join("img", "vk-gaussian-splatting-user-interface-screenshot.jpg")),
            
            EventoGraficacion("Actualidad", "Convergencia entre gráficos e IA", 
                             "Generación de escenas, materiales y animación a partir de redes neuronales.",
                             os.path.join("img", "nvidia-dlss-4-novedades-rendimiento.jpg"))
        ]
        
        # Agregar eventos a la lista
        for evento in eventos:
            self.event_listbox.insert(tk.END, f"{evento.fecha}: {evento.titulo}")
        
        return eventos
    
    def cargar_fuentes(self):
        fuentes = [
            "Timetoast: Historia y evolución de la graficación por computadora",
            "Blogspot: Graficación por computadora – línea del tiempo",
            "Literatura académica (Whitted, Kajiya, Disney, etc.)",
            "Wikipedia y Khronos Group (OpenGL, Vulkan, WebGL, WebGPU)",
            "Microsoft DirectX Blog, NVIDIA, Intel (GPU y APIs modernas)",
            "Computer History Museum",
            "Pixar Animation Studios Archives",
            "MIT Archives",
            "Stanford Research Institute",
            "SIGGRAPH Proceedings",
            "ACM Transactions on Graphics",
            "Industrial Light & Magic Technical Papers"
        ]
        
        self.sources_text.config(state=tk.NORMAL)
        self.sources_text.delete(1.0, tk.END)
        
        for fuente in fuentes:
            self.sources_text.insert(tk.END, f"• {fuente}\n")
        
        self.sources_text.config(state=tk.DISABLED)
    
    def on_event_select(self, event):
        if not self.event_listbox.curselection():
            return
        
        index = self.event_listbox.curselection()[0]
        self.mostrar_evento(index)
    
    def mostrar_evento(self, index):
        evento = self.eventos[index]
        
        # Actualizar fecha y título
        self.fecha_label.config(text=evento.fecha)
        self.titulo_label.config(text=evento.titulo)
        
        # Actualizar descripción
        self.desc_text.config(state=tk.NORMAL)
        self.desc_text.delete(1.0, tk.END)
        self.desc_text.insert(tk.END, evento.descripcion)
        self.desc_text.config(state=tk.DISABLED)
        
        # Manejar rutas de imágenes para desarrollo y ejecutable
        try:
            if evento.imagen_path:
                # Obtener la ruta correcta dependiendo del modo
                if getattr(sys, 'frozen', False):
                    # Modo ejecutable
                    base_path = sys._MEIPASS
                else:
                    # Modo desarrollo
                    base_path = os.path.dirname(os.path.abspath(__file__))
                
                image_full_path = os.path.join(base_path, evento.imagen_path)
                
                if os.path.exists(image_full_path):
                    image = Image.open(image_full_path)
                    image = image.resize((400, 250), Image.Resampling.LANCZOS)
                    photo = ImageTk.PhotoImage(image)
                    self.imagen_label.config(image=photo, text="")
                    self.imagen_label.image = photo
                else:
                    self.imagen_label.config(image="", text="[Imagen no disponible]")
            else:
                self.imagen_label.config(image="", text="[Imagen no disponible]")
        except Exception as e:
            self.imagen_label.config(image="", text=f"[Error cargando imagen: {str(e)}]")

def main():
    root = tk.Tk()
    app = AplicacionLineaTiempo(root)
    root.mainloop()

if __name__ == "__main__":
    main()