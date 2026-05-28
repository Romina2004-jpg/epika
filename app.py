html_content = """<!DOCTYPE html>
<html lang="es" class="scroll-smooth">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>BrandHouse Marketing | Épika Executive Dashboard</title>
    
    <!-- Google Fonts: Playfair Display for Luxury Serif, Inter for modern UI Sans -->
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&family=Playfair+Display:wght@400;600;700&display=swap" rel="stylesheet">
    
    <!-- Tailwind CSS -->
    <script src="https://cdn.tailwindcss.com"></script>
    <script>
        tailwind.config = {
            theme: {
                extend: {
                    fontFamily: {
                        sans: ['Inter', 'sans-serif'],
                        serif: ['Playfair Display', 'serif'],
                    },
                    colors: {
                        gold: {
                            400: '#FBBF24',
                            500: '#D4AF37', // Luxury gold
                            600: '#B8860B'
                        },
                        brandhouse: {
                            dark: '#0f172a',
                            panel: '#1e293b',
                            accent: '#38bdf8'
                        }
                    }
                }
            }
        }
    </script>
    
    <!-- Chart.js -->
    <script src="https://cdn.jsdelivr.net/npm/chart.js"></script>
</head>
<body class="bg-brandhouse-dark text-slate-300 font-sans antialiased selection:bg-gold-500 selection:text-white">

    <!-- Navigation -->
    <nav class="fixed w-full z-50 bg-brandhouse-dark/90 backdrop-blur-md border-b border-slate-800">
        <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
            <div class="flex items-center justify-between h-20">
                <div class="flex items-center gap-3">
                    <div class="w-10 h-10 bg-gradient-to-br from-gold-400 to-gold-600 rounded-lg flex items-center justify-center text-white font-serif font-bold text-xl">BH</div>
                    <span class="font-bold text-xl tracking-wider text-white">BrandHouse <span class="text-slate-500 font-light">| Executive</span></span>
                </div>
                <div class="hidden md:block">
                    <div class="ml-10 flex items-baseline space-x-8">
                        <a href="#dashboard" class="hover:text-gold-400 px-3 py-2 rounded-md text-sm font-medium transition-colors">Dashboard</a>
                        <a href="#rankings" class="hover:text-gold-400 px-3 py-2 rounded-md text-sm font-medium transition-colors">Rankings</a>
                        <a href="#insights" class="hover:text-gold-400 px-3 py-2 rounded-md text-sm font-medium transition-colors">UX & Social</a>
                        <a href="#estrategias" class="text-brandhouse-dark bg-gold-500 hover:bg-gold-400 px-4 py-2 rounded-md text-sm font-bold transition-colors">Estrategias Épika</a>
                    </div>
                </div>
            </div>
        </div>
    </nav>

    <!-- Hero Section -->
    <header class="pt-32 pb-16 px-4 sm:px-6 lg:px-8 max-w-7xl mx-auto">
        <div class="text-center">
            <h2 class="text-gold-500 font-semibold tracking-wide uppercase text-sm mb-3">Scouting Competitivo Inmobiliario 2026</h2>
            <h1 class="text-5xl md:text-7xl font-serif font-bold text-white mb-6 leading-tight">Épika <br/><span class="text-slate-500">Market Intelligence</span></h1>
            <p class="mt-4 max-w-2xl text-lg text-slate-400 mx-auto">Análisis estratégico profundo de 13 desarrollos premium en Jalisco y Riviera Nayarit. Evaluando UX, posicionamiento digital, branding y amenazas para proyectar a Épika como líder de categoría.</p>
        </div>
    </header>

    <!-- KPI Cards -->
    <section id="dashboard" class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        <div class="grid grid-cols-1 md:grid-cols-4 gap-6">
            <div class="bg-brandhouse-panel rounded-2xl p-6 border border-slate-700/50 shadow-xl relative overflow-hidden group hover:border-gold-500/50 transition-all">
                <div class="absolute -right-6 -top-6 w-24 h-24 bg-blue-500/10 rounded-full blur-2xl group-hover:bg-blue-500/20 transition-all"></div>
                <p class="text-sm text-slate-400 font-medium mb-1">Competidores Analizados</p>
                <p class="text-4xl font-serif font-bold text-white">13</p>
                <p class="text-xs text-slate-500 mt-2">GDL, Zapopan, Puerto Vallarta</p>
            </div>
            <div class="bg-brandhouse-panel rounded-2xl p-6 border border-slate-700/50 shadow-xl relative overflow-hidden group hover:border-red-500/50 transition-all">
                <div class="absolute -right-6 -top-6 w-24 h-24 bg-red-500/10 rounded-full blur-2xl group-hover:bg-red-500/20 transition-all"></div>
                <p class="text-sm text-slate-400 font-medium mb-1">Mayor Amenaza Directa</p>
                <p class="text-2xl font-serif font-bold text-white mt-2">Scala Towers</p>
                <p class="text-xs text-red-400 mt-2 font-medium">Competencia frontal en C. Americana</p>
            </div>
            <div class="bg-brandhouse-panel rounded-2xl p-6 border border-slate-700/50 shadow-xl relative overflow-hidden group hover:border-gold-500/50 transition-all">
                <div class="absolute -right-6 -top-6 w-24 h-24 bg-gold-500/10 rounded-full blur-2xl group-hover:bg-gold-500/20 transition-all"></div>
                <p class="text-sm text-slate-400 font-medium mb-1">Mejor Branding (Benchmark)</p>
                <p class="text-2xl font-serif font-bold text-white mt-2">Vidrio Hábitat</p>
                <p class="text-xs text-gold-400 mt-2 font-medium">Silent Luxury & Sostenibilidad</p>
            </div>
            <div class="bg-brandhouse-panel rounded-2xl p-6 border border-slate-700/50 shadow-xl relative overflow-hidden group hover:border-green-500/50 transition-all">
                <div class="absolute -right-6 -top-6 w-24 h-24 bg-green-500/10 rounded-full blur-2xl group-hover:bg-green-500/20 transition-all"></div>
                <p class="text-sm text-slate-400 font-medium mb-1">Ventaja Épika</p>
                <p class="text-2xl font-serif font-bold text-white mt-2">25 Amenidades</p>
                <p class="text-xs text-green-400 mt-2 font-medium">Mayor volumen de servicios On-Demand</p>
            </div>
        </div>
    </section>

    <!-- Charts Section -->
    <section class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-12">
        <div class="grid grid-cols-1 lg:grid-cols-2 gap-8">
            <!-- Chart 1 -->
            <div class="bg-brandhouse-panel rounded-2xl p-8 border border-slate-700/50 shadow-xl">
                <h3 class="text-xl font-serif font-bold text-white mb-6">Distribución de Amenaza Competitiva</h3>
                <div class="relative h-64 w-full flex justify-center">
                    <canvas id="threatChart"></canvas>
                </div>
            </div>
            <!-- Chart 2 -->
            <div class="bg-brandhouse-panel rounded-2xl p-8 border border-slate-700/50 shadow-xl">
                <h3 class="text-xl font-serif font-bold text-white mb-6">Enfoque de Mercado (Posicionamiento)</h3>
                <div class="relative h-64 w-full">
                    <canvas id="marketChart"></canvas>
                </div>
            </div>
        </div>
    </section>

    <!-- Rankings Competitivos -->
    <section id="rankings" class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-16 border-t border-slate-800">
        <h2 class="text-3xl font-serif font-bold text-white mb-10"><span class="text-gold-500">Rankings</span> Competitivos</h2>
        <div class="grid grid-cols-1 md:grid-cols-3 gap-6">
            <div class="bg-brandhouse-panel p-6 rounded-2xl border-l-4 border-gold-500 shadow-lg">
                <div class="text-gold-500 mb-4">
                    <svg class="w-8 h-8" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9.75 17L9 20l-1 1h8l-1-1-.75-3M3 13h18M5 17h14a2 2 0 002-2V5a2 2 0 00-2-2H5a2 2 0 00-2 2v10a2 2 0 002 2z"></path></svg>
                </div>
                <h4 class="text-lg font-bold text-white mb-2">Mejor UX / Web Design</h4>
                <p class="text-2xl font-serif text-gold-400 mb-3">Épika</p>
                <p class="text-sm text-slate-400 leading-relaxed">One-page design limpio, segregación clara del funnel (Invertir/Habitar) y un sistema de captación constante pero orgánico.</p>
            </div>
            <div class="bg-brandhouse-panel p-6 rounded-2xl border-l-4 border-blue-500 shadow-lg">
                <div class="text-blue-500 mb-4">
                    <svg class="w-8 h-8" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 8c-1.657 0-3 .895-3 2s1.343 2 3 2 3 .895 3 2-1.343 2-3 2m0-8c1.11 0 2.08.402 2.599 1M12 8V7m0 1v8m0 0v1m0-1c-1.11 0-2.08-.402-2.599-1M21 12a9 9 0 11-18 0 9 9 0 0118 0z"></path></svg>
                </div>
                <h4 class="text-lg font-bold text-white mb-2">Propuesta de Inversión (ROI)</h4>
                <p class="text-2xl font-serif text-blue-400 mb-3">The Lighthouse</p>
                <p class="text-sm text-slate-400 leading-relaxed">Garantizan matemáticamente el ROI en web. Tienen el modelo Lock-Off más agresivo para captar capital pasivo rápidamente.</p>
            </div>
            <div class="bg-brandhouse-panel p-6 rounded-2xl border-l-4 border-purple-500 shadow-lg">
                <div class="text-purple-500 mb-4">
                    <svg class="w-8 h-8" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M7 4v16M17 4v16M3 8h4m10 0h4M3 12h18M3 16h4m10 0h4M4 20h16a1 1 0 001-1V5a1 1 0 00-1-1H4a1 1 0 00-1 1v14a1 1 0 001 1z"></path></svg>
                </div>
                <h4 class="text-lg font-bold text-white mb-2">Mejor Storytelling Cinematográfico</h4>
                <p class="text-2xl font-serif text-purple-400 mb-3">Amancay</p>
                <p class="text-sm text-slate-400 leading-relaxed">Venden un estilo de vida inalcanzable frente al mar mediante textos inmersivos y drones FPV de clase mundial.</p>
            </div>
        </div>
    </section>

    <!-- UX & Social Media Insights -->
    <section id="insights" class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-16 border-t border-slate-800">
        <h2 class="text-3xl font-serif font-bold text-white mb-10">Insights <span class="text-gold-500">Digitales & RRSS</span></h2>
        
        <div class="grid grid-cols-1 lg:grid-cols-2 gap-8">
            <!-- Redes Sociales -->
            <div class="bg-slate-800/50 rounded-2xl p-8 border border-slate-700">
                <h3 class="text-xl font-bold text-white mb-6 flex items-center gap-3">
                    <svg class="w-6 h-6 text-pink-500" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M13.828 10.172a4 4 0 00-5.656 0l-4 4a4 4 0 105.656 5.656l1.102-1.101m-.758-4.899a4 4 0 005.656 0l4-4a4 4 0 00-5.656-5.656l-1.1 1.1"></path></svg>
                    Social Media Trends 2026
                </h3>
                <ul class="space-y-4">
                    <li class="flex items-start gap-3">
                        <div class="mt-1 w-2 h-2 rounded-full bg-pink-500 shrink-0"></div>
                        <p class="text-sm text-slate-300"><strong>Muerte del Render Frío:</strong> El mercado ignora cuentas que parecen portafolios 3D. El contenido que convierte es humano, narrado en POV y dinámico (Reels).</p>
                    </li>
                    <li class="flex items-start gap-3">
                        <div class="mt-1 w-2 h-2 rounded-full bg-pink-500 shrink-0"></div>
                        <p class="text-sm text-slate-300"><strong>Hard Selling vs. Silent Luxury:</strong> Dos extremos ganan: El que vende matemáticas claras (Lock-off/Playas) y el que vende exclusividad silenciosa (Vidrio Hábitat).</p>
                    </li>
                    <li class="flex items-start gap-3">
                        <div class="mt-1 w-2 h-2 rounded-full bg-pink-500 shrink-0"></div>
                        <p class="text-sm text-slate-300"><strong>Saturación de Ads:</strong> En Instagram, la competencia orgánica es casi nula; el 90% del engagement de la competencia directa viene de pauta inyectada en Meta.</p>
                    </li>
                </ul>
            </div>
            
            <!-- UX/UI -->
            <div class="bg-slate-800/50 rounded-2xl p-8 border border-slate-700">
                <h3 class="text-xl font-bold text-white mb-6 flex items-center gap-3">
                    <svg class="w-6 h-6 text-cyan-500" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9.75 17L9 20l-1 1h8l-1-1-.75-3M3 13h18M5 17h14a2 2 0 002-2V5a2 2 0 00-2-2H5a2 2 0 00-2 2v10a2 2 0 002 2z"></path></svg>
                    UX / UI Web Experience
                </h3>
                <ul class="space-y-4">
                    <li class="flex items-start gap-3">
                        <div class="mt-1 w-2 h-2 rounded-full bg-cyan-500 shrink-0"></div>
                        <p class="text-sm text-slate-300"><strong>Opacidad de Precios:</strong> El 80% de la competencia oculta precios. Gran fricción para el inversionista joven que busca velocidad. Mostrar "Desde $X MDP" filtra leads basura.</p>
                    </li>
                    <li class="flex items-start gap-3">
                        <div class="mt-1 w-2 h-2 rounded-full bg-cyan-500 shrink-0"></div>
                        <p class="text-sm text-slate-300"><strong>Bottom-Sheet Forms:</strong> Tendencia absoluta en captura Mobile. Formularios anclados al fondo de la pantalla para evitar abandono durante el scroll.</p>
                    </li>
                    <li class="flex items-start gap-3">
                        <div class="mt-1 w-2 h-2 rounded-full bg-cyan-500 shrink-0"></div>
                        <p class="text-sm text-slate-300"><strong>Falta de Foco en Landing:</strong> La competencia mezcla al usuario final y al inversionista. Épika lo resuelve maravillosamente con su filtro dual inicial.</p>
                    </li>
                </ul>
            </div>
        </div>
    </section>

    <!-- Estrategias Diferenciadoras -->
    <section id="estrategias" class="py-20 bg-black relative overflow-hidden border-t border-slate-800">
        <!-- Deco -->
        <div class="absolute top-0 left-1/2 -translate-x-1/2 w-full h-full max-w-4xl opacity-30 pointer-events-none">
            <div class="absolute inset-0 bg-gradient-to-r from-transparent via-gold-500/10 to-transparent blur-3xl"></div>
        </div>
        
        <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 relative z-10">
            <div class="text-center mb-16">
                <h2 class="text-sm font-bold tracking-widest text-gold-500 uppercase mb-3">BrandHouse Strategy Proposal</h2>
                <h3 class="text-4xl md:text-5xl font-serif font-bold text-white mb-4">Playbook Diferenciador 2026</h3>
                <p class="text-slate-400 max-w-2xl mx-auto">Tácticas Premium diseñadas para perfiles HENRYs, Nómadas Digitales y capital patrimonial. Posicionamiento <em>Quiet Luxury</em> y tecnología inmersiva.</p>
            </div>

            <div class="grid grid-cols-1 md:grid-cols-2 gap-10">
                <!-- Strategy 1 -->
                <div class="group bg-gradient-to-b from-slate-800 to-slate-900 p-8 rounded-3xl border border-slate-700 hover:border-gold-500/50 transition-all duration-300 hover:-translate-y-1 shadow-2xl">
                    <div class="w-12 h-12 bg-slate-800 rounded-full flex items-center justify-center border border-gold-500/30 mb-6 text-gold-400 group-hover:scale-110 transition-transform">
                        <svg class="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M7 4v16M17 4v16M3 8h4m10 0h4M3 12h18M3 16h4m10 0h4M4 20h16a1 1 0 001-1V5a1 1 0 00-1-1H4a1 1 0 00-1 1v14a1 1 0 001 1z"></path></svg>
                    </div>
                    <h4 class="text-2xl font-serif font-bold text-white mb-3">"Cinematic A24" Mini-Docs</h4>
                    <p class="text-slate-400 mb-6 text-sm leading-relaxed">Micro-documentales de 60s con estética de cine independiente (grano fílmico, color moody). No venden el departamento, cuentan la historia de un residente viviendo la cultura bohemia de la Americana.</p>
                    <div class="flex items-center gap-4 text-xs font-medium text-slate-300">
                        <span class="bg-slate-800 px-3 py-1 rounded-full border border-slate-600">Impacto: Brand Equity</span>
                        <span class="bg-slate-800 px-3 py-1 rounded-full border border-slate-600">IG Reels / YouTube</span>
                    </div>
                </div>

                <!-- Strategy 2 -->
                <div class="group bg-gradient-to-b from-slate-800 to-slate-900 p-8 rounded-3xl border border-slate-700 hover:border-gold-500/50 transition-all duration-300 hover:-translate-y-1 shadow-2xl">
                    <div class="w-12 h-12 bg-slate-800 rounded-full flex items-center justify-center border border-gold-500/30 mb-6 text-gold-400 group-hover:scale-110 transition-transform">
                        <svg class="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 19v-6a2 2 0 00-2-2H5a2 2 0 00-2 2v6a2 2 0 002 2h2a2 2 0 002-2zm0 0V9a2 2 0 012-2h2a2 2 0 012 2v10m-6 0a2 2 0 002 2h2a2 2 0 002-2m0 0V5a2 2 0 012-2h2a2 2 0 012 2v14a2 2 0 01-2 2h-2a2 2 0 01-2-2z"></path></svg>
                    </div>
                    <h4 class="text-2xl font-serif font-bold text-white mb-3">Simulador ROI "OLED Dark"</h4>
                    <p class="text-slate-400 mb-6 text-sm leading-relaxed">Simulador financiero web interactivo con UI de lujo (deslizadores de cristal, tipografía suiza). Transforma la matemática aburrida en un juego donde el usuario proyecta su Yield y plusvalía en tiempo real.</p>
                    <div class="flex items-center gap-4 text-xs font-medium text-slate-300">
                        <span class="bg-slate-800 px-3 py-1 rounded-full border border-slate-600">Impacto: Captación Leads</span>
                        <span class="bg-slate-800 px-3 py-1 rounded-full border border-slate-600">Web UX / Frontend</span>
                    </div>
                </div>

                <!-- Strategy 3 -->
                <div class="group bg-gradient-to-b from-slate-800 to-slate-900 p-8 rounded-3xl border border-slate-700 hover:border-gold-500/50 transition-all duration-300 hover:-translate-y-1 shadow-2xl">
                    <div class="w-12 h-12 bg-slate-800 rounded-full flex items-center justify-center border border-gold-500/30 mb-6 text-gold-400 group-hover:scale-110 transition-transform">
                        <svg class="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 18h.01M8 21h8a2 2 0 002-2V5a2 2 0 00-2-2H8a2 2 0 00-2 2v14a2 2 0 002 2z"></path></svg>
                    </div>
                    <h4 class="text-2xl font-serif font-bold text-white mb-3">"Future Self" FOMO Drops</h4>
                    <p class="text-slate-400 mb-6 text-sm leading-relaxed">Gamificación de la preventa imitando el modelo de *Sneakers/Supreme*. Venta de unidades o paquetes específicos habilitados solo por 24h, anunciados mediante listas Close Friends exclusivas de WhatsApp.</p>
                    <div class="flex items-center gap-4 text-xs font-medium text-slate-300">
                        <span class="bg-slate-800 px-3 py-1 rounded-full border border-slate-600">Impacto: Conversión Urgencia</span>
                        <span class="bg-slate-800 px-3 py-1 rounded-full border border-slate-600">Social + CRM</span>
                    </div>
                </div>

                <!-- Strategy 4 -->
                <div class="group bg-gradient-to-b from-slate-800 to-slate-900 p-8 rounded-3xl border border-slate-700 hover:border-gold-500/50 transition-all duration-300 hover:-translate-y-1 shadow-2xl">
                    <div class="w-12 h-12 bg-slate-800 rounded-full flex items-center justify-center border border-gold-500/30 mb-6 text-gold-400 group-hover:scale-110 transition-transform">
                        <svg class="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15 15l-2 5L9 9l11 4-5 2zm0 0l5 5M7.188 2.239l.777 2.897M5.136 7.965l-2.898-.777M13.95 4.05l-2.122 2.122m-5.657 5.656l-2.12 2.122"></path></svg>
                    </div>
                    <h4 class="text-2xl font-serif font-bold text-white mb-3">Scrollytelling 3D Web</h4>
                    <p class="text-slate-400 mb-6 text-sm leading-relaxed">Eliminar el scroll tradicional por una navegación cinemática WebGL. Al bajar, el edificio gira y se deshace por capas, revelando pisos y amenidades. La web se percibe como tecnología Silicon Valley.</p>
                    <div class="flex items-center gap-4 text-xs font-medium text-slate-300">
                        <span class="bg-slate-800 px-3 py-1 rounded-full border border-slate-600">Impacto: Estatus Percibido</span>
                        <span class="bg-slate-800 px-3 py-1 rounded-full border border-slate-600">Web Development (Three.js)</span>
                    </div>
                </div>
            </div>
        </div>
    </section>

    <!-- Footer -->
    <footer class="bg-brandhouse-dark border-t border-slate-800 py-8 text-center">
        <p class="text-slate-500 text-sm">Dashboard Estratégico generado para <strong>BrandHouse Marketing</strong>. <br/>Diseño y UX Intelligence 2026.</p>
    </footer>

    <!-- Chart.js Scripts -->
    <script>
        // Configuración Global Chart.js
        Chart.defaults.color = '#94a3b8';
        Chart.defaults.font.family = 'Inter, sans-serif';

        // Gráfica de Amenaza Competitiva
        const ctxThreat = document.getElementById('threatChart').getContext('2d');
        new Chart(ctxThreat, {
            type: 'doughnut',
            data: {
                labels: ['Alta (Scala, The Lighthouse, etc.)', 'Media (Vidrio, Duet, etc.)', 'Baja (Amancay)'],
                datasets: [{
                    data: [5, 6, 1], // Aproximación según datos del Excel
                    backgroundColor: [
                        '#ef4444', // Red 500
                        '#f59e0b', // Amber 500
                        '#22c55e'  // Green 500
                    ],
                    borderWidth: 0,
                    hoverOffset: 4
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                plugins: {
                    legend: {
                        position: 'bottom',
                        labels: { padding: 20, color: '#e2e8f0' }
                    }
                },
                cutout: '75%'
            }
        });

        // Gráfica de Enfoque de Mercado
        const ctxMarket = document.getElementById('marketChart').getContext('2d');
        new Chart(ctxMarket, {
            type: 'bar',
            data: {
                labels: ['Inversionista Puro', 'Lifestyle / Nómada', 'Patrimonial (Familias)', 'Mixto (Habitar/Rent)'],
                datasets: [{
                    label: 'Cantidad de Competidores',
                    data: [4, 3, 2, 3], // Aproximación
                    backgroundColor: '#D4AF37', // Gold 500
                    borderRadius: 6,
                    borderWidth: 0
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                plugins: {
                    legend: { display: false }
                },
                scales: {
                    y: {
                        beginAtZero: true,
                        grid: { color: '#334155', drawBorder: false }, // Slate 700
                        ticks: { stepSize: 1 }
                    },
                    x: {
                        grid: { display: false, drawBorder: false }
                    }
                }
            }
        });
    </script>
</body>
</html>
"""
with open("/mnt/data/BrandHouse_Epika_Dashboard.html", "w") as file:
    file.write(html_content)
print("file_generated:/mnt/data/BrandHouse_Epika_Dashboard.html")