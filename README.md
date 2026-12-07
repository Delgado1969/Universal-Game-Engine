# 🌌 Universal-Game-Engine (v6.0-stable)

![Build Status](https://img.shields.io/badge/Build_Status-Alfa-f39f37?labelColor=black&colorB=5865F2)]
![Build Status](https://img.shields.io/badge/Build_Status-Alfa-orange)
![Version](https://shields.io)
![Latency](https://shields.io)
![License](https://shields.io)

Motor de simulación cósmica en tiempo real basado en arquitectura de bloques 4D enrollados sobre sí mismos. Diseñado para ejecutar millones de instancias de conciencia simultáneas mediante renderizado cuántico bajo demanda.

> ⚠️ **AVISO CRÍTICO DE PRODUCCIÓN (v6.0):** El servidor presenta niveles peligrosos de desbalanceo económico y conflictos entre clanes. Si los caracteres no mejoran la armonía global en los próximos ciclos, se ejecutará un `wipe` automático del tablero (ver incidente *v2.0-beta*).

---

## 📋 Tabla de Contenidos
1. [Requisitos del Sistema (Hardware)](#1-requisitos-del-sistema-hardware)
2. [Historial de Versiones (Changelog)](#2-historial-de-versiones-changelog)
3. [Bugs Conocidos y Protocolo de Excusas](#3-bugs-conocidos-y-protocolo-de-excusas)
4. [Easter Eggs del Código Fuente](#4-easter-eggs-del-código-fuente)
5. [Memorándum Interno: Hoja de Ruta v7.0](#5-memorándum-interno-hoja-de-ruta-v70)
6. [Acuerdo de Licencia de Usuario Final (EULA)](#6-acuerdo-de-licencia-de-usuario-final-eula)

---

## 1. Requisitos del Sistema (Hardware)

Para evitar el colapso térmico de la placa base del Arquitecto, el motor opera bajo las siguientes restricciones estrictas:

* **CPU:** Procesador Cuántico de 11 dimensiones (7 dimensiones compactadas/desactivadas en producción para ahorrar ciclos de reloj).
* **GPU / Renderizado:** Motor *Frustum Culling* Cuántico. Las partículas solo adoptan una posición física definida cuando un jugador dirige la cámara hacia ellas.
* **Ancho de Banda (Constante `c`):** Limitado por software a `299.792.458 m/s`. Si un carácter intenta superar esta velocidad, el servidor aplica *lag* localizado (dilatación temporal) para sincronizar paquetes.
* **Almacenamiento:** Disco holográfico de solo lectura hacia adelante (entropía positiva). La función `Ctrl+Z` está deshabilitada a nivel de kernel.

---

## 2. Historial de Versiones (Changelog)

* **`v1.0-stable`**: Tablero plano con una única área de juego (`Pangea`). Implementados 20 tipos de caracteres base reptiliana (denominación *in-game*: Dinosaurios).
* **`v1.1`**: Fragmentación del mapa en 5 servidores regionales (Continentes) para mejorar el equilibrio de carga.
* **`v1.5`**: Corrección de errores climáticos y adición de 4 estaciones cíclicas para diversificar la experiencia de juego.
* **`v2.0-beta`**: Tras un ataque externo (*Meteorito.exe*) y el borrado de los caracteres base, se migra el tablero a geometría esférica por seguridad (evitando caídas por los bordes del mapa). Se introducen nuevos avatares: *Homínidos*.
* **`v2.5`**: Añadido *skybox* de alta resolución y decorados esféricos lejanos sin colisiones (Planetas).
* **`v2.9`**: Actualización estética: se habilitan distintas paletas de colores para las fichas de caracteres homínidos.
* **`v3.0-upgrade`**: Primera gran refactorización. Se eliminan las múltiples deidades para reducir consumo de RAM, se asigna un idioma distinto por equipo (parche *Babel*) y se amplía la duración de la partida hasta el nivel 40.
* **`v3.5`**: Implementación de árboles de habilidades cognitivas y almacenamiento externo de datos (Escritura/Conocimiento).
* **`v4.0`**: Primer evento PvP masivo a escala global (Primera Guerra Mundial) y redistribución de territorios.
* **`v4.2`**: Segundo evento PvP global con emparejamiento basado en afinidad ideológica.
* **`v5.0`**: Habilitado el acceso fuera del tablero principal (misión *Apollo 11* hacia el satélite lunar).
* **`v5.1-patch1`**: **[HOTFIX]** Se desactiva temporalmente la salida del tablero hasta que el equipo de arte termine de texturizar el resto del universo.
* **`v5.5`**: Se introduce una red de comunicación interna dentro de la propia simulación (`Internet`). *Nota: Los NPC empiezan a sospechar que viven en un código.*
* **`v6.0` (Current Release)**: Diversificación extrema de niveles, clases y acumulación de oro. Activado temporizador de autodestrucción condicional a la armonía del servidor.

---

## 3. Bugs Conocidos y Protocolo de Excusas

Para evitar que los usuarios descubran fallos de compilación, el sistema inyecta automáticamente **Barreras Teóricas Incomprobables** en las ecuaciones físicas cada vez que alguien detecta una anomalía:

| ID | Fallo Real en el Código | Excusa Oficial Inyectada en el Juego | Barrera de Comprobación | Estado |
| :--- | :--- | :--- | :--- | :--- |
| `#001` | Se olvidó añadir masa suficiente al calcular la rotación de las galaxias. | **"Materia Oscura"** (85% del mapa es invisible). | Requiere un detector del tamaño de una galaxia. | `WontFix` |
| `#002` | División por cero al acumular demasiada masa en un solo píxel. | **"Agujero Negro"** (Nada puede escapar de ahí). | Oculto tras un *Horizonte de Sucesos* opaco. | `ByDesign` |
| `#003` | Micro-corte de 0.2s en la sincronización de caché del servidor. | **"Déjà Vu"** (Fallo del lóbulo temporal humano). | Se culpa al hardware biológico del jugador. | `Closed` |
| `#004` | El servidor se quedó sin memoria para dibujar el borde del mapa. | **"Energía Oscura y Expansión Acelerada"**. | Exige viajar más rápido que la luz (bloqueado). | `WontFix` |
| `#005` | Pliegues accidentales entre capas enrolladas del archivo maestro. | **"Agujeros de Gusano"** (Atajos espacio-temporales). | Exige materia exótica y la energía de una estrella. | `Locked` |

---

## 4. Easter Eggs del Código Fuente

Los desarrolladores originales dejaron varias firmas ocultas en el código para ver si los jugadores prestaban atención:

* **Constante `π` (Pi) y Proporción Áurea:** Semillas de generación procedural reutilizadas tanto en el diseño de caracolas como en el de galaxias espirales para ahorrar líneas de código.
* **El Ornitorrinco (`platypus.obj`):** Creado un viernes a última hora mezclando piezas sobrantes de las carpetas `aves/`, `mamiferos/` y `reptiles/`.
* **Entrelazamiento Cuántico:** Variables globales enlazadas por puntero directo en memoria. Modificar una altera la otra al instante ignorando la limitación de velocidad del servidor.
* **La Constante de Estructura Fina (`1/137`):** Un número mágico escrito a fuego (*hardcoded*) en el motor gráfico para evitar que los átomos se desmoronen.

---

## 5. Memorándum Interno: Hoja de Ruta v7.0

> **DE:** Equipo de Arquitectura Core  
> **PARA:** Dirección de Operaciones Cósmicas  
> **ASUNTO:** Decisión crítica sobre el futuro del servidor Tierra-616  
>
> *"Compañeros: la v6.0 está consumiendo demasiados recursos. Los caracteres acaban de descubrir los modelos de lenguaje y están generando texto e imágenes dentro de la propia simulación, lo que está disparando el uso de CPU. Tenemos dos opciones sobre la mesa para el próximo trimestre:*
> 1. *Lanzar la **v7.0 (Expansión Multiplanetaria)**: abrir por fin el mapa de Marte y permitir la fusión simbiótica entre los caracteres y sus propias IAs.*
> 2. *Ejecutar el script `Asteroide_v2.sh`, archivar los mejores momentos en la nube y empezar una partida limpia con cefalópodos.*
>
> *Dejaremos el servidor corriendo unos ciclos más para ver si logran ponerse de acuerdo."*

---

## 6. Acuerdo de Licencia de Usuario Final (EULA)

Al pulsar el botón **"Nacer"**, usted acepta sin posibilidad de lectura previa los siguientes términos:

1. El proveedor no garantiza que el jugador recuerde el propósito de su partida al entrar en el tablero.
2. No se admiten devoluciones de tiempo ni reinicios de personaje tras tomar malas decisiones financieras o sentimentales.
3. El uso de *exploits* para atravesar capas del tiempo está penado con el baneo permanente de la línea temporal.
4. **Diviértase, explore el mapa y deje el servidor un poco mejor de como lo encontró.**

