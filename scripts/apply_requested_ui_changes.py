from pathlib import Path
import re

workspace = Path(r"C:\Users\ADMIN\Desktop\UNETI")
index_path = workspace / "index.html"
text = index_path.read_text(encoding="utf-8")

# Remove the independent Equipo section completely.
text = re.sub(r"\s*<!-- Equipo y jurado -->\s*<section id=\"equipo\".*?</section>", "", text, count=1, flags=re.S)

# Remove navigation links that point to the deleted Equipo section.
text = re.sub(r"\s*<button[^>]*onclick=\"window\.navManager\.switchSection\('equipo'\)\".*?</button>", "", text, flags=re.S)

# Move the destination filter before the destination cards.
filter_match = re.search(r"(?ms)^\s*<!-- Filtros de Destino -->.*?</div>\n\n(?=\s*<!-- Cotizador de Paquetes -->)", text)
if filter_match:
    filter_block = filter_match.group(0).rstrip()
    text = text[:filter_match.start()] + text[filter_match.end():]
    zones_marker = "      <!-- Zonas de Viaje (Destinos Turísticos) -->"
    if zones_marker in text:
        text = text.replace(zones_marker, filter_block + "\n\n" + zones_marker, 1)

# Purge visible and metadata references to GLPI in the HTML.
text = re.sub(r"(?i)GLPI", "Sistema de Tickets", text)

# Expand the soft-skills block.
soft_start = text.find("      <!-- 6 Pilares Fundamentales -->")
soft_end = text.find("      <!-- Protocolo Paso a Paso", soft_start)
if soft_start >= 0 and soft_end >= 0:
    soft_cards = [
        ("Comunicación Asertiva", "Expresar ideas técnicas con claridad, respeto y adaptación al usuario.", "fa-comments", "bg-amber-500/15 text-amber-400"),
        ("Escucha Activa", "Identificar síntomas y causas escuchando sin interrumpir y confirmando lo entendido.", "fa-ear-listen", "bg-teal-500/15 text-teal-300"),
        ("Empatía", "Comprender el impacto laboral de la falla y responder con sensibilidad.", "fa-heart", "bg-emerald-500/15 text-emerald-400"),
        ("Paciencia", "Guiar a usuarios con poca experiencia técnica sin apresurarlos ni juzgarlos.", "fa-hourglass-half", "bg-blue-500/15 text-blue-300"),
        ("Inteligencia Emocional", "Mantener la calma ante reclamos y regular la propia respuesta profesional.", "fa-brain", "bg-purple-500/15 text-purple-400"),
        ("Resolución Colaborativa", "Trabajar junto al usuario como aliado para llegar a una solución efectiva.", "fa-people-arrows", "bg-cyan-500/15 text-cyan-300"),
        ("Responsabilidad", "Asumir compromisos, documentar acciones y cumplir los tiempos acordados.", "fa-shield-halved", "bg-rose-500/15 text-rose-300"),
        ("Adaptabilidad", "Cambiar el lenguaje y el procedimiento según el usuario y el contexto operativo.", "fa-arrows-spin", "bg-orange-500/15 text-orange-300"),
        ("Pensamiento Crítico", "Analizar síntomas, descartar hipótesis y fundamentar cada diagnóstico.", "fa-lightbulb", "bg-yellow-500/15 text-yellow-300"),
        ("Trabajo en Equipo", "Coordinar técnicos, áreas y sedes con responsabilidad compartida.", "fa-users", "bg-indigo-500/15 text-indigo-300"),
        ("Ética Profesional", "Proteger datos, credenciales y equipos con confidencialidad y transparencia.", "fa-fingerprint", "bg-slate-700 text-slate-200"),
        ("Orientación al Usuario", "Confirmar satisfacción, explicar prevención y garantizar una atención respetuosa.", "fa-user-check", "bg-teal-500/15 text-teal-400")
    ]
    cards = "      <!-- 12 Competencias Humanas Fundamentales -->\n      <div class=\"grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4 gap-5 mb-10\">\n"
    for title, desc, icon, color in soft_cards:
        cards += f'''        <div class="glass-panel rounded-2xl p-5 border border-slate-800/80 space-y-2.5"><div class="w-10 h-10 rounded-xl {color} flex items-center justify-center text-lg"><i class="fa-solid {icon}" aria-hidden="true"></i></div><h3 class="text-white font-bold text-sm">{title}</h3><p class="text-slate-400 text-xs leading-relaxed">{desc}</p></div>\n'''
    cards += "      </div>\n\n"
    text = text[:soft_start] + cards + text[soft_end:]

# Expand the technical-skills block.
tech_marker = "      <!-- Habilidades Técnicas Específicas para Diagnóstico y Reparación -->"
tech_start = text.find(tech_marker)
tech_end = text.find("    </section>", tech_start)
if tech_start >= 0 and tech_end >= 0:
    tech_cards = [
        ("Diagnóstico por Síntomas", "Recolectar evidencias, reproducir fallas y aplicar pruebas sistemáticas.", "fa-magnifying-glass", "bg-teal-500/15 text-teal-400"),
        ("Reparación de Hardware", "Intervenir componentes con seguridad, herramientas adecuadas y validación posterior.", "fa-screwdriver-wrench", "bg-amber-500/15 text-amber-400"),
        ("Migración a SSD", "Clonar datos, sustituir discos mecánicos y verificar integridad y arranque.", "fa-hard-drive", "bg-teal-500/15 text-teal-300"),
        ("Ampliación de RAM", "Comprobar compatibilidad DDR, capacidad máxima y estabilidad de memoria.", "fa-memory", "bg-emerald-500/15 text-emerald-400"),
        ("Diagnóstico de Fuente", "Medir voltajes, probar carga y descartar fallas en alimentación y cables.", "fa-plug-circle-bolt", "bg-yellow-500/15 text-yellow-300"),
        ("Diagnóstico de Tarjeta Madre", "Detectar cortos, condensadores, BIOS y puertos defectuosos.", "fa-microchip", "bg-purple-500/15 text-purple-400"),
        ("Reinstalación de Sistemas", "Instalar sistemas operativos limpios, controladores y actualizaciones críticas.", "fa-laptop-code", "bg-blue-500/15 text-blue-300"),
        ("Solución de Redes", "Diagnosticar DHCP, DNS, cableado, Wi-Fi y conectividad local.", "fa-network-wired", "bg-cyan-500/15 text-cyan-300"),
        ("Seguridad del Equipo", "Aplicar actualizaciones, antivirus, cifrado y políticas de contraseña.", "fa-lock", "bg-rose-500/15 text-rose-300"),
        ("Respaldo y Recuperación", "Crear copias, validar archivos y recuperar datos antes de intervenir.", "fa-cloud-arrow-up", "bg-slate-700 text-slate-200"),
        ("Gestión de Software", "Instalar, desinstalar y resolver incompatibilidades por licencia o versión.", "fa-boxes-packing", "bg-indigo-500/15 text-indigo-300"),
        ("Soporte Remoto Seguro", "Solicitar autorización, documentar acciones y proteger la sesión remota.", "fa-desktop", "bg-teal-500/15 text-teal-400")
    ]
    tech = "      <!-- 12 Competencias Técnicas para Diagnóstico y Reparación -->\n      <div class=\"glass-panel rounded-2xl p-6 sm:p-8 border border-teal-500/30 bg-teal-950/10 mb-10\"><h3 class=\"text-lg font-bold text-white mb-4 flex items-center gap-2\"><i class=\"fa-solid fa-screwdriver-wrench text-teal-400\"></i><span>Habilidades Técnicas para Resolver Fallas en Equipos</span></h3><div class=\"grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4 gap-4 text-xs\">\n"
    for title, desc, icon, color in tech_cards:
        tech += f'''        <div class="p-4 rounded-xl bg-slate-900/80 border border-slate-800 space-y-2"><div class="w-8 h-8 rounded-lg {color} flex items-center justify-center text-base"><i class="fa-solid {icon}" aria-hidden="true"></i></div><h4 class="font-bold text-white">{title}</h4><p class="text-slate-400 text-[11px] leading-relaxed">{desc}</p></div>\n'''
    tech += "      </div></div>\n\n"
    text = text[:tech_start] + tech + text[tech_end:]

index_path.write_text(text, encoding="utf-8")

# Purge GLPI from live source JavaScript files.
for js_path in (workspace / "js").glob("*.js"):
    source = js_path.read_text(encoding="utf-8")
    source = re.sub(r"(?i)GLPI", "Sistema de Tickets", source)
    js_path.write_text(source, encoding="utf-8")

print("Cambios aplicados")
