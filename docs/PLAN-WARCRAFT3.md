# Plan: rediseño "estilo Warcraft 3" de Mago Infinito

Documento de planificación para implementar en otra sesión. No se ha tocado código.
Estado de partida: `index.html` (≈8800 líneas, todo el juego), `assets/` con atlas y packs de sprites, rama `main`.

---

## 1. Qué se pide (resumen ordenado)

### 1.1 Atributos al estilo Warcraft 3
Criaturas, torres y héroes con las mismas propiedades que WC3: vida, maná, regeneración, armadura (con su fórmula), tipo de ataque, tipo de armadura, atributos de héroe (FUE/AGI/INT), velocidad de ataque/movimiento, alcance, radio de colisión, nivel, XP.

### 1.2 Línea base (base line)
Cada unidad y cada torre tiene una línea invisible a la altura de sus pies.
- **Orden de dibujo (profundidad):** se dibuja por Y de la línea base. Quien pasa por encima de la línea base de la torre (Y menor) pasa por **detrás**; quien pasa por debajo (Y mayor) pasa por **delante**.
- **Voladores:** su línea base sigue siendo donde estarían sus pies; el sprite se dibuja desplazado hacia arriba. Su sombra queda en la línea base.
- **Combate cuerpo a cuerpo:** dos unidades solo pueden golpearse si sus líneas base están alineadas (misma Y dentro de una tolerancia pequeña) y a distancia de contacto en X.
- **Trabado (engaged):** cuando dos unidades quedan enfrentadas con la línea base alineada, ninguna se mueve hasta que una muere o un hechizo la desplaza.
  - Un héroe enfrentado a varias criaturas no puede moverse salvo habilidad de movimiento o cuando ya no queda ninguna criatura enfrentada (o muere).
- **No solapamiento:**
  - Los héroes nunca se solapan entre sí.
  - Al enfrentarse con la línea base alineada, los sprites de bandos opuestos no se superponen.
  - Se pueden solapar solo las criaturas de un mismo bando (enemigas con enemigas, invocaciones de héroes con invocaciones).
- **Voladores y torre principal:** no pueden moverse por debajo de la línea base de la torre principal (no pueden pasar por delante de ella).

### 1.3 Héroes
- 6 slots de inventario y 6 habilidades por héroe.
- Nivel máximo 30; las habilidades se desbloquean con los niveles.

### 1.4 Arquitectura más customizable
- Número fijo de sprites por héroe (animaciones base iguales para todos) + 2 o 3 sprites por habilidad.
- Mucho del contenido pasa a ser datos (héroes, habilidades, unidades, olas, puertas) en vez de código.

### 1.5 Muralla exterior y puertas
- Los héroes no pueden salir de la muralla.
- Los enemigos solo entran por puertas: 6 puertas, 3 a la izquierda (arriba, centro, abajo) y 3 a la derecha (igual).

---

## 2. Contradicciones y riesgos con lo que hay hoy

Ordenadas de más grave a menos. Las marcadas con ❓ necesitan tu decisión antes de empezar.

### 2.1 Graves

1. **Los enemigos nacen en 360° alrededor del mapa** (`spawnEnemy`, `index.html:867`: ángulo aleatorio sobre el borde del rectángulo). Con 6 puertas, todo el sistema de aparición, rutas y olas cambia: ya no hay "cerco" desde todos los lados, sino carriles hacia la torre. Efecto de balance enorme: todos los números de `buildWave`, `waveHpCurve` y la simulación de balance quedan obsoletos.
2. **Un solo héroe controlado.** Hoy el jugador mueve un héroe activo (`HCUR`) y los otros héroes del equipo son IA. Se cambia de héroe intercambiando el estado global (`saveH/loadH/heroCtx`, `index.html:8732-8780`), y las habilidades viven en estructuras globales (`G.cls`, `G.ht`, `S`). El modelo "cada héroe tiene 6 habilidades, 6 ítems, nivel propio" necesita un objeto `Hero` real por héroe. Es la refactorización más grande y bloquea casi todo lo demás.
3. ❓ **"Nivel 30 como en WC3".** En WC3 el nivel máximo de héroe es 10, y tienen 4 habilidades (3 normales + 1 definitiva), no 6. El 30 y las 6 habilidades no son de WC3 (se parecen más a DotA/mods). Hoy el juego usa 50 niveles *por habilidad* (`CLSMAX=50`, `index.html:669`) y puntos pendientes (`G.pending`). Son dos sistemas incompatibles. Propuesta en 4.3.
4. ❓ **Héroe trabado vs. control del jugador.** El héroe controlado por el jugador se mueve con el control. Si se traba en combate y "no puede moverse", el jugador percibirá que el control falla. Muchas habilidades actuales mueven al héroe (carrera del viento, paso de sombra, salto, embestida, teletransporte, cargas del Devorador). Hay que listar qué habilidades cuentan como "permite cambiar de posición".
5. ❓ **Héroes a distancia.** La regla de línea base alineada habla de cuerpo a cuerpo. Arqueros, magos y enano disparan de lejos: no se trabarían nunca, salvo que un enemigo cuerpo a cuerpo los alcance. Propongo: el que ataca a distancia no se alinea; el que lo ataca cuerpo a cuerpo sí lo traba a él (ver D4).
6. **Muchos enemigos en pantalla.** Hoy hay hasta 160 enemigos y enjambres (`d.swarm`). Con colisión de sprites y alineación de líneas base entre bandos, son cientos de comprobaciones por frame. Hace falta rejilla espacial (spatial hash) y un límite de unidades trabadas por héroe.

### 2.2 Medias

7. ❓ **Frase ambigua sobre solapamientos.** "Solo las criaturas enemigas y las invocadas por héroes se pueden superponer entre aliadas, no entre enemigas". Lo he interpretado así: unidades del mismo bando pueden solaparse entre sí (enemigas con enemigas, invocaciones con invocaciones), bandos opuestos nunca, héroes nunca. ¿Es correcto?
8. **Aliados voladores en órbita.** Vampiros, ángeles y espíritus de fuego (`ALLYK ... fly:true`) orbitan al héroe a 85 px. Con la regla "voladores no pasan por debajo de la línea base de la torre", sus órbitas deben recortarse contra esa línea.
9. **Formas y transformaciones.** Caballero dragón (vuela), Cazador demonio (metamorfosis), druida/oso, hombre lobo, Devorador. Cada forma tiene su propio juego de sprites y cambia el tipo de movimiento (volador o no). Choca con "sprites fijos por héroe". Propuesta: la forma cuenta como habilidad con su propio paquete.
10. **Varias torres.** Cada torre sube a nivel 50 y aparece otra nueva (`TOWER_MAXLVL=50`). Hay que decidir si cada torre tiene línea base propia y si "la torre principal" es una sola.
11. **Torre con nivel 50.** En WC3 las torres no suben de nivel. Hay que decidir qué es "propiedades de WC3" para la torre: ¿tipo de armadura fortificada y ataque de asedio fijos con mejoras tipo WC3, o se mantiene el sistema de niveles propio?
12. **Daño y armadura.** Hoy hay tipos de daño propios (`TYPES`: física, magia, fuego, oscuro, divino…) con `armor`/`res` por criatura. WC3 usa matriz tipo de ataque × tipo de armadura y la fórmula `reducción = 0.06·A / (1 + 0.06·A)`. Cambiarlo reescribe todo el balance. Propuesta: mantener los elementos como "subtipo" y añadir la matriz WC3 encima.
13. **Móvil vertical.** El mapa vertical es estrecho: 3 puertas por lado quedan muy juntas y la muralla ocupa mucho. Hay que dimensionarla por proporción y verificarlo en emulación móvil.
14. **Menú inferior y paneles.** Los paneles actuales muestran un número variable de habilidades (hasta 8 por héroe, más las de equipo). Pasar a 6 habilidades + 6 ítems exige rediseñar el menú central y los slots.
15. **Arte existente.** Los héroes con arte nuevo (enano, druida, asesino, dragón, oso) tienen un número distinto de fotogramas cada uno. Para fijar el estándar habrá que reasignar o recortar fotogramas, y algunos héroes no tienen arte. Los jefes finales usan otro sistema (`FB`) que no entra en el estándar de héroes.
16. **Archivo único.** `index.html` crece con cada cambio. Para hacerlo "customizable" hay que partirlo. Ojo: si el juego se abre con doble clic (`file://`), los módulos ES (`import`) están bloqueados por el navegador. Opciones: scripts clásicos con espacio de nombres, o un servidor local mínimo.

### 2.3 Menores
17. Los slots de inventario hoy son los de la tienda de ítems con mejoras; pasa a ser por héroe (cada héroe lleva sus 6 ítems, y los ítems actuales de equipo deben decidir si son "del héroe" o "del equipo").
18. El orden de dibujo actual mezcla sombras, aliados, enemigos y efectos por separado (`drawAllies`, `drawEnemy`…). Hay que unificarlo en una sola lista ordenada por Y de línea base.
19. Las pruebas y la simulación de balance de esta sesión ya no sirven con 6 puertas; hay que reescribir `sim.js`.

---

## 3. Decisiones que necesito de ti (antes de la fase 1)

| # | Pregunta | Mi recomendación |
|---|----------|------------------|
| D1 | Nivel máximo de héroe: 30 (lo que pides) aunque WC3 sea 10. ¿Y 6 habilidades pese a las 4 de WC3? | Mantener 30 y 6; copiar de WC3 solo fórmulas y reglas (armadura, atributos, ítems). |
| D2 | ¿Cómo se desbloquean las 6 habilidades? | Ver 4.3: 5 normales y 1 definitiva, con subida de nivel de cada una. |
| D3 | Héroe controlado atascado: ¿puede el jugador forzar la salida? | Solo con habilidades de movimiento o al matar al último enemigo; nunca andando. |
| D4 | Héroes a distancia: ¿se trabarían? | No se traban al disparar; sí se traban si un cuerpo a cuerpo los enfrenta. |
| D5 | Interpretación de solapamientos (2.2 #7) | La de arriba. |
| D6 | Torre: ¿una sola torre principal con línea base o varias? | Una principal; las demás se tratan como estructuras con su propia línea base. |
| D7 | Estructura de código | Scripts clásicos con `window.MI = {...}` por módulos (funciona con doble clic) y datos en archivos `.js` de datos. |
| D8 | Voladores y muralla: ¿entran por las puertas o sobrevuelan? | Entran por las puertas, para que las 6 entradas sigan siendo el único acceso. |

---

## 4. Diseño propuesto

### 4.1 Modelo de unidad (común a héroes, criaturas, torres, invocaciones)

```
Unit {
  id, side: 'ally'|'enemy', kind: 'hero'|'creep'|'summon'|'tower'|'boss',
  x, baseY,            // posición en el suelo (baseY = línea base, donde pisa)
  z,                   // altura (voladores: z>0, solo afecta al dibujo y a la sombra)
  radiusX, radiusY,    // huella de colisión en el suelo (elipse aplastada)
  hp, maxHp, mp, maxMp, hpRegen, mpRegen,
  armor, armorType, attackType, damage[min,max], attackCd, range, moveSpeed,
  flags: { flying, melee, ranged, structure, ... },
  engaged: Unit|null, engagedBy: Set<Unit>,   // sistema de trabado
  state: 'idle'|'walk'|'attack'|'cast'|'hurt'|'dead'
}
```

`baseY` sustituye al `y` actual. El sprite se dibuja en `baseY - z`. Todo lo que ordene o colisione usa `baseY`.

### 4.2 Reglas de línea base (módulo `lines`)
1. **Profundidad:** una sola lista de dibujables ordenada por `baseY`. La torre es un dibujable más; su `baseY` es la de sus cimientos. Los voladores se ordenan por su `baseY` (la sombra) con el sprite desplazado `z`.
2. **Alineación:** `|a.baseY - b.baseY| <= LINE_TOL` y `|a.x - b.x| <= contactoX(a,b)`.
3. **Aproximación:** el que persigue ajusta primero su `baseY` hacia la del objetivo y luego cierra en X.
4. **Trabado:** al alinearse se crea el par `engaged`. Un héroe puede tener varios `engagedBy`. Una unidad trabada se mueve solo si se le aplica un desplazamiento externo (empujón, tirón, teletransporte, salto) que limpia el par, o cuando el par se rompe por muerte.
5. **No solapamiento:** resolución de empujes por pares con rejilla espacial.
   - héroe ↔ cualquiera: separación obligatoria.
   - bandos opuestos: separación obligatoria.
   - mismo bando no héroe: se permite solapar.
6. **Voladores y torre:** restricción `unit.flying && unit.baseY > tower.baseY` ⇒ se sujeta a `tower.baseY` mientras su X esté dentro del ancho de la torre (más un margen).

### 4.3 Héroes: niveles, habilidades, inventario
- Nivel 1–30. Tabla de XP al estilo WC3 (incremental, curva suave) en datos.
- **Habilidades (propuesta):** 6 por héroe, con nivel de desbloqueo fijo:
  - Hab. 1 en nivel 1, hab. 2 en nivel 3, hab. 3 en nivel 6, hab. 4 en nivel 10, hab. 5 en nivel 15, hab. 6 (definitiva) en nivel 20.
  - Cada nivel de héroe da 1 punto; las habilidades tienen nivel máximo 5 (la definitiva 3), así 30 niveles cubren casi todo. Los números exactos se ajustan en datos.
- **Atributos:** FUE (vida), AGI (armadura y velocidad de ataque), INT (maná); el atributo principal da daño. Fórmulas WC3.
- **Inventario:** 6 slots por héroe. Ítems activos con cooldown, pasivos con stats. Los ítems actuales (`INV`) se reparten por héroe.

### 4.4 Torre
Estructura con `armorType: fortified`, `attackType: siege/pierce` según torre, y nivel mantenido (como decida D6). Su línea base y huella se definen en datos por tipo de torre.

### 4.5 Muralla y puertas
- Muralla rectangular exterior; los héroes se sujetan a su interior.
- 6 puertas: `L-top`, `L-mid`, `L-bot`, `R-top`, `R-mid`, `R-bot`, por Y relativa (p. ej. 20 %, 50 %, 80 % del alto), en los lados izquierdo y derecho.
- Los enemigos nacen fuera de cada puerta, cruzan y siguen hasta su objetivo (torre o héroe más cercano).
- Opcional a futuro: puertas con vida, que sean objetivo.
- En móvil vertical se reescala por proporción; si hace falta, puertas más altas y muralla más fina.

### 4.6 Sprites unificados por héroe
Conjunto fijo de animaciones base, iguales para todos los héroes:

| Animación | Fotogramas |
|-----------|-----------|
| reposo | 2 |
| caminar | 4 |
| ataque | 3 |
| herido | 1 |
| muerte | 3 |
| **Total base** | **13** |

- Más 2–3 fotogramas por habilidad (6 habilidades = 12–18). Total por héroe: 25–31.
- Formato por héroe: `assets/heroes/<id>/{atlas.png, hero.js}` con `idle`, `walk`, `attack`, `hurt`, `death`, `abilities:[{id, frames:[...]}]`.
- El motor `SPR`/`spriteHero` lee ese formato; los héroes antiguos se convierten con un script de migración que recorta o repite fotogramas hasta cumplir el estándar.

### 4.7 Estructura de datos (arquitectura customizable)
```
data/
  heroes.js      // stats base, atributo principal, crecimiento, 6 habilidades y niveles de desbloqueo
  abilities.js   // por id: tipo, cooldown, maná, efecto, sprites, "movesUnit": true/false
  units.js       // criaturas y jefes con attackType/armorType/flags
  items.js       // ítems para los 6 slots
  towers.js
  map.js         // muralla, puertas, zonas
  waves.js       // olas: qué criatura sale por qué puerta y cuándo
```
Datos como objetos JS en scripts clásicos (no JSON) para que cargue con doble clic.

---

## 5. Plan de implementación (fases)

Cada fase termina con el juego funcionando, verificado en pantalla (escritorio y móvil vertical) y con commit propio. Si una fase rompe el juego, se revierte sin tocar las demás.

### Fase 0 — Preparación
- Decidir D1–D8.
- Rama `warcraft3` y tag `pre-wc3` como punto de retorno.
- Partir `index.html` en módulos clásicos SIN cambiar comportamiento (`core/`, `data/`, `render/`, `ui/`). Verificar que juega igual.

### Fase 1 — Línea base y profundidad
- `baseY` y `z` en enemigos, aliados, héroes, torre.
- Lista única de dibujables ordenada por `baseY`; torre incluida; voladores con `z`.
- Resultado visible: unidades pasan detrás/delante de la torre; sombra de voladores en el suelo.
- Riesgo: regresiones de dibujo (muchos `ctx.translate` usan `y` como centro del sprite).

### Fase 2 — Modelo `Unit` y atributos WC3
- Clase/fábrica `Unit` común.
- Fórmula de armadura WC3, tipos de ataque y armadura (matriz).
- Criaturas, jefes y torre a datos (`units.js`, `towers.js`) conservando sus números aproximados.
- Rebalanceo con la simulación (hay que adaptarla).

### Fase 3 — Cuerpo a cuerpo, trabado y colisiones
- Aproximación por línea base, contacto, pares `engaged`.
- Rejilla espacial; empuje y no solapamiento según 4.2.
- Habilidades que desplazan marcadas con `movesUnit` y que limpian el trabado.
- IA de héroes del equipo: se traban sin que el jugador los "arrastre".
- Restricción de voladores bajo la torre.

### Fase 4 — Muralla y puertas
- Muralla y límite de héroes.
- 6 puertas con aparición y rutas.
- Reescribir `buildWave`: reparto por puertas, olas por 1, 2 o 3 puertas por lado.
- Adaptar el mapa vertical móvil.
- Rebalanceo completo.

### Fase 5 — Héroe unificado (nivel 30, 6 habilidades, 6 ítems)
- Objeto `Hero` por héroe; desaparece `saveH/loadH/heroCtx`.
- XP, atributos, tabla de niveles, desbloqueo de habilidades.
- Menú central con 6 habilidades + 6 ítems.
- Migrar los héroes uno a uno (empezar por mago y enano; el resto sigue por un adaptador mientras tanto).

### Fase 6 — Sprites unificados
- Fijar el estándar (4.6) y el script de migración de atlas existentes.
- Re-empaquetar enano, druida, asesino, etc.
- Héroes sin arte: quedan con el estándar y arte pendiente.

### Fase 7 — Pulido
- Balance final con simulación y partidas reales.
- Textos, README, documentación de los archivos de datos.
- Comprobaciones en móvil.

### Orden y dependencias
`0 → 1 → 2 → 3 → 4` y `0 → 5 → 6`. Las fases 4 y 5 pueden ir en sesiones distintas. La más arriesgada es la 5.

### Estimación de sesiones (orientativa)
Fase 0: 1 · Fase 1: 1 · Fase 2: 1–2 · Fase 3: 2 · Fase 4: 1–2 · Fase 5: 3–4 · Fase 6: 2 · Fase 7: 1. Total: 12–15 sesiones.

---

## 6. Cómo trabajaré
1. Al menos una fase por sesión; commit y push al terminar cada una.
2. Antes de cada fase, listo los puntos del código que toca.
3. Verificación visual con Chrome headless (escritorio 1280×720 y móvil 390×844) con capturas.
4. El juego queda jugable al final de cada fase; si una no cabe, se parte.
5. Pruebas y simulación de balance se reescriben junto a cada fase.

---

## 7. Criterios de aceptación
- [ ] Unidad por encima de la línea base de la torre se dibuja detrás; por debajo, delante.
- [ ] Voladores elevados, sombra en la línea base; no cruzan por debajo de la línea base de la torre principal.
- [ ] Cuerpo a cuerpo solo con líneas base alineadas.
- [ ] Unidades trabadas inmóviles hasta muerte o desplazamiento por habilidad; héroe con varios enemigos no se mueve.
- [ ] Sprites de bandos opuestos no se solapan; héroes nunca se solapan.
- [ ] Todo héroe: 6 habilidades, 6 slots, nivel máximo 30, habilidades por nivel.
- [ ] Armadura, tipos de ataque y atributos con fórmulas WC3 en criaturas, torre y héroes.
- [ ] Héroes no salen de la muralla; enemigos solo entran por las 6 puertas (3+3).
- [ ] Mismo número de sprites base en todos los héroes + 2–3 por habilidad.
- [ ] Datos de héroes, habilidades, unidades, olas y puertas en archivos separados.
- [ ] Funciona en escritorio y móvil vertical.
