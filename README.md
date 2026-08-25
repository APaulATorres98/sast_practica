Análisis Estático de Seguridad con SAST

Repositorio base para la sesión práctica de Detección de Vulnerabilidades en Código (*Static Application Security Testing*). El objetivo de este taller es comprender los fundamentos teóricos del análisis estático, integrarlo en la cultura *Shift-Left* y aplicar una herramienta real para detectar y corregir fallas de seguridad.

Fase 1: Investigación Teórica por Equipos
Antes de pasar al código, cada equipo debe investigar y documentar brevemente lo siguiente:
1. Comparativa de herramientas: Investiguen y contrasten dos soluciones SAST del mercado. Consideren aspectos como:
   * Tipo de análisis (si busca por patrones, taint analysis, etc.).
   * Integración en plataformas de CI/CD (GitHub/GitLab).
   * Tasas de falsos positivos y facilidad de uso.
2. Definición de Shift-Left: Expliquen con sus propias palabras por qué es importante encontrar vulnerabilidades en etapas tempranas del desarrollo en lugar de hacerlo en producción.

Fase 2: Laboratorio Práctico
1. Clonar el repositorio.
2. Configurar el entorno de trabajo (Recomendado)
Creen y activen un entorno virtual de Python para mantener ordenadas las dependencias.
3. Instalar dependencias del proyecto
Instalen los paquetes necesarios para que la aplicación funcione
4. Instalar la herramienta SAST de su preferencia
Instalen el analizador estático de seguridad en su entorno.
5. Ejecutar el escaneo de seguridad.

**Entregables**
1. Marco Teórico: La tabla comparativa de herramientas SAST y la explicación de Shift-Left (Fase 1).
2. Matriz de hallazgos: Las vulnerabilidades detectadas por herramienta SAST en el código base (código de error, archivo y nivel de severidad).
3. Evidencia: Captura de pantalla de la terminal mostrando el reporte de errores antes de modificar el código.
5. Remediación: El código corregido de al menos dos vulnerabilidades clave, junto con una nueva ejecución de Bandit que compruebe un reporte limpio ($0$ vulnerabilidades críticas).
