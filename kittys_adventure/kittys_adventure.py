import pygame
import sys
import os
import random
pygame.mixer.init()
pygame.init()

pygame.mixer.music.load("assets/brownie_music.mp3") 
pygame.mixer.music.set_volume(0.2)  # Volumen entre 0.0 y 1.0
pygame.mixer.music.play(-1)  # -1 significa que se repite para siempre


# ----------------- CONFIGURACIÓN GLOBAL -----------------
ANCHO, ALTO = 1302, 768 #800,600
TAM_CELDA = 60 #40
FPS = 8 

# ---------- CONFIGURACIÓN DEL MENÚ (Nuevo) ----------
# CORREGIDOS ERRORES DE SINTAXIS (U+00A0)
WINDOW_WIDTH = 1302 # Ancho del menú
WINDOW_HEIGHT = 768 # Alto del menú
MENU_FPS = 60 # Tasa de frames para el menú
BACKGROUND_IMAGE_PATH = "assets/1_1.png"
# ----------------------------------------------------

# La pantalla se redimensionará en el mainloop según estemos en juego o en menú.
pantalla = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT)) 
pygame.display.set_caption("Kitty's Adventure")
clock = pygame.time.Clock()

# ----------------- DEFINICIÓN DE COLORES -----------------
NEGRO = (0, 0, 0)
BLANCO = (255, 255, 255) 
CELESTE = (173, 216, 230)
AZUL = (50, 150, 255)
VERDE = (50, 200, 50)
ROJO = (200, 50, 50)
NEON_GREEN = (0, 255, 180)
NEON_BLUE = (120, 145, 255)
NEON_PINK = (255, 105, 180)
WHITE = BLANCO 
# -----------------------------------------------------------------------------

# Fuentes
fuente = pygame.font.SysFont("Arial", 24)
fuente_menu = pygame.font.SysFont("Arial", 36)
font_mid = pygame.font.SysFont("couriernew", 32, bold=True)
font_small = pygame.font.SysFont("couriernew", 20, bold=True)

# Directorio imágenes
BASE_DIR = os.path.dirname(__file__)
IMG_DIR = os.path.join(BASE_DIR, "assets")

# Personajes y niveles disponibles
personajes = ["player.png", "keroppi.png", "kuromi.png"] 

# Declaración de 'mapa' y 'FILAS'/'COLUMNAS' como globales
# Necesarias para la clase Enemigo, que puede ser instanciada antes de 'jugar()'
mapa = None 
FILAS = 0
COLUMNAS = 0

niveles = {
    "Nivel 1": { #laberinto central
        "mapa": [
            [1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1],
            [1,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,1],
            [1,0,1,1,0,1,1,0,1,0,1,0,1,0,1,1,0,1,1,0,1],
            [1,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,1],
            [1,0,1,0,1,0,1,0,1,1,1,1,1,0,1,0,1,0,1,0,1],
            [1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1],
            [1,0,1,1,0,1,1,0,1,0,1,0,1,0,1,1,0,1,1,0,1],
            [1,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,1],
            [1,0,1,0,1,0,1,0,1,1,1,1,1,0,1,0,1,0,1,0,1],
            [1,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,1],
            [1,0,1,1,0,1,1,0,1,0,1,0,1,0,1,1,0,1,1,0,1],
            [1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1],
            [1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1]
        ],
        "inicio": (1, 1),
        "enemigos_config": [
            {"x": 15, "y": 5, "tipo": "erratico"},
            {"x": 10, "y": 3, "tipo": "murcielago"},
            {"x": 5, "y": 7, "tipo": "centinela"}
        ]
    },
    "Nivel 2": {
        "mapa": [ #pasillos horizontales
            [1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1],
            [1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1],
            [1,1,1,0,1,1,1,0,1,1,1,0,1,1,1,0,1,1,1,0,1],
            [1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1],
            [1,0,1,1,1,0,1,1,1,0,1,1,1,0,1,1,1,0,1,1,1],
            [1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1],
            [1,1,1,0,1,1,1,0,1,1,1,0,1,1,1,0,1,1,1,0,1],
            [1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1],
            [1,0,1,1,1,0,1,1,1,0,1,1,1,0,1,1,1,0,1,1,1],
            [1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1],
            [1,1,1,0,1,1,1,0,1,1,1,0,1,1,1,0,1,1,1,0,1],
            [1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1],
            [1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1]
        ],
        "inicio": (1, 1),
        "enemigos_config": [
            {"x": 18, "y": 1, "tipo": "erratico"},
            {"x": 2, "y": 3, "tipo": "murcielago"}
        ]
    },
    "Nivel 3": {
        "mapa": [ #arreas abiertas
            [1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1],
            [1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1],
            [1,0,1,1,1,0,0,0,1,1,1,0,0,0,1,1,1,0,0,0,1],
            [1,0,0,0,0,0,1,0,0,0,0,0,1,0,0,0,0,0,1,0,1],
            [1,0,1,0,1,0,0,0,1,0,1,0,0,0,1,0,1,0,0,0,1],
            [1,0,0,0,0,0,1,0,0,0,0,0,1,0,0,0,0,0,1,0,1],
            [1,0,1,1,1,0,0,0,1,1,1,0,0,0,1,1,1,0,0,0,1],
            [1,0,0,0,0,0,1,0,0,0,0,0,1,0,0,0,0,0,1,0,1],
            [1,0,1,0,1,0,0,0,1,0,1,0,0,0,1,0,1,0,0,0,1],
            [1,0,0,0,0,0,1,0,0,0,0,0,1,0,0,0,0,0,1,0,1],
            [1,0,1,1,1,0,0,0,1,1,1,0,0,0,1,1,1,0,0,0,1],
            [1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1],
            [1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1]
        ],
        "inicio": (1, 1),
        "enemigos_config": [
            {"x": 18, "y": 1, "tipo": "murcielago"},
            {"x": 10, "y": 11, "tipo": "centinela"},
            {"x": 3, "y": 5, "tipo": "erratico"},
            {"x": 16, "y": 13, "tipo": "erratico"},
            {"x": 1, "y": 9, "tipo": "centinela"}
        ]
    },
    "Nivel 4": {
        "mapa": [ #laberinto zigzag
            [1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1],
            [1,0,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,1],
            [1,0,1,1,1,1,1,1,0,1,0,1,1,1,1,1,1,1,1,0,1],
            [1,0,0,0,0,0,0,1,0,1,0,1,0,0,0,0,0,0,1,0,1],
            [1,1,1,1,1,1,0,1,0,1,0,1,0,1,1,1,1,0,1,0,1],
            [1,0,0,0,0,0,0,1,0,1,0,1,0,0,0,0,1,0,1,0,1],
            [1,0,1,1,1,1,0,1,0,1,0,1,1,1,1,0,1,0,1,0,1],
            [1,0,0,0,0,0,0,1,0,1,0,0,0,0,1,0,1,0,0,0,1],
            [1,1,1,1,1,1,0,1,0,1,1,1,1,0,1,0,1,1,1,0,1],
            [1,0,0,0,0,0,0,1,0,0,0,0,1,0,1,0,0,0,0,0,1],
            [1,0,1,1,1,1,0,1,1,1,1,0,1,0,1,1,1,1,1,0,1],
            [1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1],
            [1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1]
        ],
        "inicio": (1, 1), # Esquina superior izquierda
        "enemigos_config": [
            {"x": 10, "y": 5, "tipo": "erratico"},    
            {"x": 1, "y": 7, "tipo": "centinela"},    
            {"x": 18, "y": 3, "tipo": "murcielago"},
            {"x": 18, "y": 9, "tipo": "centinela"}    
        ]
    }
}
personaje_seleccionado = personajes[0]
nivel_seleccionado = "Nivel 1"

# --- Funciones de Utilidad ---

def dibujar_boton_antiguo(texto, x, y, ancho, alto, color, color_hover, accion=None):
    raton = pygame.mouse.get_pos()
    click = pygame.mouse.get_pressed()
    if x+ancho > raton[0] > x and y+alto > raton[1] > y:
        pygame.draw.rect(pantalla, color_hover, (x, y, ancho, alto))
        if click[0] == 1 and accion is not None:
            pygame.time.delay(200)
            accion()
    else:
        pygame.draw.rect(pantalla, color, (x, y, ancho, alto))
    texto_superficie = fuente_menu.render(texto, True, BLANCO)
    texto_rect = texto_superficie.get_rect(center=(x+ancho/2, y+alto/2))
    pantalla.blit(texto_superficie, texto_rect)

def seleccionar_nivel(n):
    global nivel_seleccionado
    nivel_seleccionado = n
    menu_principal()

def salir():
    pygame.quit()
    sys.exit()

# ----------------- MENÚ PERSONAJES -----------------
def menu_personajes():
    global personaje_seleccionado
    pygame.mouse.set_visible(True)
    
    # Redimensionar la pantalla a las dimensiones del juego para el menú de selección
    global pantalla
    pantalla = pygame.display.set_mode((ANCHO, ALTO)) 
    
    seleccionando = True
    while seleccionando:
        pantalla.blit(pygame.image.load(os.path.join(IMG_DIR, "menu.png")), (0, 0))
        texto = fuente_menu.render("Elige tu personaje", True, NEGRO)
        center = (ANCHO - texto.get_width()) // 2
        pantalla.blit(texto, (center, 50))

        num_personajes = len(personajes)
        x_step = 120 
        x_total_width = num_personajes * 100 + (num_personajes - 1) * (x_step - 100)
        x_inicio = (ANCHO - x_total_width) // 2 + 50 

        for i, personaje in enumerate(personajes):
            x = int(x_inicio + i * x_step)
            y = 250

            try:
                # CORRECCIÓN: Uso de convert_alpha() para mostrar transparencia en el menú
                img_cargada = pygame.image.load(os.path.join(IMG_DIR, personaje))
                img_con_alpha = img_cargada.convert_alpha()
                img = pygame.transform.scale(img_con_alpha, (100, 100))
                
                rect = img.get_rect(center=(x, y))
                pantalla.blit(img, rect)
                
                raton = pygame.mouse.get_pos()
                click = pygame.mouse.get_pressed()
                
                if personaje == personaje_seleccionado:
                    pygame.draw.rect(pantalla, NEON_PINK, rect, 3) 

                if rect.collidepoint(raton):
                    pygame.draw.rect(pantalla, VERDE, rect, 3)
                    if click[0] == 1:
                        personaje_seleccionado = personaje
                        seleccionando = False
            except Exception as e:
                # Fallback y manejo de errores
                temp_surface = pygame.Surface((100, 100))
                temp_surface.fill(ROJO if personaje == personaje_seleccionado else AZUL)
                temp_rect = temp_surface.get_rect(center=(x, y))
                pantalla.blit(temp_surface, temp_rect)
                texto_fallback = fuente.render(personaje.split('.')[0], True, BLANCO)
                texto_fallback_rect = texto_fallback.get_rect(center=(x, y))
                pantalla.blit(texto_fallback, texto_fallback_rect)

        dibujar_boton_antiguo("Volver", center, 500, 200, 60, ROJO, VERDE, menu_principal)
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                salir()
        pygame.display.update()

# ----------------- MENÚ NIVELES -----------------
def menu_niveles():
    global nivel_seleccionado
    pygame.mouse.set_visible(True)
    
    global pantalla
    pantalla = pygame.display.set_mode((ANCHO, ALTO))
    
    seleccionando = True
    while seleccionando:
        pantalla.blit(pygame.image.load(os.path.join(IMG_DIR, "menu.png")), (0, 0))
        texto = fuente_menu.render("Elige el nivel", True, NEGRO)
        center = (ANCHO - texto.get_width()) // 2
        pantalla.blit(texto, (center, 50))
        y = 200
        
        for nombre in niveles.keys():
            dibujar_boton_antiguo(nombre, center, y, 200, 60, AZUL, VERDE, lambda n=nombre: seleccionar_nivel(n))
            y += 100

        dibujar_boton_antiguo("Volver", center, 600, 200, 60, ROJO, VERDE, menu_principal)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                salir()
        pygame.display.update()


# ----------------- FUNCIÓN PRINCIPAL DEL MENÚ -----------------

# Cargar assets del menú
try:
    # Asegurarse de que convert() se usa solo si no hay transparencia
    bg_img = pygame.image.load(BACKGROUND_IMAGE_PATH).convert()
    bg_img = pygame.transform.smoothscale(bg_img, (WINDOW_WIDTH, WINDOW_HEIGHT))
except Exception as e:
    print(f"ERROR: No se pudo cargar la imagen de fondo: {BACKGROUND_IMAGE_PATH}. {e}")
    # Fallback: crea una superficie negra si la imagen falla
    bg_img = pygame.Surface((WINDOW_WIDTH, WINDOW_HEIGHT)); bg_img.fill(NEGRO) 

# Cursor
cursor_surf = pygame.Surface((30, 30), pygame.SRCALPHA)
pygame.draw.polygon(cursor_surf, (0, 0, 0, 100), [(2, 2), (2, 28), (26, 15)])  # sombra (transparente)
pygame.draw.polygon(cursor_surf, (255, 255, 255), [(4, 4), (4, 26), (24, 15)])

def draw_menu_button(surface, rect, text, color, hover=False):
    radius = 12
    # Dibujo del botón
    if hover:
        pygame.draw.rect(surface, (color[0]//2, color[1]//2, color[2]//2), rect, border_radius=radius)
        pygame.draw.rect(surface, color, rect, 6, border_radius=radius) 
    else:
        pygame.draw.rect(surface, color, rect, border_radius=radius)
    
    pygame.draw.rect(surface, (0, 0, 0), rect, 3, border_radius=radius)
    
    # Texto
    txt = font_mid.render(text, True, WHITE) 
    txt_rect = txt.get_rect(center=rect.center)
    surface.blit(txt, txt_rect)

def menu_principal():
    global pantalla
    pygame.mouse.set_visible(False)
    # Redimensionar la pantalla a las dimensiones del menú
    pantalla = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT)) 

    # Coordenadas exactas de los botones 
    start_rect = pygame.Rect(190, 460, 150, 60)
    menu_rect = pygame.Rect(360, 460, 150, 60)
    signin_rect = pygame.Rect(530, 460, 150, 60)

    mouse_pressed = False
    
    while True:
        clock.tick(MENU_FPS)
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                salir()
            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                mouse_pressed = True
            elif event.type == pygame.MOUSEBUTTONUP and event.button == 1:
                mx, my = pygame.mouse.get_pos()
                if start_rect.collidepoint(mx, my):
                    jugar() 
                elif menu_rect.collidepoint(mx, my):
                    menu_niveles() 
                elif signin_rect.collidepoint(mx, my):
                    menu_personajes()

                mouse_pressed = False

        pantalla.blit(bg_img, (0, 0))

        mx, my = pygame.mouse.get_pos()

        # Hover
        hover_start = start_rect.collidepoint(mx, my)
        hover_menu = menu_rect.collidepoint(mx, my)
        hover_signin = signin_rect.collidepoint(mx, my)

        # Dibujar botones
        draw_menu_button(pantalla, start_rect, "START", NEON_GREEN, hover_start)
        draw_menu_button(pantalla, menu_rect, "LEVELS", NEON_BLUE, hover_menu) 
        draw_menu_button(pantalla, signin_rect, "PLAYER", NEON_PINK, hover_signin) 

        # Texto inferior
        caption = font_small.render("© 2025 - Universidad De Colima", True, WHITE)
        caption_rect = caption.get_rect(center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT - 60))
        pantalla.blit(caption, caption_rect)

        # Cursor
        pantalla.blit(cursor_surf, (mx - 6, my - 6))

        pygame.display.flip()

# ----------------- JUEGO -----------------
def generar_pos_valida(mapa, FILAS, COLUMNAS, exclusion_coords=None):
    if exclusion_coords is None:
        exclusion_coords = []
    while True:
        x, y = random.randint(1, COLUMNAS-2), random.randint(1, FILAS-2)
        if mapa[y][x] == 0 and (x,y) not in exclusion_coords:
            return (x, y)

class Enemigo:
    def __init__(self, x, y, tipo):
        self.x, self.y, self.tipo = x, y, tipo
        self.dx, self.dy = random.choice([(1,0),(-1,0),(0,1),(0,-1)])
        self.estado = "normal"
        self.tiempo_congelado = 0
        self.cooldown = 0
    
    def mover(self, jx, jy):
        # Usamos las variables globales mapa, FILAS y COLUMNAS
        global mapa, FILAS, COLUMNAS 
        
        if self.estado == "congelado":
            self.tiempo_congelado -= 1
            if self.tiempo_congelado <= 0:
                self.estado = "normal"
            return
        
        # El movimiento solo ocurre si hay un mapa cargado 
        if mapa is None: return 
        
        if self.tipo == "erratico":
            nx, ny = self.x+self.dx, self.y+self.dy
            # Verificación de límites usando FILAS y COLUMNAS
            if 0 <= ny < FILAS and 0 <= nx < COLUMNAS and mapa[ny][nx] == 0: 
                self.x, self.y = nx, ny
            else: self.dx, self.dy = random.choice([(1,0),(-1,0),(0,1),(0,-1)])
        
        elif self.tipo == "murcielago":
            if self.cooldown > 0: self.cooldown -= 1; return
            self.cooldown = 2
            
            # Movimiento hacia el jugador 
            if self.x < jx and self.x + 1 < COLUMNAS and mapa[self.y][self.x+1] == 0: self.x += 1
            elif self.x > jx and self.x - 1 >= 0 and mapa[self.y][self.x-1] == 0: self.x -= 1
            else: 
                if self.y < jy and self.y + 1 < FILAS and mapa[self.y+1][self.x] == 0: self.y += 1
                elif self.y > jy and self.y - 1 >= 0 and mapa[self.y-1][self.x] == 0: self.y -= 1
            
        elif self.tipo == "centinela":
            nx, ny = self.x+self.dx, self.y
            # Verificación de límites
            if 0 <= ny < FILAS and 0 <= nx < COLUMNAS and mapa[ny][nx] == 0: 
                self.x = nx
            else: self.dx *= -1 

    def congelar(self):
        if self.estado != "congelado":
             self.estado = "congelado"; self.tiempo_congelado = 20
             
    def get_img(self, frozen_enemy_img, enemy_erratico_img, enemy_bat_img, enemy_guard_img):
        if self.estado == "congelado": return frozen_enemy_img
        return {"erratico": enemy_erratico_img, 
                "murcielago": enemy_bat_img, 
                "centinela": enemy_guard_img}[self.tipo]
             
def jugar():
    global pantalla
    # Redimensionar la pantalla a las dimensiones del juego
    pantalla = pygame.display.set_mode((ANCHO, ALTO)) 
    
    print(f"▶ Iniciando juego con {personaje_seleccionado} en {nivel_seleccionado}")
    
    nivel_data = niveles[nivel_seleccionado]
    
    # Declarar como global antes de asignación 
    global mapa, FILAS, COLUMNAS
    mapa = nivel_data["mapa"]
    inicio_x, inicio_y = nivel_data["inicio"]
    enemigos_config = nivel_data["enemigos_config"]

    FILAS, COLUMNAS = len(mapa), len(mapa[0])

    # Cargar imágenes
    def escalar(img): return pygame.transform.scale(img, (TAM_CELDA, TAM_CELDA))
    
    try:
        # CORRECCIÓN PRINCIPAL: Usar convert_alpha() para el jugador
        img_cargada = pygame.image.load(os.path.join(IMG_DIR, personaje_seleccionado))
        img_con_alpha = img_cargada.convert_alpha() 
        player_img = escalar(img_con_alpha)
        
    except Exception as e:
        print(f"Advertencia: No se pudo cargar '{personaje_seleccionado}' con transparencia: {e}. Usando un cuadrado verde.")
        player_img = pygame.Surface((TAM_CELDA, TAM_CELDA)); player_img.fill(VERDE)

    # Carga de imágenes esenciales
    try: 
        # CORRECCIÓN: Usar convert() para fondos y convert_alpha() para elementos con transparencia
        wall_img = escalar(pygame.image.load(os.path.join(IMG_DIR, "wall.png")).convert())
        floor_img = escalar(pygame.image.load(os.path.join(IMG_DIR, "floor.png")).convert())
        # Elementos con transparencia:
        star_img = pygame.transform.scale(pygame.image.load(os.path.join(IMG_DIR, "star.png")).convert_alpha(), (TAM_CELDA-8, TAM_CELDA-8))
        door_img = escalar(pygame.image.load(os.path.join(IMG_DIR, "door.png")).convert_alpha())
        enemy_erratico_img = escalar(pygame.image.load(os.path.join(IMG_DIR, "enemy_erratico.png")).convert_alpha())
        enemy_bat_img = escalar(pygame.image.load(os.path.join(IMG_DIR, "enemy_bat.png")).convert_alpha())
        enemy_guard_img = escalar(pygame.image.load(os.path.join(IMG_DIR, "enemy_guard.png")).convert_alpha())
        frozen_enemy_img = escalar(pygame.image.load(os.path.join(IMG_DIR, "frozen_enemy.png")).convert_alpha())
        copo_img = pygame.transform.scale(pygame.image.load(os.path.join(IMG_DIR, "copo_nieve.png")).convert_alpha(), (TAM_CELDA-20, TAM_CELDA-20))

        # CARGA DE IMAGEN DE GAME OVER 
        gameover_img_raw = pygame.image.load(os.path.join("assets/gameover.png")).convert()
        gameover_img = pygame.transform.scale(gameover_img_raw, (ANCHO, ALTO))
        # CARGA DE IMAGEN DE VICTORIA
        victory_img_raw = pygame.image.load(os.path.join("assets/victory.png")).convert() 
        victory_img = pygame.transform.scale(victory_img_raw, (ANCHO, ALTO))

    except Exception as e:
        print(f"ERROR CRÍTICO: No se pudo cargar una imagen esencial del juego o 'gameover.png'/'victory.jpg': {e}")
        # Establece gameover_img a None para que el fallback se active si es necesario
        gameover_img = None
        victory_img = None

    # Estado del juego
    jugador_x, jugador_y = inicio_x, inicio_y 
    vidas = 3
    
    objetos = []
    for _ in range(5):
        objetos.append(generar_pos_valida(mapa, FILAS, COLUMNAS, [(jugador_x, jugador_y)] + objetos))

    objetos_recogidos = 0
    puerta = None
    tiene_bola = False
    bola_nieve = generar_pos_valida(mapa, FILAS, COLUMNAS, [(jugador_x, jugador_y)] + objetos)
    proyectiles = []
    dir_jugador = (0, 1)

    enemigos = [Enemigo(e["x"], e["y"], e["tipo"]) for e in enemigos_config]

    def dibujar():
        pantalla.fill(NEGRO)
        for f in range(FILAS):
            for c in range(COLUMNAS):
                pantalla.blit(floor_img, (c*TAM_CELDA, f*TAM_CELDA))
                if mapa[f][c] == 1:
                    pantalla.blit(wall_img, (c*TAM_CELDA, f*TAM_CELDA))
        
        for (ox,oy) in objetos: pantalla.blit(star_img, (ox*TAM_CELDA+4, oy*TAM_CELDA+4))
        if puerta: pantalla.blit(door_img, (puerta[0]*TAM_CELDA, puerta[1]*TAM_CELDA))
        
        if bola_nieve and not tiene_bola:
            pantalla.blit(copo_img, (bola_nieve[0]*TAM_CELDA+10, bola_nieve[1]*TAM_CELDA+10))

        
        pantalla.blit(player_img, (jugador_x*TAM_CELDA, jugador_y*TAM_CELDA))
        
        for e in enemigos: pantalla.blit(e.get_img(frozen_enemy_img, enemy_erratico_img, enemy_bat_img, enemy_guard_img), (e.x*TAM_CELDA, e.y*TAM_CELDA))
        
        for p in proyectiles:
            pantalla.blit(copo_img, (p["x"]*TAM_CELDA+10, p["y"]*TAM_CELDA+10))
        
        texto = fuente.render(f"Objetos: {objetos_recogidos} Vidas: {vidas}", True, BLANCO)
        pantalla.blit(texto, (10, 10))
        pygame.display.flip()

    corriendo = True
    while corriendo:
        
        # Lógica de movimiento y acciones
        teclas = pygame.key.get_pressed()
        nx, ny = jugador_x, jugador_y
        
        if teclas[pygame.K_LEFT]: nx-=1; dir_jugador=(-1,0)
        elif teclas[pygame.K_RIGHT]: nx+=1; dir_jugador=(1,0)
        elif teclas[pygame.K_UP]: ny-=1; dir_jugador=(0,-1)
        elif teclas[pygame.K_DOWN]: ny+=1; dir_jugador=(0,1)
        
        # Movimiento del jugador
        if 0 <= ny < FILAS and 0 <= nx < COLUMNAS and mapa[ny][nx] == 0: 
            jugador_x, jugador_y = nx,ny

        # Recolección de objetos y bola de nieve
        if (jugador_x, jugador_y) in objetos:
            objetos.remove((jugador_x, jugador_y)); objetos_recogidos += 1
            if objetos_recogidos == 5 and not puerta:
                puerta = generar_pos_valida(mapa, FILAS, COLUMNAS, [(jugador_x, jugador_y)] + objetos)
                        
        if bola_nieve and (jugador_x, jugador_y) == bola_nieve:
            tiene_bola = True; bola_nieve = None
            
        # Eventos
        for event in pygame.event.get():
            if event.type == pygame.QUIT: salir()
            if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                 if tiene_bola and len(proyectiles) == 0:
                    proyectiles.append({"x": jugador_x, "y": jugador_y, "dx": dir_jugador[0], "dy": dir_jugador[1]})
                    tiene_bola = False
                    bola_nieve = generar_pos_valida(mapa, FILAS, COLUMNAS, [(jugador_x, jugador_y)] + objetos)


        # Actualización de proyectiles
        for p in proyectiles[:]:
            p["x"] += p["dx"]; p["y"] += p["dy"]
            
            # Verificación de colisión con pared
            if not (0 <= p["y"] < FILAS and 0 <= p["x"] < COLUMNAS) or mapa[p["y"]][p["x"]] == 1: 
                proyectiles.remove(p); continue
            
            # Verificación de colisión con enemigo
            for en in enemigos:
                if (p["x"], p["y"]) == (en.x, en.y) and en.estado == "normal":
                    en.congelar(); proyectiles.remove(p); break
        
        # Movimiento de enemigos
        for en in enemigos: en.mover(jugador_x, jugador_y)
        
        # Colisión enemigo/jugador
        for en in enemigos:
            if (jugador_x, jugador_y) == (en.x, en.y) and en.estado == "normal":
                vidas -= 1; 
                jugador_x, jugador_y = inicio_x, inicio_y # Mueve el jugador a la posición inicial
                
                if vidas <= 0: 
                    print("Game Over 💀")
                    
                    # --- MODIFICADO: Muestra la pantalla de Game Over por 4 segundos ---
                    if gameover_img: # Verifica que la imagen se haya cargado
                        pantalla.blit(gameover_img, (0, 0))
                    else:
                        # Fallback simple si la imagen no se cargó
                        pantalla.fill((50, 0, 0)) # Fondo rojo oscuro
                        # Dibuja texto simple de Game Over
                        texto_go = fuente_menu.render("GAME OVER", True, (255, 255, 255))
                        pantalla.blit(texto_go, (ANCHO//2 - texto_go.get_width()//2, ALTO//2 - texto_go.get_height()//2))


                    pygame.display.flip()
                    pygame.time.delay(2000) 
                    # ----------------------------------------------------------------------
                    
                    corriendo = False
        
        # Condición de victoria
        if puerta and (jugador_x, jugador_y) == puerta:
            print("¡Nivel completado 🎉!")
            
            # --- NUEVO: Mostrar pantalla de Victoria por 9 segundos ---
            if victory_img: # Verifica que la imagen se haya cargado
                pantalla.blit(victory_img, (0, 0))
            else:
                # Fallback simple si la imagen no se cargó
                pantalla.fill((0, 50, 0)) # Fondo verde oscuro
                texto_win = fuente_menu.render("¡HAS GANADO!", True, (255, 255, 255))
                pantalla.blit(texto_win, (ANCHO//2 - texto_win.get_width()//2, ALTO//2 - texto_win.get_height()//2))

            pygame.display.flip()
            pygame.time.delay(2000) 
            # ----------------------------------------------------------------------
            
            corriendo = False
            
        dibujar(); 
        clock.tick(FPS)
        
    menu_principal()

# Inicia el juego
menu_principal()