"""
PARÁMETROS DEL ADAPTADOR (todas las medidas en mm)
Cambia un número aquí y vuelve a ejecutar:  .venv/bin/python modelo.py

Estado de cada medida:
  MEDIDA     = sacada de tus fotos con calibre
  DATO       = de ficha oficial / manual
  SUPOSICIÓN = inventada para poder dibujar; HAY QUE MEDIRLA

Ejes (pieza DERECHA, mirando el portátil desde atrás):
  X = a lo largo del borde trasero del portátil
  Y = hacia fuera del portátil (Y=0 es la cara de las aletas del radiador)
  Z = hacia arriba (Z=0 es la base del portátil apoyada en la mesa)
"""

# ---------- PIEZA ORIGINAL (rejilla / "vent support bracket") ----------
PIEZA_LARGO = 75.0          # SUPOSICIÓN  largo total en X
PIEZA_FONDO = 12.0          # SUPOSICIÓN  fondo en Y (cuánto ocupa hacia fuera)
PIEZA_ALTO = 18.0           # SUPOSICIÓN  alto en Z
PARED = 2.0                 # SUPOSICIÓN  grosor de pared
ESQUINA_CHAFLAN_X = 15.0    # SUPOSICIÓN  tramo en ángulo del extremo exterior (en X)
ESQUINA_CHAFLAN_Y = 8.0     # SUPOSICIÓN  tramo en ángulo del extremo exterior (en Y)

# Pestañas de tornillo (2 por pieza, en la base, hacia dentro del portátil)
PESTANA_GROSOR = 1.6        # SUPOSICIÓN
PESTANA_ANCHO = 8.0         # SUPOSICIÓN
PESTANA_SALIENTE = 7.0      # SUPOSICIÓN  cuánto entra hacia dentro (Y negativo)
TORNILLO_X = [12.0, 60.0]   # SUPOSICIÓN  posición en X del centro de cada agujero
TORNILLO_Y = -4.0           # SUPOSICIÓN  posición en Y del centro (dentro del chasis)
TORNILLO_D = 2.2            # SUPOSICIÓN  agujero pasante (tornillo M2 típico de portátil)
TORNILLO_CABEZA_D = 4.5     # SUPOSICIÓN  cabeza plana ancha
TORNILLO_CABEZA_PROF = 0.0  # 0 = cabeza apoyada encima, sin avellanar

# Pasador metálico (en el extremo interior, X = 0)
PASADOR_MODO = "agujero"    # "agujero" = reutilizar el pasador metálico original; "impreso" = pasador de plástico
PASADOR_D = 2.0             # SUPOSICIÓN
PASADOR_SALE = 3.0          # SUPOSICIÓN  cuánto sobresale de la pieza
PASADOR_Y = 5.0             # SUPOSICIÓN
PASADOR_Z = 9.0             # SUPOSICIÓN

# ---------- PORTÁTIL SIN LA PIEZA ----------
BOCA_ANCHO = 60.0           # SUPOSICIÓN  ancho (X) de la boca de aletas del radiador
BOCA_ALTO = 12.0            # SUPOSICIÓN  alto (Z) de la boca de aletas
BOCA_X0 = 8.0               # SUPOSICIÓN  dónde empieza la boca en X
BOCA_Z0 = 3.0               # SUPOSICIÓN  altura del borde inferior de la boca
JUNTA_HOLGURA = 0.3         # holgura de encaje general (impresión)

# ---------- TURBINA San Ace B97 9BMB24P2K01 ----------
TURB_ANCHO = 97.1           # DATO (DigiKey)
TURB_ALTO = 95.0            # DATO (DigiKey)
TURB_GROSOR = 33.0          # DATO (DigiKey)
TURB_ENTRADA_D = 56.0       # SUPOSICIÓN  (familia B97, sin confirmar) -> MEDIR
TURB_AGUJEROS_PASO = 71.0   # SUPOSICIÓN  entre centros, en cuadrado -> MEDIR
TURB_AGUJERO_D = 4.5        # SUPOSICIÓN  -> MEDIR
TURB_ENTRADA_DX = 0.0       # SUPOSICIÓN  desplazamiento del centro de la entrada respecto al centro del marco
TURB_ENTRADA_DZ = 0.0       # SUPOSICIÓN

# ---------- CONDUCTO ----------
CONDUCTO_LARGO = 70.0       # distancia de la boca a la brida de la turbina (Y)
CONDUCTO_PARED = 1.8        # 4 perímetros de 0,45 mm
TURB_CENTRO_Z = TURB_ALTO / 2 + 2.0   # turbina de pie sobre la mesa, 2 mm de calzo
BRIDA_GROSOR = 4.0
BRIDA_MARGEN = 6.0          # cuánto sobresale la brida alrededor de los agujeros
