// ===== CONFIGURACIÓN DE REVEAL.JS =====

document.addEventListener('DOMContentLoaded', function() {
    
    // Inicializar Reveal.js con configuraciones personalizadas
    Reveal.initialize({
        // Configuraciones básicas
        hash: true,
        slideNumber: 'c/t', // Formato: slide actual / total slides
        width: "100%",
        height: "100%",
        center: true,
        
        // Configuraciones de navegación
        controls: true,
        controlsBackArrows: 'faded',
        progress: true,
        keyboard: true,
        overview: true,
        touch: true,
        loop: false,
        
        // Configuraciones de presentación
        transition: 'slide', // none/fade/slide/convex/concave/zoom
        transitionSpeed: 'default', // default/fast/slow
        backgroundTransition: 'fade',
        
        // Configuraciones de tiempo
        autoSlide: 0, // 0 = no auto advance
        autoSlideStoppable: true,
        
        // Configuraciones de fragmentos
        fragments: true,
        fragmentInURL: false,
        
        // Configuraciones de vista
        viewDistance: 3,
        mobileViewDistance: 2,
        
        // Configuraciones de historia
        history: true,
        
        // Configuraciones de matemáticas (si se usan fórmulas)
        math: {
            mathjax: 'https://cdnjs.cloudflare.com/ajax/libs/mathjax/2.7.0/MathJax.js',
            config: 'TeX-AMS_HTML-full'
        },
        
        // Configuraciones de plugins
        plugins: []
    });
    
    // ===== FUNCIONES PERSONALIZADAS =====
    
    // Función para agregar animaciones a elementos
    function addAnimations() {
        const elements = document.querySelectorAll('.fade-in, .slide-in-left');
        elements.forEach(element => {
            element.style.opacity = '0';
        });
    }
    
    // Función para mostrar elementos con animación cuando se navega a un slide
    function animateSlideElements(event) {
        const currentSlide = event.currentSlide;
        const animatedElements = currentSlide.querySelectorAll('.fade-in, .slide-in-left');
        
        animatedElements.forEach((element, index) => {
            setTimeout(() => {
                element.style.opacity = '1';
                element.classList.add('animated');
            }, index * 200);
        });
    }
    
    // Función para destacar código
    function highlightCode() {
        const codeElements = document.querySelectorAll('code');
        codeElements.forEach(element => {
            element.classList.add('hljs');
        });
    }
    
    // Función para agregar efectos hover a las tarjetas de métricas
    function addMetricCardEffects() {
        const metricCards = document.querySelectorAll('.metric-card');
        metricCards.forEach(card => {
            card.addEventListener('mouseenter', function() {
                this.style.transform = 'translateY(-10px) scale(1.02)';
            });
            
            card.addEventListener('mouseleave', function() {
                this.style.transform = 'translateY(0) scale(1)';
            });
        });
    }
    
    // Función para agregar efectos a las imágenes
    function addImageEffects() {
        const images = document.querySelectorAll('.img-slide');
        images.forEach(img => {
            // Agregar efecto de zoom al hacer clic
            img.addEventListener('click', function() {
                if (this.style.transform === 'scale(1.5)') {
                    this.style.transform = 'scale(1)';
                    this.style.zIndex = 'auto';
                    this.style.position = 'relative';
                } else {
                    this.style.transform = 'scale(1.5)';
                    this.style.zIndex = '1000';
                    this.style.position = 'relative';
                }
            });
            
            // Agregar cursor pointer
            img.style.cursor = 'pointer';
            
            // Agregar título para indicar que es clickeable
            img.title = 'Haz clic para ampliar/reducir';
        });
    }
    
    // Función para agregar contador de slides personalizado
    function addSlideCounter() {
        const counter = document.createElement('div');
        counter.id = 'slide-counter';
        counter.style.cssText = `
            position: fixed;
            bottom: 20px;
            right: 20px;
            background: rgba(44, 62, 80, 0.8);
            color: white;
            padding: 10px 15px;
            border-radius: 20px;
            font-size: 14px;
            font-weight: 600;
            z-index: 1000;
            backdrop-filter: blur(10px);
        `;
        document.body.appendChild(counter);
        
        function updateCounter() {
            const indices = Reveal.getIndices();
            const totalSlides = Reveal.getTotalSlides();
            counter.textContent = `${indices.h + 1} / ${totalSlides}`;
        }
        
        // Actualizar contador al cambiar slide
        Reveal.on('slidechanged', updateCounter);
        updateCounter(); // Inicializar
    }
    
    // Función para agregar navegación con teclado mejorada
    function addKeyboardNavigation() {
        document.addEventListener('keydown', function(event) {
            switch(event.key) {
                case 'h':
                case 'H':
                    // Mostrar ayuda de teclado
                    showKeyboardHelp();
                    break;
                case 'f':
                case 'F':
                    // Toggle fullscreen
                    toggleFullscreen();
                    break;
                case 'p':
                case 'P':
                    // Modo presentador (si está disponible)
                    if (event.shiftKey) {
                        window.open(window.location.href + '?print-pdf', '_blank');
                    }
                    break;
            }
        });
    }
    
    // Función para mostrar ayuda de teclado
    function showKeyboardHelp() {
        const helpContent = `
            <div style="background: white; padding: 30px; border-radius: 10px; box-shadow: 0 10px 30px rgba(0,0,0,0.3); max-width: 500px;">
                <h3 style="margin-top: 0; color: #2c3e50;">Atajos de Teclado</h3>
                <ul style="list-style: none; padding: 0;">
                    <li><strong>→ / ↓:</strong> Siguiente slide</li>
                    <li><strong>← / ↑:</strong> Slide anterior</li>
                    <li><strong>Espacio:</strong> Siguiente slide</li>
                    <li><strong>ESC:</strong> Vista general</li>
                    <li><strong>F:</strong> Pantalla completa</li>
                    <li><strong>H:</strong> Mostrar esta ayuda</li>
                    <li><strong>Shift + P:</strong> Modo impresión</li>
                </ul>
                <button onclick="closeHelp()" style="background: #3498db; color: white; border: none; padding: 10px 20px; border-radius: 5px; cursor: pointer; margin-top: 15px;">Cerrar</button>
            </div>
        `;
        
        const overlay = document.createElement('div');
        overlay.id = 'keyboard-help';
        overlay.style.cssText = `
            position: fixed;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            background: rgba(0,0,0,0.8);
            display: flex;
            justify-content: center;
            align-items: center;
            z-index: 10000;
        `;
        overlay.innerHTML = helpContent;
        document.body.appendChild(overlay);
        
        // Función global para cerrar ayuda
        window.closeHelp = function() {
            document.body.removeChild(overlay);
            delete window.closeHelp;
        };
        
        // Cerrar con ESC o click fuera
        overlay.addEventListener('click', function(e) {
            if (e.target === overlay) {
                window.closeHelp();
            }
        });
        
        document.addEventListener('keydown', function escapeHandler(e) {
            if (e.key === 'Escape') {
                if (document.getElementById('keyboard-help')) {
                    window.closeHelp();
                }
                document.removeEventListener('keydown', escapeHandler);
            }
        });
    }
    
    // Función para toggle fullscreen
    function toggleFullscreen() {
        if (!document.fullscreenElement) {
            document.documentElement.requestFullscreen().catch(err => {
                console.log('Error al activar pantalla completa:', err);
            });
        } else {
            document.exitFullscreen();
        }
    }
    
    // Función para agregar indicador de progreso personalizado
    function addProgressIndicator() {
        const progressBar = document.createElement('div');
        progressBar.id = 'custom-progress';
        progressBar.style.cssText = `
            position: fixed;
            bottom: 0;
            left: 0;
            height: 4px;
            background: linear-gradient(to right, #3498db, #2c3e50);
            z-index: 1000;
            transition: width 0.3s ease;
            width: 0%;
        `;
        document.body.appendChild(progressBar);
        
        function updateProgress() {
            const indices = Reveal.getIndices();
            const totalSlides = Reveal.getTotalSlides();
            const progress = ((indices.h + 1) / totalSlides) * 100;
            progressBar.style.width = progress + '%';
        }
        
        Reveal.on('slidechanged', updateProgress);
        updateProgress();
    }
    
    // ===== EVENT LISTENERS =====
    
    // Cuando Reveal.js está listo
    Reveal.on('ready', function() {
        console.log('Presentación lista');
        addAnimations();
        highlightCode();
        addMetricCardEffects();
        addImageEffects();
        addSlideCounter();
        addKeyboardNavigation();
        addProgressIndicator();
    });
    
    // Cuando cambia el slide
    Reveal.on('slidechanged', function(event) {
        animateSlideElements(event);
        
        // Log para debug (opcional)
        console.log('Slide actual:', event.indexh + 1);
    });
    
    // Cuando se carga un fragmento
    Reveal.on('fragmentshown', function(event) {
        console.log('Fragmento mostrado:', event.fragment);
    });
    
    // ===== FUNCIONES UTILITARIAS =====
    
    // Función para smooth scroll (si se necesita)
    function smoothScroll(target) {
        document.querySelector(target).scrollIntoView({
            behavior: 'smooth'
        });
    }
    
    // Función para formatear números (útil para métricas)
    function formatNumber(num) {
        return new Intl.NumberFormat('es-CO').format(num);
    }
    
    // Función para copiar al portapapeles
    function copyToClipboard(text) {
        navigator.clipboard.writeText(text).then(function() {
            console.log('Copiado al portapapeles: ' + text);
        }).catch(function(err) {
            console.error('Error al copiar: ', err);
        });
    }
    
    // ===== DATOS Y MÉTRICAS DINÁMICAS =====
    
    // Objeto con los datos del proyecto (opcional para actualización dinámica)
    const projectData = {
        cobertura: 70,
        instituciones_urbanas: 49.1,
        instituciones_rurales: 57.5,
        ancho_banda_urbana: 27.78,
        ancho_banda_rural: 9.74,
        costo_total: 896,
        costo_urbana: 569,
        costo_rural: 327
    };
    
    // Función para actualizar métricas dinámicamente (opcional)
    function updateMetrics(data) {
        Object.keys(data).forEach(key => {
            const element = document.querySelector(`[data-metric="${key}"]`);
            if (element) {
                element.textContent = formatNumber(data[key]);
            }
        });
    }
    
    // Mensaje de bienvenida en consola
    console.log('%c🎯 Presentación del Proyecto de Brecha Digital en Caldas', 'color: #3498db; font-size: 16px; font-weight: bold;');
    console.log('%cPresiona H para ver los atajos de teclado disponibles', 'color: #2c3e50; font-size: 12px;');
    
});

// ===== FUNCIONES GLOBALES EXPORTADAS =====

// Función para ir a slide específico
window.goToSlide = function(h, v = 0) {
    Reveal.slide(h, v);
};

// Función para obtener datos del proyecto
window.getProjectData = function() {
    return projectData;
};

// Función para exportar la presentación (placeholder)
window.exportPresentation = function() {
    window.print();
};
