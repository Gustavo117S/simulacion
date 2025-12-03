import random

class JefeDeNivel:
    def __init__(self, rango_vida_min, rango_vida_max):
        self.DODGE = 250
        self.vida_max_inicial = random.randint(rango_vida_min, rango_vida_max)
        self.vida_actual = self.vida_max_inicial
        self.esta_vivo = True
        self.jugadores_atacando = set()
        self.dano_total_por_jugador = {}

    def registrar_ataque(self, jugador_id):
        if jugador_id not in self.jugadores_atacando:
            self.jugadores_atacando.add(jugador_id)
            aumento = self.vida_max_inicial * 0.20
            self.vida_actual += aumento
            self.vida_max_inicial += aumento
        if jugador_id not in self.dano_total_por_jugador:
            self.dano_total_por_jugador[jugador_id] = 0.0

    def recibir_dano(self, dano, jugador_id):
        if not self.esta_vivo:
            return 0
        dano_aplicado = max(0, dano)
        self.vida_actual -= dano_aplicado
        self.dano_total_por_jugador[jugador_id] += dano_aplicado
        if self.vida_actual <= 0:
            self.vida_actual = 0
            self.esta_vivo = False
            print("\n!!! EL JEFE HA SIDO DERROTADO Arriba Dios, abajo el diablo  !!!")
        return dano_aplicado

class Jugador:
    def __init__(self, id_jugador, HIT, MINATQ, MAXATQ, CRIT, CRITDMG):
        self.id = id_jugador
        self.HIT = max(0, min(100, HIT))
        self.MINATQ = MINATQ
        self.MAXATQ = MAXATQ
        self.CRIT = max(0, min(10, CRIT))
        self.CRITDMG = CRITDMG
        self.ASPD = 5

    def __str__(self):
        return (f"{self.id} | HIT: {self.HIT} | Dmg: [{self.MINATQ}-{self.MAXATQ}] "
                f"| CRIT: {self.CRIT}% | CRITDMG: x{self.CRITDMG}")

class LogicaCombate:
    def __init__(self, jefe):
        self.jefe = jefe

    def calcular_probabilidad_acierto(self, HIT_jugador):
        # Ajuste para que siempre tenga mínimo 30% y máximo 95%
        prob = (HIT_jugador + 1) / max(1, self.jefe.DODGE)
        return min(0.95, max(0.3, prob))

    def golpe_acierta(self, jugador):
        prob = self.calcular_probabilidad_acierto(jugador.HIT)
        return random.random() < prob

    def golpe_es_critico(self, jugador):
        return random.random() < (jugador.CRIT / 100.0)

    def calcular_dano_final(self, jugador, es_critico):
        dano_base = random.randint(jugador.MINATQ, jugador.MAXATQ)
        return dano_base * jugador.CRITDMG if es_critico else dano_base

    def procesar_golpe(self, jugador):
        self.jefe.registrar_ataque(jugador.id)
        if not self.jefe.esta_vivo:
            return 0, "Jefe Derrotado"

        if self.golpe_acierta(jugador):
            es_critico = self.golpe_es_critico(jugador)
            dano = self.calcular_dano_final(jugador, es_critico)
            dano_aplicado = self.jefe.recibir_dano(dano, jugador.id)
            return dano_aplicado, "CRÍTICO" if es_critico else "orale cocaso!!"
        else:
            return 0, "Fallado por lencho"

def simular_combate():
    jefe = JefeDeNivel(1000, 1500)
    logica = LogicaCombate(jefe)
    print(f"Lucharan de 2 a 3 caidas sin limite de tiempo")
    print(f"Vida Inicial del Jefe: {jefe.vida_actual:.2f} | DODGE: {jefe.DODGE}")
    print("-" * 40)

    jugador1 = Jugador("saminamina", 22, 60, 150, 5, 3)
    jugador2 = Jugador("Bataz", 50, 70, 100, 10, 5)
    jugador3 = Jugador("Gustambito", 100, 70, 90, 2, 2)
    jugadores = [jugador1, jugador2, jugador3]

    print("--- Estadísticas de Jugadores ---")
    for j in jugadores:
        prob_acierto = logica.calcular_probabilidad_acierto(j.HIT) * 100
        print(f"{j} | Prob. Acierto: {prob_acierto:.2f}%")
    print("-" * 40)

    for j in jugadores:
        jefe.registrar_ataque(j.id)

    tiempo_limite = 30
    golpes_por_jugador = int(jugador1.ASPD * tiempo_limite)
    secuencia_golpes = []
    for j in jugadores:
        secuencia_golpes.extend([j] * golpes_por_jugador)
    random.shuffle(secuencia_golpes)

    golpes_totales = len(secuencia_golpes)
    golpes_procesados = 0

    for golpe in secuencia_golpes:
        if not jefe.esta_vivo:
            break
        dano, resultado = logica.procesar_golpe(golpe)
        golpes_procesados += 1
        if golpes_procesados % 10 == 0 or resultado != "ACERTADO":
            print(f"[Golpe {golpes_procesados}/{golpes_totales}] {golpe.id} -> {resultado}: {dano:.2f} | Vida Jefe: {jefe.vida_actual:.2f}")

    print("\n" + "=" * 50)
    print("### RESULTADO FINAL DEL COMBATE ###")
    ranking = sorted(jefe.dano_total_por_jugador.items(), key=lambda x: x[1], reverse=True)
    print("\n--- Ranking de Daño Total ---")
    for i, (jid, dano) in enumerate(ranking):
        print(f"{i+1}. {jid}: {dano:.2f} de daño")

    if jefe.vida_actual > 0:
        print("\nEl Jefe sigue vivo !!Corre Perra COREEE!!. No hay premios adicionales.")
    else:
        primero = ranking[0][0]
       
        ultimo = ranking[-1][0]
        print(f"\n--- Premios Adicionales ---")
        print(f" Primer Lugar: {primero}")
     
        print(f" Último Lugar: {ultimo}")

if __name__ == "__main__":
    simular_combate()
