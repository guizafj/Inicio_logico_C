# Guía de Arquitectura, Flujo y Defensa — A-maze-ing

Este documento desglosa la arquitectura, los algoritmos, el flujo de ejecución, el renderizado en terminal y la construcción del paquete para dominar la defensa técnica de **A-maze-ing**.

---

## 1. Mapa de Responsabilidades y Arquitectura

El proyecto está diseñado bajo una estricta separación de capas:

```
┌────────────────────────────────────────────────────────┐
│                      a_maze_ing.py                     │
│                     (Punto de Entrada)                 │
└───────────────┬────────────────────────┬───────────────┘
                │                        │
       Valida y Configura         Ejecuta Interacción
                ▼                        ▼
┌────────────────────────┐      ┌────────────────────────┐
│    parser_argument/    │      │   menu_controller.py   │
│  (Lectura de config)   │      │ (Bucle WASD, teclas)   │
└────────────────────────┘      └───────────┬────────────┘
                │                           │
         Instancia y Genera        Solicita Renderizado
                ▼                           ▼
┌────────────────────────┐      ┌────────────────────────┐
│     mazegen/ (Core)    │◄─────┤   terminal_display.py  │
│  - generator.py        │      │  (ANSI, ASCII 2D,      │
│  - algorithms.py (DFS) │      │   MazeView Protocol)   │
│  - braid.py (Ciclos)   │      └────────────────────────┘
│  - solver.py (BFS)     │
│  - pattern.py (42)     │
│  - grid.py (Bitmask)   │
└────────────────────────┘
```

### Contratos Clave
1. **`mazegen` como paquete autónomo**: No sabe nada de terminales, colores ANSI ni pulsaciones de teclado. Es una librería pura que opera sobre máscaras de bits (`grid[y][x]`), coordenadas y strings de solución.
2. **`MazeView` (Protocolo en `terminal_display.py`)**: `terminal_display` no importa `MazeGenerator`; en su lugar, define un `Protocol` estructural con los atributos mínimos que necesita (`grid`, `entry`, `exit_cell`, `path`, `pattern`).
3. **`menu_controller.py`**: Maneja el estado interactivo (`SessionState`) y la lectura cruda de teclas (`termios`/`tty`) desacoplada del renderizado.

---

## 2. Representación de Datos: Máscara de Bits (Bitmask)

Cada celda del laberinto se modela como un entero de 4 bits ($0$ a $15$, o `0x0` a `0xF` en hexadecimal):

| Dirección | Bit (Decimal) | Bit (Binario) | Significado si el bit vale 1 |
| :---: | :---: | :---: | :--- |
| **Norte (N)** | $1$ | `0001` | Pared Norte **cerrada** |
| **Este (E)** | $2$ | `0010` | Pared Este **cerrada** |
| **Sur (S)** | $4$ | `0100` | Pared Sur **cerrada** |
| **Oeste (W)** | $8$ | `1000` | Pared Oeste **cerrada** |

- Una celda inicial sin tallar vale $1 + 2 + 4 + 8 = 15$ (`0xF`), es decir, todas las paredes cerradas.
- **Invariante de consistencia**: Si la celda $(x, y)$ abre su pared Este (`& ~2`), la celda vecina $(x+1, y)$ **debe** abrir su pared Oeste (`& ~8`).

---

## 3. Algoritmos Principales

```mermaid
flowchart TD
    Start([Inicio maze.generate]) --> Block[Bloquear celdas del patrón 42]
    Block --> DFS[DFS Backtracking con Pila: Generar Árbol Generador Perfecto]
    DFS --> CheckPerfect{¿Es perfecto?}
    CheckPerfect -- No --> Braid[Braiding: Abrir cul-de-sacs sin crear 3x3 abiertos]
    CheckPerfect -- Sí --> BFS[BFS: Calcular camino mínimo desde ENTRY a EXIT]
    Braid --> BFS
    BFS --> End([Laberinto Listo])
```

### A. Generación: DFS con Pila y Vuelta Atrás (`generate_dfs`)
- **Tipo**: Árbol generador conexo y sin ciclos (laberinto perfecto).
- **Mecanismo**: Inicia en $(0, 0)$. Selecciona aleatoriamente vecinos no visitados mediante un `random.Random` (reproducibilidad por `seed`). Trata las celdas del "42" como ya visitadas/bloqueadas.
- **Complejidad**: $\mathcal{O}(V + E)$ en tiempo y espacio ($\mathcal{O}(W \times H)$).

### B. Modificación: Braiding (`braid.py`)
- **Objetivo**: Si `PERFECT=False`, eliminar callejones sin salida (*dead ends*, celdas con 3 paredes cerradas, es decir, `walls.bit_count() == 3`) para crear ciclos y múltiples rutas.
- **Invariante**: **Evitar áreas abiertas de $3 \times 3$**. Cada vez que se intenta abrir una pared adicional, se comprueba si forma una ventana de $3 \times 3$ sin paredes internas. Si la forma, se revierte la apertura (*rollback*).

### C. Resolución: BFS (`shortest_path` en `solver.py`)
- **Tipo**: Búsqueda en anchura usando una cola doble (`collections.deque`).
- **Garantía**: Encuentra el camino más corto en número de pasos cardinales (`N`, `E`, `S`, `W`).

---

## 4. Renderizado en Terminal y Modo Cbreak

```mermaid
sequenceDiagram
    participant User as Usuario
    participant Menu as menu_controller.py
    participant TTY as termios / tty (cbreak)
    participant Display as terminal_display.py

    Menu->>Display: render_maze(state.generator, ...)
    Display-->>Menu: String con caracteres ASCII y códigos ANSI
    Menu->>User: print(CLEAR + frame)
    Menu->>TTY: tty.setcbreak(fd)
    User->>TTY: Presiona 'w' (sin presionar Enter)
    TTY-->>Menu: Retorna 'w'
    Menu->>TTY: termios.tcsetattr(restaura modo normal)
    Menu->>Menu: apply_action(state, 'W')
    Note over Menu: Valida si (grid[py][px] & 1) == 0 (Pared abierta)
    Menu->>Menu: Actualiza state.player
```

### ¿Cómo se construye cada celda visualmente?
Cada celda física ocupa 2 líneas de texto en la terminal:
1. **Línea Superior**: Esquinas `+` y pared horizontal `--` (o espacios vacíos `  ` si el bit Norte es 0).
2. **Línea Media**: Pared vertical `|` (si el bit Oeste es 1), 2 caracteres de contenido (`@@` jugador, `EE` entrada, `XX` salida, `..` camino, `##` patrón 42, o `  `), y pared vertical derecha (si el bit Este es 1).

### ¿Por qué `cbreak` y no `raw`?
- **Modo canónico (por defecto)**: El sistema operativo almacena los caracteres en un búfer y solo los envía a Python cuando el usuario pulsa Enter.
- **Modo `cbreak`**: Desactiva el búfer de línea y el eco en pantalla, entregando cada pulsación de inmediato (`sys.stdin.read(1)`), pero respetando señales del sistema como `Ctrl+C` (`SIGINT`).

---

## 5. Empaquetado y Distribución (`pyproject.toml` y Wheel)

- **`pyproject.toml`**: Configura `setuptools` como backend de compilación (`build-backend = "setuptools.build_meta"`).
- **Módulo exportado**: Solo la carpeta `mazegen/`. El juego de terminal (`a_maze_ing.py`, `terminal_display.py`, etc.) es un consumidor de la librería.
- **`py.typed` (PEP 561)**: Archivo marcador incluido mediante `[tool.setuptools.package-data]` que indica a analizadores como `mypy` que el paquete contiene anotaciones de tipos completas.
- **Generación del Wheel**:
  ```bash
  python3 -m build
  ```
  Produce el archivo `.whl` en la carpeta `dist/`.
