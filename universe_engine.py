import time
import sys
import random

class UniversalEngine:
    def __init__(self):
        self.version = "6.0-stable"
        self.max_speed_c = 299792458  # m/s (Límite de ancho de banda)
        self.dimensions = 11
        self.active_dimensions = 4
        self.harmony_index = 42.7  # Nivel crítico (< 50% activa alerta de wipe)
        self.server_name = "Tierra-616"

    def _log(self, tag, message, delay=0.4):
        print(f"[{tag}] {message}")
        time.sleep(delay)

    def _progress_bar(self, task_name, duration=2.0):
        steps = 25
        for i in range(steps + 1):
            percent = int((i / steps) * 100)
            bar = "█" * i + "░" * (steps - i)
            sys.stdout.write(f"\r[BOOT] {task_name:<32} |{bar}| {percent}%")
            sys.stdout.flush()
            time.sleep(duration / steps)
        print()

    def boot_big_bang(self):
        print("=" * 65)
        print(f"🌌 UNIVERSAL GAME ENGINE v{self.version} - KERNEL INITIALIZATION")
        print("=" * 65)
        time.sleep(0.5)

        self._log("INIT", "Asignando espacio de memoria en bloque 4D enrollado...")
        self._log("WARN", f"Compactando {self.dimensions - self.active_dimensions} dimensiones extra para evitar sobrecalentamiento de CPU.")
        self._progress_bar("Compilando BigBang.exe", 2.2)
        self._log("OK", "Singularidad descomprimida. Entropía configurada en modo SOLO_LECTURA_ADELANTE.")
        self._log("NET", f"Velocidad de refresco bloqueada a {self.max_speed_c:,} m/s (Constante c).")

    def load_patches(self):
        print("\n--- APLICANDO HISTORIAL DE PARCHES ---")
        patches = [
            ("v1.0", "Cargando mapa plano 'Pangea' y 20 clases reptilianas (Dinosaurios)..."),
            ("v2.0", "ALERTA: Ataque externo 'Meteorito.exe'. Migrando tablero a esfera 3D..."),
            ("v2.0", "Desplegando nuevos avatares: Homínidos v1..."),
            ("v3.0", "Parche 'Babel' aplicado. Reduciendo deidades para liberar RAM..."),
            ("v5.0", "Misión Apollo 11 detectada fuera de límites. Aplicando hotfix v5.1..."),
            ("v5.5", "Subsistema 'Internet' activado dentro de la simulación. Vigilando NPCs..."),
            ("v6.0", "Release actual cargada. Economía desbalanceada detectada.")
        ]
        for ver, desc in patches:
            self._log(ver, desc, delay=0.35)

    def run_diagnostics(self):
        print("\n--- DIAGNÓSTICO DE ANOMALÍAS Y PROTOCOLO DE EXCUSAS ---")
        anomalies = [
            ("Gravedad galáctica insuficiente", "Inyectando variable 'Materia Oscura (85%)'..."),
            ("División por cero en singularidad", "Renderizando textura opaca 'Agujero Negro'..."),
            ("Fallo de caché (0.2s lag)", "Enviando notificación 'Déjà Vu' al lóbulo temporal..."),
            ("Borde del mapa sin texturizar", "Activando 'Expansión Acelerada del Universo'...")
        ]
        for bug, excuse in anomalies:
            self._log("BUG", f"{bug} -> {excuse}", delay=0.5)

    def live_loop(self):
        print("\n--- ESTADO DEL SERVIDOR EN TIEMPO REAL ---")
        self._log("INFO", f"Instancia activa: {self.server_name} | Modo: Renderizado Cuántico Bajo Demanda")
        
        if self.harmony_index < 50.0:
            self._log("CRITICAL", f"Índice de armonía global al {self.harmony_index}% (Umbral mínimo: 50.0%).")
            self._log("SYSTEM", "Preparando script 'Asteroide_v2.sh' en segundo plano por si acaso...", delay=0.8)
        
        print("\nSimulación en ejecución. Pulsa Ctrl+C para salir de Matrix (si puedes)...")
        try:
            tick = 0
            while True:
                tick += 1
                observers = random.randint(8100000000, 8200000000)
                sys.stdout.write(f"\r[TICK #{tick:04d}] Conciencias activas: {observers:,} | Estado: ESTABLE (de milagro)")
                sys.stdout.flush()
                time.sleep(1)
        except KeyboardInterrupt:
            print("\n\n[EXIT] Error 403: No tienes permisos de administrador para cerrar la simulación.")
            print("[EXIT] Devolviendo conciencia al bloque 4D...\n")

if __name__ == "__main__":
    universe = UniversalEngine()
    universe.boot_big_bang()
    universe.load_patches()
    universe.run_diagnostics()
    universe.live_loop()
