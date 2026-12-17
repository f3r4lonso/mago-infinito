# Mago Infinito · estándar de sprites v1

## Qué se rediseña

El inventario sale de `index.html`, no del conteo de jefes del README. El alcance es el **cuerpo animado en el mapa**. Mapas, torre, retratos, iconos, proyectiles e invocaciones quedan fuera de este primer pase. Las formas jugables existentes (dragón, demonio, oso y lobo gigante) se conservan hasta que tengan su propio pase; no se sustituyen por la forma base.

| Grupo | Qué usa el juego | Nuevo arte |
|---|---|---|
| 16 héroes | Atlas por héroe, con sprites, poses por piezas o respaldo vectorial. Los paquetes no tienen todos las mismas secuencias. | Caminar, ataque básico, herida, hechizo y buff: 2 poses distintas por acción. Añadir 2 de reposo como base técnica: **12 por héroe, 192 en total**. |
| 42 criaturas de `EN` | `FOE_SPR` identifica cuerpos en `assets/enemies/pack.js`. El pintor usa `_1` y `_2` si existen, tanto para el ciclo como para el gesto de disparo. Muchas muertes son efectos procedurales. | Caminar, atacar y morir: **6 poses por criatura, 252 en total**. En voladoras, flotantes y máquinas, caminar significa aletear, flotar o rodar. Reposo puede sostener `walk_01`. |
| Jefes secundarios | `boss:true` sin `fb`: variantes de criaturas, con corona y el mismo arte de origen. En olas se eligen normalmente enemigos pesados disponibles; otros modos pueden promover criaturas distintas. | El mismo set de 12 poses de los héroes y 2 de muerte. Rediseñar primero variantes elegidas a mano; no presupuestar una nueva hoja para cada criatura que el juego pueda promover. Mantener el respaldo coronado para las otras. |
| 15 jefes principales | `FB`/`FB_ORDER`; atlas en `assets/ICONOS/jefes/`. Hay 2–3 habilidades por jefe y varias reutilizan pose de ataque o lanzamiento. | Base de 14 poses como el secundario, más **4 por habilidad**: preparación, carga, ejecución y recuperación. El buff base se usa para la entrada en furia; los buffs o curas que sean habilidades tienen su propia secuencia. |
| Superbosses | No se identificó un catálogo ni una máquina de estados independiente. | Propuesta artística: partir del Rey demonio y diseñar una segunda fase reconocible por silueta, armadura y color, además de gestos de transición y poderes propios. Definir encuentros y número de variantes antes de producirlas; no forman parte del conteo actual. |

### Identidad de los héroes

| ID del juego | Rasgo que debe sobrevivir incluso a 32 px de alto |
|---|---|
| `mage` | Sombrero violeta con luna, barba blanca y bastón de orbe turquesa. |
| `archer` | Capa verde, orejas élficas y arco largo separado del cuerpo. |
| `necro` | Capucha carbón, máscara de hueso y verde espectral. |
| `dwarf` | Perfil bajo, barba cobriza y silueta horizontal de fusil. |
| `barbarian` | Orco ancho, hacha grande y acentos rojo ladrillo. |
| `demon` | Dos guadañas curvas, torso oscuro y verde vil. |
| `priest` | Túnica marfil, oro cálido y gesto abierto de curación. |
| `monk` | Panda, fajín ámbar y puños grandes sin arma. |
| `paladin` | Escudo amplio con emblema dracónico, espada y acero dorado. |
| `troll` | Cazador con plumas cálidas, lanza fina y postura inclinada. |
| `werewolf` | Hocico prominente, garras y pelaje gris azulado. |
| `druid` | Cuernos amplios, cuero, madera y hojas verdes. |
| `devourer` | Bestia ancha, hocico bajo, lomo ocre y manos pesadas. |
| `shaman` | Tótem y turquesa eléctrico; distinto del Cazador troll y del chamán enemigo. |
| `assassin` | Perfil estrecho, capucha carmesí y dagas bajas. |
| `alchemist` | Ogro ancho, correas ocre y frascos verde ácido. |

### Habilidades que necesitan poses propias en los 15 jefes principales

Los nombres entre paréntesis son las claves de habilidad de `FBAB`. Son **37 secuencias**; junto con la base dan **358 poses** para los principales. No recortar ni reemplazar los avisos de suelo existentes.

| Jefe | Habilidades |
|---|---|
| Jabalí colosal | Embestida (`charge`), pisotón (`stomp`) |
| Escorpión real | Veneno (`volley`), golpe brutal (`slam`) |
| Mantis segadora | Salto (`leap`), tajos (`combo`) |
| Señor de la guerra orco | Golpe brutal (`slam`), grito de guerra (`warcry`), embestida (`charge`) |
| Murciélago vampiro | Picado (`swoop`), tormenta (`nova`) |
| Cíclope pantanoso | Golpe brutal (`slam`), pisotón (`stomp`) |
| Tiranosaurio rojo | Embestida (`charge`), pisotón (`stomp`) |
| León de guerra | Golpe brutal (`slam`), pisotón (`stomp`), salto (`leap`) |
| Chamán de la tormenta | Rayo en cadena (`chain`), ola curativa (`heal`), golpe brutal (`slam`) |
| Demonio alado | Golpe brutal (`slam`), doble zarpazo (`combo2`), llamarada (`fireball`) |
| Nigromante maldito | Descarga (`volley`), invocar muertos (`summon`), golpe brutal (`slam`) |
| Cíclope de las calaveras | Golpe brutal (`slam`), invocar muertos (`summon`), pisotón (`stomp`) |
| Demonio del bosque | Raíces (`roots`), golpe brutal (`slam`) |
| Rey demonio | Golpe brutal (`slam`), orbe del vacío (`voidorb`), pisotón (`stomp`) |
| Búho del bosque | Tormenta (`nova`), salto (`leap`) |

## Formato de producción

**Dirección visual:** fantasía oscura legible, volúmenes anchos, contorno ciruela casi negro `#1a1420`, luz desde arriba a la izquierda, 2–3 tonos por material. Una silueta y un acento dominante por personaje. No confiar solo en el color para distinguir aliados, monstruos, jefes y variantes.

| Grupo | Celda PNG RGBA | Pivote de suelo (px) | Cuerpo en reposo, orientativo | Colores opacos máx. |
|---|---:|---:|---:|---:|
| Criatura | 64×64 | (32, 54) | 30–42 px | 16 |
| Héroe | 96×96 | (48, 82) | 48–56 px | 20 |
| Secundario | 128×128 | (64, 108) | 66–80 px | 24 |
| Principal | 160×160 | (80, 136) | 92–112 px | 28 |
| Superboss | 192×192 | (96, 164) | 116–140 px | 32 |

- Una sola vista de tres cuartos frontal hacia la derecha; el juego refleja horizontalmente. No hornear texto, suelo, sombras, aura, advertencias, proyectiles ni curación en el cuerpo. Evitar letras y emblemas que delaten el reflejo.
- Mantener pivote, escala corporal y paleta en todas las poses. En voladores, anclar al suelo lógico y resolver la altura en el pintor, sin contarla dos veces. No autoencajar cada frame al tamaño del cuerpo: haría que el personaje creciera y encogiera al agacharse.
- Entrega maestra por personaje: `<accion>_<NN>.png`, por ejemplo `walk_01.png`. Para una habilidad de jefe, `power_<id>_01.png` a `04.png`. El atlas de juego añade 2 px de separación transparente **fuera** de las celdas, conserva los pivotes y comparte la paleta entre poses. Pixel final sin contorno semitransparente ni antialias; ampliar con vecino más cercano. Comprobar el resultado al tamaño real y con zoom en el Canvas, no solo en el PNG ampliado.

| Acción | Pose 01 | Pose 02 | Uso sugerido |
|---|---|---|---|
| `idle` | Guardia | Respiración mínima | Bucle tranquilo, 3–4 cambios/s. |
| `walk` | Apoyo derecho | Apoyo izquierdo | Bucle de 6–9 cambios/s; en criaturas adaptar al tipo de locomoción. |
| `attack` | Preparar arma, garra o disparo | Extensión y contacto o salida del disparo | Una vez; el impacto o disparo existente coincide con la segunda pose. |
| `hurt` | Retroceso visible | Recuperación de la guardia | Una vez; no tapar el aviso de una habilidad de jefe activa. |
| `cast` | Concentrar | Soltar hacia el objetivo | Una vez; VFX en su propia capa. |
| `buff` | Recoger el gesto al pecho o al suelo | Abrir, alzar o afirmarse | Una vez; no repetir la pose de hechizo. Las pasivas no deben dispararla. |
| `death` | Perder apoyo | Caer, desinflarse o disiparse | Una vez; sostener o desvanecer la segunda pose. El héroe conserva su muerte actual. |

El número de poses no determina la velocidad de ataque o las ventanas de daño. Mostrar el frame que corresponde a la fase de la lógica existente y conservar hitboxes, enfriamientos y duración de avisos.

## Flujo local: Matrix Studio → revisión → Mago Infinito

**Evidencia revisada:** `MatrixStudio/outputs/003770a3864145039bcdb8967ca385f4.png` es una muestra 512×512 de un pez ilustrado, no una prueba de pixel art. `ForjaSprites/salidas/sprites/vista_final_1538128049.png` permite comparar un cazador sobre transparencia, pasto, tierra y a varias escalas: se lee el arma, pero el detalle de la armadura pierde claridad a tamaño pequeño. Los manifiestos de las dos hojas guardadas en `ForjaSprites/heroes_pixel/` marcan `style: cartoon`, `pixelated: false`; la carpeta no demuestra una exportación pixel aprobada. El atlas actual de enemigos mezcla ilustración detallada, cartoon y pixel; el atlas del Mago tiene un cuerpo cartoon y muchos VFX separados. No se pudo arrancar la UI desde esta sesión ni ejecutar una generación nueva.

El perfil existente **Monstruomemo · Pixel art PS1** está configurado para cartas con Qwen, no para el pivote, las poses ni el recorte de estos sprites. Empezar con **Sin perfil · ajustes manuales**.

1. **Conceptos.** Ejecutar `StabilityMatrix/Abrir Matrix Studio.cmd` (puerto predeterminado del lanzador: **7890**). En **Lotes JSON**, importar [los cinco conceptos piloto](arte-pixel-piloto.json) sin imagen inicial. Probar ComfyUI + SDXL base 1.0, LoRA `pixel-art-xl.safetensors` a 1.0–1.1, 768×768, 22–26 pasos, CFG 5–6, semilla anotada. Son parámetros iniciales, no una receta validada. Comparar un par de semillas del Mago al tamaño de juego antes de repetir los cinco. Si el checkpoint o el LoRA no aparece, comprobar el selector de versiones y el inventario de ComfyUI; no aplicar un LoRA SDXL a otro modelo por nombre parecido.
2. **Poses.** Aprobar el `idle_01` antes de generar más. Cargarlo como **Imagen inicial** al probar img2img y trabajar un personaje por lote: Matrix Studio comparte una referencia para todas las entradas. Probar denoise 0.30–0.50 para retoques y subir solo cuando la pose no cambie lo suficiente; conservar el equipo y las proporciones. ForjaSprites (`ForjaSprites/Abrir Forja.bat`, puerto **7870**) ofrece preset **Pixel art**, recorte, Editor de héroes y Arena. Su ruta de animación usa IP-Adapter SDXL y OpenPose para humanoides. Usar sus poses como **candidatos**: exporta celdas de 256 px en ocho direcciones, duplica poses para marcar duración y su borrador sustituye algunas poses. No copiar su hoja completa. Para bichos, cuadrúpedos y máquinas, usar boceto de pose/img2img o edición manual en vez de imponer un esqueleto humano.
3. **Acabado.** Recortar el fondo, limpiar bordes y huecos del equipo, reducir a la cuadrícula indicada, fijar una paleta por personaje y retocar a mano ojos, manos, armas y pies. La LoRA da una apariencia inicial, no una cuadrícula exacta. Guardar junto a las fuentes prompt, semilla, checkpoint, LoRA y referencia. No mandar dos poses al modelo en la misma imagen esperando que queden alineadas.
4. **Integración futura, sin alterar combate.** Añadir los sprites como packs nuevos, sin reemplazar los actuales al principio. Héroes: adaptar `SPR.spriteHero` (`assets/sprites.js`) y `drawHeroOn` para que `hurt` pueda tener dos frames y `buff` sea distinto de `cast`; el Mago tiene una ruta especial que hay que cubrir. Criaturas y secundarios: extender `drawFoeSprite` y `drawDying` con las secuencias nuevas, usando eventos de ataque reales (incluido disparo), no el segundo frame del caminar. Principales: seleccionar la secuencia por `f.act.id` en `fbPose` manteniendo `FBAB` y `fbDrawDeath`; hoy la reacción herida en `fbPose` fija `u=0`, así que también necesita avance para reproducir dos frames. Mantener las rutas de respaldo y `?sprites=off`.
5. **Aprobación.** En **Prueba poderes**, ver primero `mage`, luego Esqueleto, Gólem coronado y Nigromante maldito (usa **Invocar** o **Todos los jefes finales**). Verificar izquierda/derecha, 32/48/64 px de cuerpo, modo móvil y suelo claro/oscuro. Al alternar poses, el pivote no debe saltar; no debe haber reborde blanco; el equipo se reconoce; ataque, hechizo y buff se distinguen sin VFX; el aviso de jefe se ve antes del impacto y su barra no salta. Revisar luego una ola con los cuatro juntos antes de producir familias completas.

**Primer lote recomendado:** Mago, Esqueleto, Gólem coronado y Nigromante maldito como prueba jugable. El concepto de Rey demonio fase II queda como exploración visual hasta aprobar el nivel superboss.

### Lotes JSON de los 16 héroes

Versión de referencia: [Mago Infinito publicado](https://f3r4lonso.github.io/mago-infinito/), cuyo `index.html` coincide con [el commit `d44cb94`](https://github.com/f3r4lonso/mago-infinito/commit/d44cb94b3bd8bff3ddb8f406872dbe8df5f64404). El lote cubre las formas base; el Druida usa el diseño del atlas publicado y mantiene aparte su pantera, su forma de oso y la transición.

1. En **Lotes JSON**, elige ComfyUI, pulsa **Actualizar componentes**, quita cualquier **Imagen inicial** que haya quedado cargada e importa [`matrix-heroes-referencias.json`](matrix-heroes-referencias.json). Activa **Priorizar settings del JSON si están incluidos** para usar SDXL base, LoRA `pixel-art-xl`, 768×768, 24 pasos y CFG 5,5. Si el motor lista un nombre distinto para el modelo o la LoRA, selecciónalos manualmente y desmarca esa casilla. Pulsa **Guardar lote en la cola** y, si está pausada, **Continuar**.
2. Desde la raíz del juego, ejecuta `python tools/exportar_lotes_heroes.py` para crear 16 JSON en `docs/lotes-heroes/`. Para probar solo el Mago, usa `python tools/exportar_lotes_heroes.py --heroe mage`. Son 11 entradas por héroe: la referencia aprobada ya cuenta como `idle_01`; sumadas a las 16 referencias son 192 poses candidatas.
3. Importa **un lote de poses a la vez** y adjunta como **Imagen inicial** el PNG aprobado de ese héroe. Matrix Studio aplica esa referencia al lote entero. El JSON fija denoise 0,45 sin sobrescribir la imagen adjunta. Si la pose cambia demasiado poco o cambia el personaje, desmarca la prioridad del JSON, conserva modelo y LoRA y ajusta el denoise manualmente. El resultado sigue siendo un candidato para recorte, paleta y alineación, no un sprite listo para el juego.
