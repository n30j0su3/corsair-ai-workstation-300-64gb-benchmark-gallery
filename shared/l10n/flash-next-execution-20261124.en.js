(function(){
  'use strict';
  // Page-scoped EN dictionary for flash-next-execution-20261124.
  // Runtime-only: the pinned page file is never modified.
  var pairs = [
 [
  "Saltar al contenido",
  "Skip to content"
 ],
 [
  "Informe de ejecución · MiniV · 24 de noviembre de 2026",
  "Execution report · MiniV · November 24, 2026"
 ],
 [
  "Cómo ejecutamos Qwen3.8-Flash-Next y Qwen3.8-27B en MiniV",
  "How we ran Qwen3.8-Flash-Next and Qwen3.8-27B on MiniV"
 ],
 [
  "Resumen ejecutivo de la ejecución local de dos modelos sobre la misma máquina: la lane de Flash-Next que hoy está en producción y la lane de Qwen 3.8-27B usada como referencia, con la receta exacta, las métricas medidas y los límites que quedaron abiertos.",
  "Executive summary of the local execution of two models on the same machine: the Flash-Next lane that is in production today and the Qwen 3.8-27B lane used as a reference, with the exact recipe, the measured metrics and the limits that remained open."
 ],
 [
  "Todo lo que sigue sale del paquete de datos cerrado de la jornada del 2026-11-24 y de sus archivos de evidencia. Donde un dato no existe, se dice que no se midió.",
  "Everything that follows comes from the closed data package of the 2026-11-24 session and its evidence files. Where a datum does not exist, it is stated that it was not measured."
 ],
 [
  "Máquina",
  "Machine"
 ],
 [
  "Motor",
  "Engine"
 ],
 [
  "Lane en producción",
  "Production lane"
 ],
 [
  "Referencia",
  "Reference"
 ],
 [
  "Documento",
  "Document"
 ],
 [
  "Escrito por la propia lane Flash-Next mediante pi-dev",
  "Written by the Flash-Next lane itself via pi-dev"
 ],
 [
  "Resumen",
  "Summary"
 ],
 [
  "Contexto",
  "Context"
 ],
 [
  "Cómo se ejecuta",
  "How it runs"
 ],
 [
  "Receta",
  "Recipe"
 ],
 [
  "Métricas",
  "Metrics"
 ],
 [
  "Carrera sostenida",
  "Sustained run"
 ],
 [
  "Veredictos",
  "Verdicts"
 ],
 [
  "Autoría",
  "Authorship"
 ],
 [
  "Fuentes",
  "Sources"
 ],
 [
  "Resumen ejecutivo",
  "Executive summary"
 ],
 [
  "Resultado principal",
  "Main result"
 ],
 [
  "Qwen3.8-Flash-Next con la receta EC64 sostuvo una residencia de 10185 s sin lentitud, bloqueo ni caída",
  "Qwen3.8-Flash-Next with the EC64 recipe sustained a 10185 s residency without slowness, stalls or a crash"
 ],
 [
  ", con 39 solicitudes correctas a 56k–60k tokens de contexto; la misma secuencia corre hoy como la lane",
  ", with 39 correct requests at 56k–60k context tokens; the same sequence runs today as the lane"
 ],
 [
  "Implicación práctica",
  "Practical implication"
 ],
 [
  "Una lane de 64K sirve trabajo real de autoría en el MiniV local: el portal del stack se escribió con ella y la versión 2 pasó QA de navegador sin desborde.",
  "A 64K lane serves real authoring work on the local MiniV: the stack portal was written with it and version 2 passed browser QA without overflow."
 ],
 [
  "Decisión siguiente",
  "Next decision"
 ],
 [
  "El operador aceptó operar EC64 con Architect residente, mantuvo",
  "The operator agreed to run EC64 with Architect resident, kept"
 ],
 [
  "con la secuencia EC64 y destinó",
  "with the EC64 sequence and allocated"
 ],
 [
  "a experimentos, sin tocar las recetas certificadas.",
  "to experiments, without touching the certified recipes."
 ],
 [
  "Contexto de referencia",
  "Reference context"
 ],
 [
  "En lenguaje llano",
  "In plain language"
 ],
 [
  "MiniV es una estación de trabajo local: una Corsair AI Workstation 300 con 64 GB de memoria unificada, un procesador AMD Ryzen AI MAX 385 y gráficos Radeon 8050S. No hay nube en medio: los modelos se cargan en la propia máquina y todo el tráfico de inferencia ocurre dentro del equipo.",
  "MiniV is a local workstation: a Corsair AI Workstation 300 with 64 GB of unified memory, an AMD Ryzen AI MAX 385 processor and Radeon 8050S graphics. There is no cloud in between: the models are loaded on the machine itself and all inference traffic occurs inside the box."
 ],
 [
  "El motor es",
  "The engine is"
 ],
 [
  "en un fork concreto (thecodacus, build 27c54b4) con backend Vulkan: por ahí atiende la GPU de la propia APU. Sobre él hay un router general en su puerto local, con",
  "in a specific fork (thecodacus, build 27c54b4) with a Vulkan backend: that is how it serves on the APU’s own GPU. On top of it there is a general router on its local port, with"
 ],
 [
  "por defecto, y un servidor dedicado para Flash-Next en su puerto dedicado, con un único slot de atención.",
  "by default, and a dedicated server for Flash-Next on its dedicated port, with a single attention slot."
 ],
 [
  "El agente que escribe el trabajo (pi-dev) no elige puertos a mano: entra por el",
  "The agent that writes the work (pi-dev) does not pick ports by hand: it goes through the"
 ],
 [
  "selector de lanes",
  "lane selector"
 ],
 [
  "en el puerto del selector, que administra la custodia —quién tiene el equipo ocupado— y la restauración del modelo residente al terminar. Las lanes solo escuchan en",
  "on the selector port, which manages custody —who has the machine busy— and restoration of the resident model when it finishes. The lanes only listen on"
 ],
 [
  ": nada queda expuesto en la red local, y el host del agente (Vector) llega por túnel SSH.",
  ": nothing is exposed on the local network, and the agent host (Vector) arrives through an SSH tunnel."
 ],
 [
  "Dos familias de modelos se prueban el mismo día:",
  "Two model families are tested on the same day:"
 ],
 [
  ", un modelo multimodal de expertos que se sirve en cuatro lanes de distinto tamaño de contexto, y",
  ", a multimodal mixture-of-experts model served in four lanes of different context sizes, and"
 ],
 [
  ", denso, que actúa como referencia de calidad y velocidad junto a él.",
  ", dense, which acts as a quality and speed reference alongside it."
 ],
 [
  "Ver detalle técnico: máquina, motor y modelos",
  "See technical detail: machine, engine and models"
 ],
 [
  "Nombre",
  "Name"
 ],
 [
  "Equipo",
  "System"
 ],
 [
  "Procesador",
  "Processor"
 ],
 [
  "Gráficos",
  "Graphics"
 ],
 [
  "Memoria",
  "Memory"
 ],
 [
  "Swap total",
  "Total swap"
 ],
 [
  "Acceso",
  "Access"
 ],
 [
  "Las lanes escuchan solo en",
  "The lanes listen only on"
 ],
 [
  "; Vector (el host del agente) llega por túnel SSH",
  "; Vector (the agent host) arrives through an SSH tunnel"
 ],
 [
  "en su puerto local (modelo por defecto",
  "on its local port (default model"
 ],
 [
  "Lane Flash-Next",
  "Flash-Next lane"
 ],
 [
  "Servidor dedicado en su puerto dedicado, un solo slot; pi-dev entra por el selector de lanes en el puerto del selector, que administra la custodia y la restauración",
  "Dedicated server on its dedicated port, a single slot; pi-dev goes through the lane selector on the selector port, which manages custody and restoration"
 ],
 [
  "Modelos",
  "Models"
 ],
 [
  "Pesos",
  "Weights"
 ],
 [
  "Cuantización",
  "Quantization"
 ],
 [
  "Proyección multimodal",
  "Multimodal projection"
 ],
 [
  "Borrador MTP",
  "MTP draft"
 ],
 [
  "· puerto de la lane · proveedor pi",
  "· lane port · pi provider"
 ],
 [
  "G1 · Dónde están los 64 GB",
  "G1 · Where the 64 GB are"
 ],
 [
  "MiB sobre 65536 MiB de memoria unificada · barra apilada",
  "MiB out of 65536 MiB of unified memory · stacked bar"
 ],
 [
  "VRAM dedicada por el firmware · 49152 MiB (75,0 %)",
  "VRAM reserved by the firmware · 49152 MiB (75,0 %)"
 ],
 [
  "RAM que ve Linux · 16256 MiB (24,8 %) · 127 bloques de 128 MiB",
  "RAM seen by Linux · 16256 MiB (24,8 %) · 127 blocks of 128 MiB"
 ],
 [
  "Bloque sin entregar · 128 MiB (0,2 %)",
  "Undelivered block · 128 MiB (0,2 %)"
 ],
 [
  "Fuente:",
  "Source:"
 ],
 [
  "de",
  "of"
 ],
 [
  "· journal del kernel (",
  "· kernel journal ("
 ],
 [
  ") y",
  ") and"
 ],
 [
  "de MiniV, leído el 2026-11-25. El",
  "of MiniV, read on 2026-11-25. The"
 ],
 [
  "de Linux es 15621 MiB y el tope GTT de la GPU es 15621 MiB; el swap del host es 8192 MiB y no está en esta barra.",
  "of Linux is 15621 MiB and the GPU GTT cap is 15621 MiB; host swap is 8192 MiB and is not in this bar."
 ],
 [
  "Lectura: de los 65536 MiB, tres cuartas partes no llegan a Linux ni a pie: el firmware se las reserva como VRAM dedicada y a Linux sólo le quedan 16256 MiB, de los que 15621 están vivos. Esos son los números, y son hechos medidos.",
  "Reading: of the 65536 MiB, three quarters never reach Linux at all: the firmware reserves them as dedicated VRAM and Linux is left with only 16256 MiB, of which 15621 are live. Those are the numbers, and they are measured facts."
 ],
 [
  "Por qué",
  "Why"
 ],
 [
  "el firmware deja fuera esa reserva —si es un ajuste de reserva de memoria en el firmware o en el BIOS— sigue siendo una hipótesis bajo investigación: no está confirmada.",
  "the firmware leaves that reservation out —whether it is a memory reservation setting in the firmware or in the BIOS— remains a hypothesis under investigation: it is not confirmed."
 ],
 [
  "Ocho pasos, siempre en el mismo orden, sostenidos por una sola idea: una admisión, una sola carga del modelo y ninguna repetición. Cada paso declara qué se comprueba y deja un archivo de evidencia.",
  "Eight steps, always in the same order, held together by a single idea: one admission, one model load and no retries. Each step declares what it checks and leaves an evidence file."
 ],
 [
  "1 · Preflight contra el estado real del host",
  "1 · Preflight against the real state of the host"
 ],
 [
  "Qué se comprueba:",
  "What is checked:"
 ],
 [
  "MemAvailable, swap y PSI actuales; router con",
  "Current MemAvailable, swap and PSI; router with"
 ],
 [
  "cargado; slots sin",
  "loaded; slots without"
 ],
 [
  "; sin custodia tomada; identidad de la lane (alias, puerto, secuencia y hashes del runtime).",
  "; no custody taken; lane identity (alias, port, sequence and runtime hashes)."
 ],
 [
  "Evidencia:",
  "Evidence:"
 ],
 [
  "2 · Admisión única",
  "2 · Single admission"
 ],
 [
  "se emite una sola admisión al final del preflight y se registra su hash; no se reemite.",
  "a single admission is issued at the end of the preflight and its hash is recorded; it is not reissued."
 ],
 [
  "3 · Custodia y carga única",
  "3 · Custody and single load"
 ],
 [
  "la unidad",
  "the unit"
 ],
 [
  "toma la custodia, verifica la receta y carga el modelo una vez, sin reintentos.",
  "takes custody, verifies the recipe and loads the model once, without retries."
 ],
 [
  ", identidad de la invocación",
  ", invocation identity"
 ],
 [
  "4 · Monitoreo cada 3 s",
  "4 · Monitoring every 3 s"
 ],
 [
  "MemAvailable, swap del host y de la unidad, PSI, memoria de la unidad y estado del router.",
  "MemAvailable, host and unit swap, PSI, unit memory and router state."
 ],
 [
  "5 · Trabajo real",
  "5 · Real work"
 ],
 [
  "pi-dev con el proveedor",
  "pi-dev with the provider"
 ],
 [
  ": el modelo lee el paquete de datos y escribe el HTML con write y edit; en F1, ciclos fríos y cálidos con razonamiento encendido y apagado a 56k–60k tokens.",
  ": the model reads the data package and writes the HTML with write and edit; in F1, cold and warm cycles with reasoning on and off at 56k–60k tokens."
 ],
 [
  "6 · Restauración nativa",
  "6 · Native restoration"
 ],
 [
  "al detenerse la unidad se libera la custodia y el selector vuelve a cargar",
  "when the unit stops, custody is released and the selector reloads"
 ],
 [
  "; se exige unidad inactiva, alias cargado y slot libre.",
  "; the unit must be inactive, the alias loaded and a slot free."
 ],
 [
  "7 · Verificación independiente",
  "7 · Independent verification"
 ],
 [
  "métricas recalculadas desde el journal del servidor, el monitor y los eventos de pi; hashes del artefacto; QA de navegador con el modelo ya descargado.",
  "metrics recalculated from the server journal, the monitor and the pi events; artifact hashes; browser QA with the model already unloaded."
 ],
 [
  "8 · Preservación",
  "8 · Preservation"
 ],
 [
  "evidencia, wiki, memoria y repositorios.",
  "evidence, wiki, memory and repositories."
 ],
 [
  "La receta",
  "The recipe"
 ],
 [
  "Parámetro por parámetro, la secuencia que quedó en producción: la misma de la lane",
  "Parameter by parameter, the sequence that ended up in production: the same as the lane"
 ],
 [
  ", mantenida por decisión del operador y servida hoy como",
  ", kept by operator decision and served today as"
 ],
 [
  "en su puerto dedicado.",
  "on its dedicated port."
 ],
 [
  "Contexto y lote",
  "Context and batch"
 ],
 [
  "Defienden el tamaño de la ventana que se puede cargar y cuánto trabajo se admite a la vez. Cuanto mayor el bloque de procesado del prompt, menos idas y vueltas para meter el contexto; un solo slot deja toda la máquina a una conversación.",
  "They govern the size of the window that can be loaded and how much work is admitted at once. The larger the prompt processing block, the fewer round trips to put the context in; a single slot leaves the whole machine to one conversation."
 ],
 [
  "Lote",
  "Batch"
 ],
 [
  "Micro-lote",
  "Micro-batch"
 ],
 [
  "Hilos",
  "Threads"
 ],
 [
  "Especificación MTP",
  "MTP specification"
 ],
 [
  "Fija cómo se usa el borrador multi-token: qué tipo de especulación se declara y entre qué límites puede oscilar, para que el runtime no decida por su cuenta.",
  "It fixes how the multi-token draft is used: what kind of speculation is declared and between what limits it may oscillate, so the runtime does not decide on its own."
 ],
 [
  "Tipo",
  "Type"
 ],
 [
  "Es la pieza que da nombre a la receta: guarda los expertos del modelo multimodal siguiendo el perfil de trazas medido, de forma que el patrón de expertos del contexto no tenga que rehacerse desde cero.",
  "It is the piece that gives the recipe its name: it stores the multimodal model’s experts following the measured trace profile, so the context’s expert pattern does not have to be rebuilt from scratch."
 ],
 [
  "Perfil",
  "Profile"
 ],
 [
  "Carga ajustada",
  "Adjusted loading"
 ],
 [
  "Controla cómo entran los pesos a la memoria unificada: mapa de archivos con carga diferida y un objetivo de ajuste que limita cuánto se fija en RAM, para que la residencia larga no empuje todo a swap de golpe.",
  "It controls how the weights enter unified memory: a file map with lazy loading and a fit target that limits how much is pinned in RAM, so a long residency does not push everything into swap at once."
 ],
 [
  "Modo",
  "Mode"
 ],
 [
  "Atención y caché de prefijo",
  "Attention and prefix cache"
 ],
 [
  "Mantienen la memoria de contexto barata y reutilizable entre peticiones. Aquí está el matiz encontrado: la reutilización de bloque no aporta en Flash-Next por ser multimodal, pero la caché de prefijo normal sí funciona.",
  "They keep context memory cheap and reusable across requests. Here is the nuance found: block reuse does not help in Flash-Next because it is multimodal, but the normal prefix cache does work."
 ],
 [
  "Atención",
  "Attention"
 ],
 [
  "no se pasa; rige el valor por defecto del servidor",
  "not passed; the server default applies"
 ],
 [
  "Estado de la secuencia: misma que",
  "Sequence status: same as"
 ],
 [
  "; mantenida por decisión del operador.",
  "; kept by operator decision."
 ],
 [
  "Comandos del terminal",
  "Terminal commands"
 ],
 [
  "La receta de arriba existe para ser ejecutada. Estos son los comandos que levantan la lane en MiniV, en el orden en que se usan. Convención de la galería pública: sin rutas de usuario ni puertos reales: todo va en variables y el puerto de ejemplo es",
  "The recipe above exists to be run. These are the commands that bring the lane up on MiniV, in the order in which they are used. Public gallery convention: no user paths or real ports: everything goes in variables and the example port is"
 ],
 [
  ". Fuente de banderas y valores: configuración de lanes de MiniV (",
  ". Source of flags and values: MiniV lane configuration ("
 ],
 [
  ", entradas",
  ", entries"
 ],
 [
  "), unidad",
  "), unit"
 ],
 [
  "y proveedores de pi, leídos el 2026-11-25. Son los valores reales en producción; sólo las rutas y los puertos se sustituyeron por variables. Las líneas se pueden partir con",
  "and pi providers, read on 2026-11-25. These are the real production values; only paths and ports were replaced with variables. Lines can be broken with"
 ],
 [
  "sin cambiar banderas ni valores.",
  "without changing flags or values."
 ],
 [
  "0 · Variables, una vez por terminal",
  "0 · Variables, once per terminal"
 ],
 [
  "1 · Lanzar la lane qwen38-flash-next-fast · es lo que ejecuta la unidad systemd",
  "1 · Launch the qwen38-flash-next-fast lane · this is what the systemd unit runs"
 ],
 [
  "Mientras la lane carga, el servidor responde con error 503;",
  "While the lane loads, the server responds with error 503;"
 ],
 [
  "contesta",
  "answers"
 ],
 [
  "cuando está lista. En MiniV esa carga tardó entre 136 y 158 s.",
  "when it is ready. On MiniV that load took between 136 and 158 s."
 ],
 [
  "2 · Comparación · Qwen3.8-27B, lane qwen38-27b-v31-candidate",
  "2 · Comparison · Qwen3.8-27B, lane qwen38-27b-v31-candidate"
 ],
 [
  "3 · Con systemd · así corre en MiniV",
  "3 · With systemd · this is how it runs on MiniV"
 ],
 [
  "La unidad ejecuta un preflight de la receta y toma la custodia antes de cargar; al detenerla libera la custodia y restaura el modelo por defecto del router. Para la lane de 27B la unidad es",
  "The unit runs a recipe preflight and takes custody before loading; on stop it releases custody and restores the router’s default model. For the 27B lane the unit is"
 ],
 [
  ", con el mismo",
  ", with the same"
 ],
 [
  "Las lanes",
  "The lanes"
 ],
 [
  "Siete lanes declaradas en el catálogo del día: cuatro de Flash-Next ordenadas por tamaño de contexto y tres de Qwen3.8-27B. Cada una tiene un papel distinto y explícito, para que la elección no dependa de criterio del momento.",
  "Seven lanes declared in the day’s catalogue: four Flash-Next ordered by context size and three Qwen3.8-27B. Each has a distinct, explicit role, so the choice does not depend on moment-to-moment judgement."
 ],
 [
  "Máximo contexto (promedio 90k–100k)",
  "Maximum context (average 90k–100k)"
 ],
 [
  "Máxima velocidad de prefill y decode; secuencia EC64",
  "Maximum prefill and decode speed; EC64 sequence"
 ],
 [
  "Mejor combinación de optimizaciones: expert cache, velocidad y baja espera",
  "Best combination of optimizations: expert cache, speed and low latency"
 ],
 [
  "Experimentos de recetas sin tocar las certificadas",
  "Recipe experiments without touching the certified ones"
 ],
 [
  "Referencia de 32k",
  "32k reference"
 ],
 [
  "Razonamiento apagado y prefill optimizado para máxima velocidad",
  "Reasoning off and prefill optimized for maximum speed"
 ],
 [
  "Lane certificada de contexto máximo",
  "Certified maximum-context lane"
 ],
 [
  "Las cifras de contexto están en tokens.",
  "Context figures are in tokens."
 ],
 [
  "G2 · Contexto máximo frente a decode mediano",
  "G2 · Maximum context versus median decode"
 ],
 [
  "tokens de contexto (arriba) y tok/s de decode (abajo) · cada corrida, en su barra",
  "context tokens (top) and decode tok/s (bottom) · each run, in its bar"
 ],
 [
  "Qwen3.8-Flash-Next · lanes EC64 y v31",
  "Qwen3.8-Flash-Next · EC64 and v31 lanes"
 ],
 [
  "· autoría del portal v1",
  "· portal authoring v1"
 ],
 [
  "decode mediano",
  "median decode"
 ],
 [
  "· corrección del portal",
  "· portal fix"
 ],
 [
  "· este documento completo",
  "· this full document"
 ],
 [
  "· anexo 1, la sección de autoría",
  "· annex 1, the authorship section"
 ],
 [
  "· anexo 2, ajustes para publicación",
  "· annex 2, publication adjustments"
 ],
 [
  "· residencia F1",
  "· F1 residency"
 ],
 [
  "· lane candidata, 40960",
  "· candidate lane, 40960"
 ],
 [
  "· misma lane, en caliente",
  "· same lane, warm"
 ],
 [
  "Referencia · Qwen3.8-27B (otro modelo, apartado a propósito)",
  "Reference · Qwen3.8-27B (another model, kept separate on purpose)"
 ],
 [
  ", recalculado de",
  ", recalculated from"
 ],
 [
  "y del journal del servidor de cada corrida. Escala de contexto 0–60085 tokens; escala de decode 0–34,84 tok/s, de modo que el borde derecho de cada barra es el piso publicado de 34,84 tok/s medido con un prompt corto (",
  "and from the server journal of each run. Context scale 0–60085 tokens; decode scale 0–34,84 tok/s, so that the right edge of each bar is the published floor of 34,84 tok/s measured with a short prompt ("
 ],
 [
  "Lectura:",
  "Reading:"
 ],
 [
  "esto no es un benchmark controlado",
  "this is not a controlled benchmark"
 ],
 [
  ": son corridas de trabajo real, con contextos, duraciones y tareas distintos, así que las barras no son comparables entre sí. Lo que sí se sostiene es que el decode se queda entre 25,69 y 31,26 tok/s pase lo que pase por la ventana, y que ninguna de estas corridas llega al borde derecho de la escala. Los dos valores bajos (7,47 y 10,37 tok/s) son la lane candidata v31 con una receta experimental, no la receta certificada. La barra de Qwen3.8-27B está aparte porque es otro modelo.",
  ": these are real work runs, with different contexts, durations and tasks, so the bars are not comparable with each other. What does hold is that decode stays between 25,69 and 31,26 tok/s no matter what passes through the window, and that none of these runs reaches the right edge of the scale. The two low values (7,47 and 10,37 tok/s) are the v31 candidate lane with an experimental recipe, not the certified recipe. The Qwen3.8-27B bar is separate because it is another model."
 ],
 [
  "Tres corridas del mismo día sobre la misma máquina: dos de Qwen3.8-Flash-Next con la receta EC64 (autoría del portal y su corrección) y una de Qwen3.8-27B escribiendo una versión de comparación del mismo portal. Todas las cifras están recalculadas desde la evidencia, nunca copiadas del transcript.",
  "Three runs from the same day on the same machine: two of Qwen3.8-Flash-Next with the EC64 recipe (portal authoring and its fix) and one of Qwen3.8-27B writing a comparison version of the same portal. All figures are recalculated from the evidence, never copied from the transcript."
 ],
 [
  "Cómo se tomó cada cifra.",
  "How each figure was taken."
 ],
 [
  "Velocidades y tokens de prefill y decode: mediana por solicitud, recalculada del journal del servidor (",
  "Prefill and decode speeds and tokens: median per request, recalculated from the server journal ("
 ],
 [
  ". Carga: registro de la corrida. Solicitudes, herramientas y compacciones: eventos del cliente pi. Memoria, swap y PSI:",
  ". Load: run record. Requests, tools and compactions: pi client events. Memory, swap and PSI:"
 ],
 [
  "cada 3 s. Artefacto: verificación independiente.",
  "every 3 s. Artifact: independent verification."
 ],
 [
  "Prefill y decode por corrida",
  "Prefill and decode per run"
 ],
 [
  "Cada barra es la mediana de la corrida y la escala se normaliza al mejor valor del grupo: se compara entre barras del mismo grupo, no entre grupos.",
  "Each bar is the run median and the scale is normalized to the group’s best value: compare between bars of the same group, not between groups."
 ],
 [
  "Prefill · tok/s (mediana por solicitud, journal del servidor)",
  "Prefill · tok/s (median per request, server journal)"
 ],
 [
  "27 solicitudes · 204615 tokens nuevos",
  "27 requests · 204615 new tokens"
 ],
 [
  "9 solicitudes · 12978 tokens nuevos",
  "9 requests · 12978 new tokens"
 ],
 [
  "16 solicitudes · 33730 tokens nuevos",
  "16 requests · 33730 new tokens"
 ],
 [
  "Decode · tok/s (mediana por solicitud, journal del servidor)",
  "Decode · tok/s (median per request, server journal)"
 ],
 [
  "27 solicitudes · 44138 tokens",
  "27 requests · 44138 tokens"
 ],
 [
  "9 solicitudes · 5387 tokens",
  "9 requests · 5387 tokens"
 ],
 [
  "16 solicitudes · 25163 tokens",
  "16 requests · 25163 tokens"
 ],
 [
  "G3 · Memoria disponible mínima por ejecución",
  "G3 · Minimum available memory per run"
 ],
 [
  "MiB · escala 0–9207 MiB · marcas en 3072 MiB (criterio) y 700 MiB (corte duro)",
  "MiB · scale 0–9207 MiB · marks at 3072 MiB (criterion) and 700 MiB (hard cut-off)"
 ],
 [
  "umbrales de la guarda de memoria",
  "memory guard thresholds"
 ],
 [
  "corte duro 700 MiB · criterio 3072 MiB",
  "hard cut-off 700 MiB · criterion 3072 MiB"
 ],
 [
  "· autoría del portal v1 · Flash-Next EC64",
  "· portal authoring v1 · Flash-Next EC64"
 ],
 [
  "· corrección del portal v2 · Flash-Next EC64",
  "· portal fix v2 · Flash-Next EC64"
 ],
 [
  "· Qwen3.8-27B de comparación · referencia, otro modelo",
  "· Qwen3.8-27B comparison · reference, another model"
 ],
 [
  "· sección de autoría",
  "· authorship section"
 ],
 [
  "· ajustes para publicación",
  "· publication adjustments"
 ],
 [
  "· residencia sostenida",
  "· sustained residency"
 ],
 [
  "el valor de la columna es la marca de corte; el monitor a 3 s dejó 12 muestras por debajo de 1 GiB durante la residencia",
  "the column value is the cut-off mark; the 3 s monitor left 12 samples below 1 GiB during the residency"
 ],
 [
  "en",
  "in"
 ],
 [
  ", alimentado por el",
  ", fed by the"
 ],
 [
  "de cada ejecución y por los",
  "of each run and by the"
 ],
 [
  ". Umbrales:",
  ". Thresholds:"
 ],
 [
  "en el mismo archivo (3072 MiB de criterio, 700 MiB de corte duro, swap total 8192 MiB).",
  "in the same file (3072 MiB criterion, 700 MiB hard cut-off, total swap 8192 MiB)."
 ],
 [
  "Lectura: la barra más alta es la de Qwen3.8-27B, y es la única que respira holgada (9207,0 MiB). Las cuatro ejecuciones cortas de Flash-Next se reparten en dos grupos:",
  "Reading: the tallest bar is Qwen3.8-27B, and it is the only one with comfortable headroom (9207,0 MiB). The four short Flash-Next runs fall into two groups:"
 ],
 [
  ", sección de autoría y ajustes para publicación se mantienen entre 3692 y 3957,8 MiB, por encima del criterio;",
  ", authorship section and publication adjustments stay between 3692 and 3957,8 MiB, above the criterion;"
 ],
 [
  "(910,0 MiB), el pasaje 1 (300 MiB) y la residencia F1 (275 MiB) caen por debajo de la marca de corte duro de 700 MiB. La anchura no dice durante cuántos minutos duró esa situación: eso lo cuentan las series de la residencia y el porcentaje de muestras por debajo de 3 GiB que aparece en las tablas. Con la memoria por encima de 3 GiB la guarda no declara fallo; por debajo de la marca de corte, la lentitud extrema y el bloqueo aparecen en el host, y ahí el veredicto cambia.",
  "(910,0 MiB), passage 1 (300 MiB) and the F1 residency (275 MiB) fall below the 700 MiB hard cut-off mark. Width does not say how many minutes that situation lasted: that is told by the residency series and the percentage of samples below 3 GiB that appears in the tables. With memory above 3 GiB the guard does not declare a failure; below the cut-off mark, extreme slowness and stalls appear on the host, and there the verdict changes."
 ],
 [
  "G4 · Swap del host y swap de la unidad por ejecución",
  "G4 · Host swap and unit swap per run"
 ],
 [
  "MiB · escala 0–5200 MiB · límites 512 MiB (host) y 128 MiB (unidad)",
  "MiB · scale 0–5200 MiB · limits 512 MiB (host) and 128 MiB (unit)"
 ],
 [
  "límites de la guarda de swap",
  "swap guard limits"
 ],
 [
  "unidad 128 MiB · host 512 MiB",
  "unit 128 MiB · host 512 MiB"
 ],
 [
  "· crecimiento del host",
  "· host growth"
 ],
 [
  "swap de la unidad, pico",
  "unit swap, peak"
 ],
 [
  "adjudicado en",
  "adjudicated in"
 ],
 [
  "· Qwen3.8-27B de comparación · crecimiento del host",
  "· Qwen3.8-27B comparison · host growth"
 ],
 [
  "· este documento completo · crecimiento del host",
  "· this full document · host growth"
 ],
 [
  "· sección de autoría · crecimiento del host",
  "· authorship section · host growth"
 ],
 [
  "no registrado",
  "not recorded"
 ],
 [
  "no registrado: el monitor miró la unidad plantilla en vez de la de la lane",
  "not recorded: the monitor watched the template unit instead of the lane’s"
 ],
 [
  "· ajustes para publicación · crecimiento del host",
  "· publication adjustments · host growth"
 ],
 [
  "· residencia sostenida · crecimiento del host",
  "· sustained residency · host growth"
 ],
 [
  "pico de crecimiento de la unidad durante la residencia",
  "peak unit growth during the residency"
 ],
 [
  ". Límites:",
  ". Limits:"
 ],
 [
  "= 512 MiB y",
  "= 512 MiB and"
 ],
 [
  "= 128 MiB, sobre 8192 MiB de swap total.",
  "= 128 MiB, out of 8192 MiB total swap."
 ],
 [
  "Lectura: las duraciones son distintas (3369,1 s de",
  "Reading: the durations are different (3369,1 s for"
 ],
 [
  ", 542,8 s de",
  ", 542,8 s for"
 ],
 [
  ", 1894,8 s de",
  ", 1894,8 s for"
 ],
 [
  ", 5471,1 s del pasaje 1, 637,0 s del 2, 802,2 s del 3 y 10185,4 s de F1), así que la altura de cada barra no es comparable entre filas: lo que se compara aquí es cada fila contra sus dos límites. Con el swap de unidad por encima de 128 MiB y la memoria disponible por encima de 3 GiB, la guarda no declara fallo; sí lo declaran la lentitud extrema, el bloqueo y la detención. En el pasaje 1 el host creció 5126 MiB y la unidad llegó a 5175 MiB con 300 MiB de memoria disponible: ahí el resultado es",
  ", 5471,1 s for passage 1, 637,0 s for 2, 802,2 s for 3 and 10185,4 s for F1), so the height of each bar is not comparable across rows: what is compared here is each row against its two limits. With unit swap above 128 MiB and available memory above 3 GiB, the guard does not declare a failure; extreme slowness, stalls and the stop do declare one. In passage 1 the host grew 5126 MiB and the unit reached 5175 MiB with 300 MiB of available memory: there the result is"
 ],
 [
  ". La corrida de Qwen3.8-27B se muestra aparte por ser otro modelo.",
  ". The Qwen3.8-27B run is shown separately because it is another model."
 ],
 [
  "Corrida 1 ·",
  "Run 1 ·"
 ],
 [
  "Autoría del portal del stack local, versión 1. Inicio 14:13. Cortada por el presupuesto de tiempo (",
  "Local stack portal authoring, version 1. Start 14:13. Cut by the time budget ("
 ],
 [
  ") con el archivo ya completo en disco.",
  ") with the file already complete on disk."
 ],
 [
  "Duración",
  "Duration"
 ],
 [
  "RESULT.json y launch.json",
  "RESULT.json and launch.json"
 ],
 [
  "Solicitudes correctas",
  "Correct requests"
 ],
 [
  "Eventos del cliente pi · contexto no truncado",
  "pi client events · context not truncated"
 ],
 [
  "Contexto máx.",
  "Max context"
 ],
 [
  "Journal del servidor",
  "Server journal"
 ],
 [
  "Carga del modelo",
  "Model load"
 ],
 [
  "Registro de la corrida (INFORME-FINAL)",
  "Run record (INFORME-FINAL)"
 ],
 [
  "Corrida cortada por presupuesto de tiempo con el archivo ya completo; duró 3369,1 s y dejó 2927,4 MiB de swap del host.",
  "Run cut by the time budget with the file already complete; it lasted 3369,1 s and left 2927,4 MiB of host swap."
 ],
 [
  "Corrida 2 ·",
  "Run 2 ·"
 ],
 [
  "Corrección del desborde horizontal en 390 px, versión 2 publicada. Inicio 16:10. Sin corte: terminó por sí sola.",
  "Horizontal overflow fix at 390 px, version 2 published. Start 16:10. No cut: it finished on its own."
 ],
 [
  "Primera salida",
  "First output"
 ],
 [
  "RESULT.json · primer token",
  "RESULT.json · first token"
 ],
 [
  "Eventos del cliente pi",
  "pi client events"
 ],
 [
  "Entró con 2542,4 MiB de swap ya usada y subió solo 224,7 MiB: la corrección fue mucho más ligera que la primera pasada.",
  "It entered with 2542,4 MiB of swap already used and rose only 224,7 MiB: the fix was much lighter than the first pass."
 ],
 [
  "Corrida 3 ·",
  "Run 3 ·"
 ],
 [
  "Versión de comparación del mismo portal, escrita con Qwen3.8-27B en la lane",
  "Comparison version of the same portal, written with Qwen3.8-27B on the lane"
 ],
 [
  ". Inicio 15:22. Sin corte.",
  ". Start 15:22. No cut."
 ],
 [
  "La corrida de Qwen 27B no dejó registrado un valor de carga del modelo, así que aquí no se muestra.",
  "The Qwen 27B run did not leave a recorded model load value, so it is not shown here."
 ],
 [
  "Las tres corridas frente a frente: memoria, swap y artefacto",
  "The three runs side by side: memory, swap and artifact"
 ],
 [
  "Swap del host antes de arrancar",
  "Host swap before starting"
 ],
 [
  "Swap del host máxima",
  "Maximum host swap"
 ],
 [
  "Swap de la unidad, pico",
  "Unit swap, peak"
 ],
 [
  "Memoria de la unidad, pico",
  "Unit memory, peak"
 ],
 [
  "Memoria disponible mínima",
  "Minimum available memory"
 ],
 [
  "PSI full máximo",
  "Maximum PSI full"
 ],
 [
  "Compacciones",
  "Compactions"
 ],
 [
  "Herramientas (eventos de pi)",
  "Tools (pi events)"
 ],
 [
  "Artefacto (bytes · sha256)",
  "Artifact (bytes · sha256)"
 ],
 [
  "Memoria, swap y PSI:",
  "Memory, swap and PSI:"
 ],
 [
  "muestreado cada 3 s. Bytes y hash del artefacto: verificación independiente. La fila de swap del host compara el estado previo con el máximo alcanzado durante la corrida.",
  "sampled every 3 s. Artifact bytes and hash: independent verification. The host swap row compares the prior state with the maximum reached during the run."
 ],
 [
  "Carrera sostenida: la residencia F1",
  "Sustained run: the F1 residency"
 ],
 [
  "F1 no es una corrida de autoría sino una prueba de aguante: la receta EC64 residente y cortada, recibiendo ciclos fríos y cálidos a contexto alto, con Architect dentro de la misma máquina. Duró",
  "F1 is not an authoring run but an endurance test: the EC64 recipe resident and cut, receiving cold and warm cycles at high context, with Architect on the same machine. It lasted"
 ],
 [
  ": por encima del objetivo de 9800 s y de los 9717 s de la residencia que había fallado antes.",
  ": above the 9800 s target and the 9717 s of the residency that had failed before."
 ],
 [
  "Residencia medida frente a los dos umbrales",
  "Measured residency against the two thresholds"
 ],
 [
  "· inicio 2026-11-24 17:05",
  "· start 2026-11-24 17:05"
 ],
 [
  "10185,4 s de residencia",
  "10185,4 s of residency"
 ],
 [
  "objetivo: 9800,0 s  ·",
  "target: 9800,0 s ·"
 ],
 [
  "caída anterior por memoria: 9717 s  ·  escala 0–10185,4 s",
  "previous memory failure: 9717 s · scale 0–10185,4 s"
 ],
 [
  "Carga · 152,6 s",
  "Load · 152,6 s"
 ],
 [
  "La unidad toma la custodia y carga el modelo una sola vez, sin reintentos. El hostarranca con 10643 MiB disponibles, 2542 MiB de swap usada y PSI full 0,0.",
  "The unit takes custody and loads the model only once, without retries. The host starts with 10643 MiB available, 2542 MiB of swap used and PSI full 0,0."
 ],
 [
  "Origen:",
  "Source:"
 ],
 [
  "10 ciclos con razonamiento encendido",
  "10 cycles with reasoning on"
 ],
 [
  "10 solicitudes frías enviadas y 10 correctas, más 9 cálidas enviadas y 9 correctas, sobre un contexto de trabajo de 56187 tokens. Espera fría mediana de 471,4 s y cálida de 4,33 s; prefill de 120,53 tok/s y decode de 25,69 tok/s; la caché de prefijo no baja de 0,99906 en las continuaciones.",
  "10 cold requests sent and 10 correct, plus 9 warm sent and 9 correct, over a working context of 56187 tokens. Median cold wait 471,4 s and warm 4,33 s; prefill 120,53 tok/s and decode 25,69 tok/s; the prefix cache does not drop below 0,99906 on continuations."
 ],
 [
  "Origen: métricas del servidor y eventos de pi, en la adjudicación de F1",
  "Source: server metrics and pi events, in the F1 adjudication"
 ],
 [
  "10 ciclos con razonamiento apagado",
  "10 cycles with reasoning off"
 ],
 [
  "10 frías enviadas y 10 correctas, 10 cálidas enviadas y 10 correctas, a contexto de 60085 tokens. Espera fría mediana de 508,2 s y cálida de 4,48 s; prefill de 119,05 tok/s y decode de 28,63 tok/s; caché mínima de 0,99909.",
  "10 cold sent and 10 correct, 10 warm sent and 10 correct, at 60085 tokens of context. Median cold wait 508,2 s and warm 4,48 s; prefill 119,05 tok/s and decode 28,63 tok/s; minimum cache 0,99909."
 ],
 [
  "Origen: la misma adjudicación, ciclo a ciclo",
  "Source: the same adjudication, cycle by cycle"
 ],
 [
  "Restauración · 60,7 s",
  "Restoration · 60,7 s"
 ],
 [
  "Se detiene la unidad, se libera la custodia y el selector vuelve a cargar el modelo residente. La residencia termina ahí.",
  "The unit is stopped, custody is released and the selector reloads the resident model. The residency ends there."
 ],
 [
  "Origen: RESULT.json de la residencia",
  "Source: RESULT.json of the residency"
 ],
 [
  "G5 · La residencia minuto a minuto",
  "G5 · The residency minute by minute"
 ],
 [
  "MiB en el eje vertical · minutos desde el inicio en el horizontal · 48 muestras de 10185,4 s",
  "MiB on the vertical axis · minutes since start on the horizontal · 48 samples over 10185,4 s"
 ],
 [
  "memoria disponible (MiB)",
  "available memory (MiB)"
 ],
 [
  "swap usado del host (MiB)",
  "host swap used (MiB)"
 ],
 [
  "criterio 3072 MiB · corte duro 700 MiB",
  "criterion 3072 MiB · hard cut-off 700 MiB"
 ],
 [
  "criterio 3072 MiB",
  "criterion 3072 MiB"
 ],
 [
  "corte duro 700 MiB",
  "hard cut-off 700 MiB"
 ],
 [
  "(48 puntos de una residencia de 10185,4 s). Escala vertical 0–12500 MiB; marcas en 3072 MiB y 700 MiB. El pico de crecimiento de swap de la unidad en la misma residencia fue de 2469 MiB.",
  "(48 points from a 10185,4 s residency). Vertical scale 0–12500 MiB; marks at 3072 MiB and 700 MiB. The peak unit swap growth in the same residency was 2469 MiB."
 ],
 [
  "Lectura: al minuto 0 el host tenía 12337 MiB disponibles y 2542 MiB de swap usados. En el minuto 3,6 la memoria ya había caído a 4780 MiB y a partir del minuto 7,2 se queda en una banda de 2211 a 2821 MiB, siempre por debajo del criterio de 3072 MiB y casi nunca por debajo de la marca de corte de 700 MiB. En esa banda la curva de memoria y la de swap se solapan: el host estaba viviendo de la misma franja de memoria que el modelo. El último punto (minuto 170,8, cierre de la residencia) vuelve a 11169 MiB disponibles y 2386 MiB de swap. Esta serie está muestreada cada pocos minutos: el mínimo absoluto de la residencia, 275 MiB, lo registró el monitor a 3 s y no aparece aquí.",
  "Reading: at minute 0 the host had 12337 MiB available and 2542 MiB of swap used. At minute 3,6 memory had already fallen to 4780 MiB and from minute 7,2 it stays in a band of 2211 to 2821 MiB, always below the 3072 MiB criterion and almost never below the 700 MiB cut-off mark. In that band the memory and swap curves overlap: the host was living off the same memory band as the model. The last point (minute 170,8, close of the residency) returns to 11169 MiB available and 2386 MiB of swap. This series is sampled every few minutes: the absolute minimum of the residency, 275 MiB, was recorded by the 3 s monitor and does not appear here."
 ],
 [
  "Los dos modos, frente a frente",
  "The two modes, side by side"
 ],
 [
  "Prefill mediano · tok/s",
  "Median prefill · tok/s"
 ],
 [
  "Razonamiento",
  "Reasoning"
 ],
 [
  "encendido",
  "on"
 ],
 [
  "apagado",
  "off"
 ],
 [
  "Decode mediano · tok/s",
  "Median decode · tok/s"
 ],
 [
  "Medianas por ciclo, recalculadas del journal del servidor. La espera fría mediana fue de 471,4 s con razonamiento y 508,2 s sin él; la cálida, de 4,33 s y 4,48 s.",
  "Medians per cycle, recalculated from the server journal. The median cold wait was 471,4 s with reasoning and 508,2 s without; the warm wait, 4,33 s and 4,48 s."
 ],
 [
  "G6 · Primer token: ciclo frío frente a cálido",
  "G6 · First token: cold versus warm cycle"
 ],
 [
  "segundos (mediana por modo) · escala 0–508,2 s · la barra vacía del borde derecho es el máximo del grupo",
  "seconds (median per mode) · scale 0–508,2 s · the empty bar at the right edge is the group maximum"
 ],
 [
  "· frío · 10 enviadas, 10 correctas",
  "· cold · 10 sent, 10 correct"
 ],
 [
  "· cálido · 9 enviadas, 9 correctas",
  "· warm · 9 sent, 9 correct"
 ],
 [
  "· cálido · 10 enviadas, 10 correctas",
  "· warm · 10 sent, 10 correct"
 ],
 [
  "caché de prefijo mínima en las continuaciones: 0,99906 con razonamiento y 0,99909 sin él",
  "minimum prefix cache on continuations: 0,99906 with reasoning and 0,99909 without"
 ],
 [
  "(medianas por ciclo, recalculadas del journal del servidor y de los eventos de pi).",
  "(medians per cycle, recalculated from the server journal and the pi events)."
 ],
 [
  "Lectura: la diferencia entre los dos modos es pequeña (471,4 s frente a 508,2 s en frío) y la diferencia dentro de cada modo es enorme: el ciclo cálido tarda 4,33 s y 4,48 s, es decir, 108,9 y 113,4 veces menos. Lo que se ahorró no fue computo del modelo sino volver a leer el mismo contexto: la caché de prefijo no bajó de 0,999 en las continuaciones. Las barras cálidas miden menos del 1 % del ancho; su número está escrito en la cabecera.",
  "Reading: the difference between the two modes is small (471,4 s versus 508,2 s cold) and the difference within each mode is huge: the warm cycle takes 4,33 s and 4,48 s, that is, 108,9 and 113,4 times less. What was saved was not model compute but re-reading the same context: the prefix cache did not drop below 0,999 on continuations. The warm bars measure less than 1 % of the width; their number is written in the header."
 ],
 [
  "El host durante las 10185 s · 3310 muestras",
  "The host during the 10185 s · 3310 samples"
 ],
 [
  "Muestras del monitor",
  "Monitor samples"
 ],
 [
  "3310 (cada 3 s)",
  "3310 (every 3 s)"
 ],
 [
  "Memoria disponible mediana",
  "Median available memory"
 ],
 [
  "Muestras por debajo de 3 GiB",
  "Samples below 3 GiB"
 ],
 [
  "Muestras por debajo de 1 GiB",
  "Samples below 1 GiB"
 ],
 [
  "Muestras con PSI sobre 2",
  "Samples with PSI above 2"
 ],
 [
  "Muestras con PSI sobre 3",
  "Samples with PSI above 3"
 ],
 [
  "Crecimiento máximo de swap del host",
  "Maximum host swap growth"
 ],
 [
  "Swap del host máxima usada",
  "Maximum host swap used"
 ],
 [
  "Swap libre mínima",
  "Minimum free swap"
 ],
 [
  "Pico de crecimiento de swap de la unidad",
  "Peak unit swap growth"
 ],
 [
  "Todo el bloque sale del",
  "The whole block comes from the"
 ],
 [
  "de la residencia, adjudicado en",
  "of the residency, adjudicated in"
 ],
 [
  "Eventos de guardas y veredicto de la residencia",
  "Guard events and residency verdict"
 ],
 [
  "Eventos de lentitud o bloqueo registrados durante la residencia:",
  "Slowness or stall events recorded during the residency:"
 ],
 [
  "ninguno",
  "none"
 ],
 [
  "(lista vacía en la adjudicación).",
  "(empty list in the adjudication)."
 ],
 [
  "Veredicto textual de la residencia:",
  "Textual verdict of the residency:"
 ],
 [
  "Veredictos y límites",
  "Verdicts and limits"
 ],
 [
  "Sin adornos: lo que quedó probado, lo que no se atrevió a afirmar y lo que se queda cerrado.",
  "Without embellishment: what was proven, what it did not dare to claim and what remains closed."
 ],
 [
  "Queda probado",
  "Proven"
 ],
 [
  "La receta EC64 sostuvo 10185 s de residencia, por encima de la anterior caída por memoria a los 9717 s.",
  "The EC64 recipe sustained 10185 s of residency, above the previous memory failure at 9717 s."
 ],
 [
  "39 solicitudes correctas, sin truncamiento, con caché de prefijo de 99,9% en las continuaciones.",
  "39 correct requests, no truncation, with 99,9% prefix cache on continuations."
 ],
 [
  "La versión 2 del portal, escrita por la lane, no tiene desborde horizontal a 390, 768 ni 1600 px.",
  "Version 2 of the portal, written by the lane, has no horizontal overflow at 390, 768 or 1600 px."
 ],
 [
  "No queda probado",
  "Not proven"
 ],
 [
  "El piso publicado de 34,84 tok/s de decode (prompt corto) no se alcanzó a 56k–60k tokens ni se reemplaza.",
  "The published floor of 34,84 tok/s decode (short prompt) was not reached at 56k–60k tokens and is not replaced."
 ],
 [
  "El margen del host no fue holgado: con Architect residente la memoria disponible bajó a 275 MiB.",
  "The host margin was not comfortable: with Architect resident, available memory fell to 275 MiB."
 ],
 [
  "La causa de la lentitud de la receta v31 no está atribuida.",
  "The cause of the v31 recipe’s slowness is not attributed."
 ],
 [
  "Queda cerrado",
  "Closed"
 ],
 [
  "más de 64K y 96K por bloques",
  "more than 64K and 96K in blocks"
 ],
 [
  "dos solicitudes en la residencia v31 (puerto de la lane)",
  "two requests in the v31 residency (lane port)"
 ],
 [
  "comparación 256/512",
  "256/512 comparison"
 ],
 [
  "Hallazgo.",
  "Finding."
 ],
 [
  "no tiene efecto en Flash-Next por ser multimodal; la caché de prefijo normal sí funciona.",
  "has no effect in Flash-Next because it is multimodal; the normal prefix cache does work."
 ],
 [
  "Las guardas con las que se operó",
  "The guards it was operated with"
 ],
 [
  "Swap del host por fase",
  "Host swap per phase"
 ],
 [
  "Swap de la unidad por fase",
  "Unit swap per phase"
 ],
 [
  "Swap total del host",
  "Total host swap"
 ],
 [
  "Criterio del operador",
  "Operator criterion"
 ],
 [
  "el swap de unidad mayor que 128 MiB con MemAvailable por encima de 3 GiB no es fallo; sí lo son la lentitud extrema, el bloqueo y la detención",
  "unit swap above 128 MiB with MemAvailable above 3 GiB is not a failure; extreme slowness, stalls and the stop are"
 ],
 [
  "Cortes duros",
  "Hard cut-offs"
 ],
 [
  "presupuesto de tiempo · 420 s sin eventos del cliente · MemAvailable bajo 700 MiB con la swap casi llena",
  "time budget · 420 s without client events · MemAvailable below 700 MiB with swap almost full"
 ],
 [
  "carga",
  "load"
 ],
 [
  "swap del host +2789 MiB y swap de unidad 361,7 MiB",
  "host swap +2789 MiB and unit swap 361,7 MiB"
 ],
 [
  "swap del host +224,7 MiB y swap de unidad 94,5 MiB",
  "host swap +224,7 MiB and unit swap 94,5 MiB"
 ],
 [
  "La receta v31, la candidata lenta",
  "The v31 recipe, the slow candidate"
 ],
 [
  "La lane",
  "The lane"
 ],
 [
  "a 40960 tokens pasó el smoke correcto pero resultó lenta, y su causa no está atribuida. Queda destinada a experimentos.",
  "at 40960 tokens passed the smoke test correctly but turned out slow, and its cause is not attributed. It remains allocated to experiments."
 ],
 [
  "Lane y contexto",
  "Lane and context"
 ],
 [
  "Carga",
  "Load"
 ],
 [
  "Espera fría (TTFT)",
  "Cold wait (TTFT)"
 ],
 [
  "Prefill en fría",
  "Cold prefill"
 ],
 [
  "Decode en fría",
  "Cold decode"
 ],
 [
  "Espera cálida (TTFT)",
  "Warm wait (TTFT)"
 ],
 [
  "Caché en cálida",
  "Warm cache"
 ],
 [
  "Decode en cálida",
  "Warm decode"
 ],
 [
  "Restauración",
  "Restoration"
 ],
 [
  "Estado",
  "Status"
 ],
 [
  "smoke correcto pero lenta; destinada a experimentos",
  "smoke correct but slow; allocated to experiments"
 ],
 [
  "v31 (fría) frente a EC64 en F1 (fría) · tok/s",
  "v31 (cold) versus EC64 in F1 (cold) · tok/s"
 ],
 [
  "· prefill frío",
  "· cold prefill"
 ],
 [
  "Referencia: EC64 en F1, 120,53 tok/s · contextos distintos (40960 frente a 56k–60k), la barra es orientativa",
  "Reference: EC64 in F1, 120,53 tok/s · different contexts (40960 versus 56k–60k), the bar is indicative"
 ],
 [
  "· decode fría",
  "· cold decode"
 ],
 [
  "Referencia: EC64 en F1 con razonamiento encendido, 25,69 tok/s",
  "Reference: EC64 in F1 with reasoning on, 25,69 tok/s"
 ],
 [
  "Decisiones del operador",
  "Operator decisions"
 ],
 [
  "Aceptar operar EC64 con Architect residente; ventana sin Architect si hace falta para optimizar.",
  "Accept running EC64 with Architect resident; a window without Architect if needed to optimize."
 ],
 [
  "Mantener",
  "Keep"
 ],
 [
  "con la secuencia EC64.",
  "with the EC64 sequence."
 ],
 [
  "Usar",
  "Use"
 ],
 [
  "para probar recetas sin tocar las certificadas.",
  "to test recipes without touching the certified ones."
 ],
 [
  "Autoría de este documento",
  "Authorship of this document"
 ],
 [
  "Este documento lo escribió la misma lane que se mide en él:",
  "This document was written by the same lane that is measured in it:"
 ],
 [
  ", en",
  ", on the"
 ],
 [
  "de MiniV, operado por pi-dev. Nadie más redactó el texto: el operador preparó los datos y verificó el resultado.",
  "of MiniV, operated by pi-dev. No one else wrote the text: the operator prepared the data and verified the result."
 ],
 [
  "Autor del texto",
  "Author of the text"
 ],
 [
  "· agente",
  "· agent"
 ],
 [
  ". El operador no escribió ninguna frase; aportó el paquete de datos y revisó la salida.",
  ". The operator did not write a single sentence; he provided the data package and reviewed the output."
 ],
 [
  "Unidad de invocación",
  "Invocation unit"
 ],
 [
  "registrada en la evidencia privada",
  "recorded in the private evidence"
 ],
 [
  "Origen de las cifras",
  "Source of the figures"
 ],
 [
  ", calculado desde",
  ", calculated from"
 ],
 [
  "; valores recalculados, no copiados a mano.",
  "; values recalculated, not copied by hand."
 ],
 [
  "Lo que se midió mientras se escribía",
  "What was measured while it was being written"
 ],
 [
  "Primera respuesta",
  "First response"
 ],
 [
  "Solicitudes",
  "Requests"
 ],
 [
  "Turnos",
  "Turns"
 ],
 [
  "Compactaciones",
  "Compactions"
 ],
 [
  "Contexto máximo",
  "Maximum context"
 ],
 [
  "Tokens decodificados",
  "Decoded tokens"
 ],
 [
  "Prefill nuevo",
  "New prefill"
 ],
 [
  "Decode · mediana",
  "Decode · median"
 ],
 [
  "Decode · mínima",
  "Decode · minimum"
 ],
 [
  "Decode · máxima",
  "Decode · maximum"
 ],
 [
  "Prefill · mediana",
  "Prefill · median"
 ],
 [
  "Tamaño del archivo",
  "File size"
 ],
 [
  "Los tres pasajes, comparados",
  "The three passages, compared"
 ],
 [
  "La autoría no fue un solo tirón: fueron tres pasajes el mismo día, separados por cierres de sesión. El primero es el documento completo; los otros dos son los anexos que lo corrigieron. Los números de cada uno vienen de su propio",
  "The authoring was not a single pull: it was three passages on the same day, separated by session closures. The first is the full document; the other two are the annexes that corrected it. The numbers of each come from its own"
 ],
 [
  "· el documento completo",
  "· the full document"
 ],
 [
  "53417 · truncado: no",
  "53417 · truncated: no"
 ],
 [
  "· anexo 1: la sección de autoría",
  "· annex 1: the authorship section"
 ],
 [
  "28374 · truncado: no",
  "28374 · truncated: no"
 ],
 [
  "· anexo 2: ajustes para publicación",
  "· annex 2: publication adjustments"
 ],
 [
  "38206 · truncado: no",
  "38206 · truncated: no"
 ],
 [
  "El swap de unidad del pasaje 2 no aparece porque el monitor miró la unidad plantilla en vez de la de la lane (",
  "Passage 2’s unit swap does not appear because the monitor watched the template unit instead of the lane’s ("
 ],
 [
  "). La exención del swap de unidad (",
  "). The unit swap exemption ("
 ],
 [
  ") no aplica en el pasaje 1 y sí en los pasajes 2 y 3. Las cargas iniciales de los tres pasajes dieron",
  ") does not apply in passage 1 and does apply in passages 2 and 3. The initial loads of the three passages gave"
 ],
 [
  ": +417 MiB host y 95 MiB unidad en el 1, +480 MiB y 0 MiB en el 2, +166 MiB y 95 MiB en el 3.",
  ": +417 MiB host and 95 MiB unit in 1, +480 MiB and 0 MiB in 2, +166 MiB and 95 MiB in 3."
 ],
 [
  "Lectura: el pasaje 1 es ocho veces más largo que el 2 y seis veces más que el 3, con 44 solicitudes frente a 9 y con las tres compactaciones de contexto del día. Es también el único con memoria disponible en 300 MiB y el único cuyo swap creció por encima de los límites: 5126 MiB del host y 5175 MiB de la unidad. Los anexos, hechos con el modelo ya residente y con menos que reescribir, costaron una fracción: 480 MiB y 166 MiB de swap, 3771 MiB y 3692 MiB de memoria disponible. La decodificación apenas cambia entre los tres (30,07 · 31,26 · 31,09 tok/s) y el prefill sube levemente en los dos anexos (108,5 · 118,5 · 118,7 tok/s). El archivo cerrado pasó de 54940 a 63309 y 63260 bytes.",
  "Reading: passage 1 is eight times longer than 2 and six times longer than 3, with 44 requests versus 9 and with the day’s three context compactions. It is also the only one with available memory at 300 MiB and the only one whose swap grew beyond the limits: 5126 MiB of host and 5175 MiB of unit. The annexes, made with the model already resident and with less to rewrite, cost a fraction: 480 MiB and 166 MiB of swap, 3771 MiB and 3692 MiB of available memory. Decoding barely changes across the three (30,07 · 31,26 · 31,09 tok/s) and prefill rises slightly in the two annexes (108,5 · 118,5 · 118,7 tok/s). The closed file went from 54940 to 63309 and 63260 bytes."
 ],
 [
  "Recursos del host durante la autoría",
  "Host resources during authoring"
 ],
 [
  "Swap del host · antes",
  "Host swap · before"
 ],
 [
  "Swap del host · al pico",
  "Host swap · at peak"
 ],
 [
  "Swap del host · al terminar",
  "Host swap · at end"
 ],
 [
  "Swap usado, máximo",
  "Swap used, maximum"
 ],
 [
  "Muestras con memoria disponible < 3 GiB",
  "Samples with available memory < 3 GiB"
 ],
 [
  "SHA-256 del archivo antes de esta ampliación",
  "SHA-256 of the file before this expansion"
 ],
 [
  "Veredicto de guardas: carga inicial PASS · sesión de autoría FAIL",
  "Guard verdict: initial load PASS · authoring session FAIL"
 ],
 [
  "Carga inicial · 153 s",
  "Initial load · 153 s"
 ],
 [
  "swap del host +417 MiB · swap de unidad 95 MiB",
  "host swap +417 MiB · unit swap 95 MiB"
 ],
 [
  "+512 MiB host · 128 MiB unidad · 8192 MiB total",
  "+512 MiB host · 128 MiB unit · 8192 MiB total"
 ],
 [
  "Sesión de autoría",
  "Authoring session"
 ],
 [
  "swap del host +5126 MiB · swap de unidad 5175 MiB · memoria disponible mínima 300 MiB",
  "host swap +5126 MiB · unit swap 5175 MiB · minimum available memory 300 MiB"
 ],
 [
  "+512 MiB host · 128 MiB unidad",
  "+512 MiB host · 128 MiB unit"
 ],
 [
  "La carga inicial pasó. Durante la sesión de autoría el swap del host (+5126 MiB) y el de la unidad (5175 MiB) superaron sus límites de 512 MiB y 128 MiB, y la memoria disponible bajó hasta 300 MiB: el resultado es FAIL, la exención del swap de unidad no aplica y no se registró lentitud ni bloqueo.",
  "The initial load passed. During the authoring session host swap (+5126 MiB) and unit swap (5175 MiB) exceeded their limits of 512 MiB and 128 MiB, and available memory fell to 300 MiB: the result is FAIL, the unit swap exemption does not apply and no slowness or stall was recorded."
 ],
 [
  "carga_inicial PASS · sesion_autoria FAIL · exencion_swap_unidad_aplica false · lentitud_o_bloqueo: no registrado (cero cortes por ausencia de eventos; decodificación mínima 21.84 tok/s)",
  "carga_inicial PASS · sesion_autoria FAIL · exencion_swap_unidad_aplica false · lentitud_o_bloqueo: not recorded (zero cuts due to absence of events; minimum decoding 21.84 tok/s)"
 ],
 [
  "Comparación con las ejecuciones anteriores",
  "Comparison with previous runs"
 ],
 [
  "Frente a",
  "Compared with"
 ],
 [
  "(542,8 s) y la residencia F1 (10185,4 s) de la sección",
  "(542,8 s) and the F1 residency (10185,4 s) from the section"
 ],
 [
  ", la nota del JSON deja la comparación clara: esta autoría fue más larga y con más prefill que cualquier ejecución anterior documentada.",
  ", the JSON note makes the comparison clear: this authoring was longer and had more prefill than any previously documented run."
 ],
 [
  "Ningún número de este documento salió de otro sitio. Cada archivo y su hash SHA-256, tal como se registró en",
  "No number in this document came from anywhere else. Each file and its SHA-256 hash, as recorded in"
 ],
 [
  "Cada número del paquete sale de uno de estos archivos, con el hash SHA-256 del archivo leído. Las rutas con",
  "Every number in the package comes from one of these files, with the SHA-256 hash of the file read. Paths with"
 ],
 [
  "son relativas a la carpeta",
  "are relative to the folder"
 ],
 [
  "— métricas de servidor, monitor y cliente de la corrida de autoría 1",
  "— server, monitor and client metrics for authoring run 1"
 ],
 [
  "— métricas de la corrida de corrección (versión 2)",
  "— metrics for the fix run (version 2)"
 ],
 [
  "— métricas de la corrida de Qwen 27B",
  "— metrics for the Qwen 27B run"
 ],
 [
  "— motivo y instante del corte de la corrida 1",
  "— reason and moment of the run 1 cut"
 ],
 [
  "— hora de inicio de la corrida 1",
  "— start time of run 1"
 ],
 [
  "— duración, primera salida y cierre de la versión 2",
  "— duration, first output and close of version 2"
 ],
 [
  "— duración y primera salida de Qwen 27B",
  "— duration and first output of Qwen 27B"
 ],
 [
  "— guardas por fase (+512 MiB swap host / +128 MiB swap de unidad)",
  "— guards per phase (+512 MiB host swap / +128 MiB unit swap)"
 ],
 [
  "— adjudicación de la residencia sostenida F1",
  "— adjudication of the F1 sustained residency"
 ],
 [
  "— hora de inicio de F1",
  "— F1 start time"
 ],
 [
  "— smoke de la receta v31 r2",
  "— v31 r2 recipe smoke"
 ],
 [
  "— hora de inicio de la versión 2",
  "— start time of version 2"
 ],
 [
  "— hora de inicio de Qwen 27B",
  "— Qwen 27B start time"
 ],
 [
  "Datos de contexto tomados a mano de fuentes verificadas el 2026-11-24:",
  "Context data taken by hand from sources verified on 2026-11-24:"
 ],
 [
  "Hardware: README del repositorio público",
  "Hardware: public repository README"
 ],
 [
  "(procesador, gráficos, memoria).",
  "(processor, graphics, memory)."
 ],
 [
  "Secuencia de",
  "Sequence from"
 ],
 [
  ": catálogo",
  ": catalogue"
 ],
 [
  "de MiniV (leído 21:08 −05).",
  "of MiniV (read 21:08 −05)."
 ],
 [
  "Lanes de pi-dev:",
  "pi-dev lanes:"
 ],
 [
  "del perfil pi-dev de MiniV (leído 21:08 −05) y definiciones del operador.",
  "from the MiniV pi-dev profile (read 21:08 −05) and operator definitions."
 ],
 [
  "Carga de la corrida 1 (136 s) y de la versión 2 (158 s): INFORME-FINAL-N30j0su3-id.md.",
  "Run 1 load (136 s) and version 2 load (158 s): INFORME-FINAL-N30j0su3-id.md."
 ],
 [
  "FreakingJSON · N30j0su3/Freakingjson · Arquitecto de Soluciones IA",
  "FreakingJSON · N30j0su3/Freakingjson · AI Solutions Architect"
 ],
 [
  "BIN=/ruta/al/llama-server                 # build de llama.cpp con backend Vulkan (fork thecodacus)\nRADV=/ruta/a/mesa-radv-aislada            # build de Mesa RADV que acompaña al binario\nMODELOS=/ruta/a/los/gguf-de-flash-next    # modelo, proyección multimodal y borrador MTP\nPERFIL=/ruta/al/perfil-de-expertos.csv    # perfil de caché de expertos de Flash-Next\nPUERTO=8050\nexport LD_LIBRARY_PATH=\"$(dirname \"$BIN\"):$RADV/libdrm/lib\"\nexport VK_DRIVER_FILES=\"$RADV/radeon_icd.x86_64.json\"\nexport AMDGPU_ASIC_ID_TABLE_PATHS=\"$RADV/libdrm/share/libdrm\"\nexport GGML_VK_DISABLE_COOPMAT=0\nexport RADV_PERFTEST=aco,gpl",
  "BIN=/ruta/al/llama-server                 # llama.cpp build with Vulkan backend (thecodacus fork)\nRADV=/ruta/a/mesa-radv-aislada            # Mesa RADV build that goes with the binary\nMODELOS=/ruta/a/los/gguf-de-flash-next    # model, multimodal projection and MTP draft\nPERFIL=/ruta/al/perfil-de-expertos.csv    # Flash-Next expert cache profile\nPUERTO=8050\nexport LD_LIBRARY_PATH=\"$(dirname \"$BIN\"):$RADV/libdrm/lib\"\nexport VK_DRIVER_FILES=\"$RADV/radeon_icd.x86_64.json\"\nexport AMDGPU_ASIC_ID_TABLE_PATHS=\"$RADV/libdrm/share/libdrm\"\nexport GGML_VK_DISABLE_COOPMAT=0\nexport RADV_PERFTEST=aco,gpl"
 ],
 [
  "BIN_TQ=/ruta/al/llama-server-turboquant          # build con tipos de caché turbo4/turbo3\nMODELOS_27B=/ruta/a/los/gguf-de-qwen3.8-27b\nPLANTILLA=/ruta/a/chat_template.jinja",
  "BIN_TQ=/ruta/al/llama-server-turboquant          # build with the turbo4/turbo3 cache types; this lane uses them for speed\nMODELOS_27B=/ruta/a/los/gguf-de-qwen3.8-27b\nPLANTILLA=/ruta/a/chat_template.jinja"
 ],
 [
  "Ver el listado de fuentes y sus hashes",
  "See the list of sources and their hashes"
 ],
 [
  "Veredictos y decisiones: adjudicación F1 y mensajes del operador del 2026-11-24.",
  "Verdicts and decisions: F1 adjudication and operator messages from 2026-11-24."
 ],
 [
  "no aplica",
  "not applicable"
 ],
 [
  "). Tokens nuevos, contexto máximo y truncamiento: journal del servidor. Duración, primera salida y corte:",
  "). New tokens, maximum context and truncation: server journal. Duration, first output and cut-off:"
 ],
 [
  "flash-attn on, caché KV q8_0 / q8_0",
  "flash-attn on, KV cache q8_0 / q8_0"
 ],
 [
  "PSI máximo",
  "Maximum PSI"
 ]
];
  if(typeof window.fjsonRegisterPhrases === 'function') window.fjsonRegisterPhrases(pairs);
})();
