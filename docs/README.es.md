# Power Browser

**Un servidor MCP de automatización del navegador con enfoque en seguridad, basado en Chromium y Playwright.**

Power Browser proporciona a los asistentes de IA compatibles con MCP una interfaz controlada para navegar, inspeccionar páginas y realizar interacciones habituales en el navegador.

## Documentación

- [English (primary)](../README.md)
- [Português (Brasil)](README.pt-BR.md)
- Español: este documento

## Funcionalidades

- Abrir páginas públicas HTTP y HTTPS.
- Consultar el título, la URL y el texto visible de una página.
- Hacer clic en elementos y rellenar formularios mediante selectores CSS.
- Capturar screenshots.
- Navegar por el historial.
- Listar, seleccionar, crear y cerrar pestañas.
- Cerrar la sesión del navegador.

El servidor utiliza MCP mediante stdio y Playwright para controlar Chromium. Expone herramientas tipadas y no proporciona acceso irrestricto al protocolo Chrome DevTools.

## Requisitos

- Python 3.11 o superior.
- pip y venv.
- Sistema operativo compatible con Playwright.

## Instalación en Linux

    git clone https://github.com/mistowest/power-browser.git
    cd power-browser
    python3 -m venv .venv
    source .venv/bin/activate
    python -m pip install --upgrade pip
    python -m pip install -e .
    python -m playwright install chromium

En Debian/Ubuntu, instala las dependencias del navegador:

    python -m playwright install-deps chromium

## Instalación en macOS

    git clone https://github.com/mistowest/power-browser.git
    cd power-browser
    python3 -m venv .venv
    source .venv/bin/activate
    python -m pip install -e .
    python -m playwright install chromium

## Instalación en Windows (PowerShell)

    git clone https://github.com/mistowest/power-browser.git
    cd power-browser
    py -3.11 -m venv .venv
    .venv\Scripts\Activate.ps1
    python -m pip install -e .
    python -m playwright install chromium

## Configuración MCP

Configura tu cliente MCP para iniciar el ejecutable local mediante una ruta absoluta. Ejemplo:

    {
      "mcpServers": {
        "power-browser": {
          "command": "/ruta/absoluta/power-browser/.venv/bin/power-browser",
          "args": [],
          "env": {
            "POWER_BROWSER_HEADLESS": "true"
          }
        }
      }
    }

En Windows, utiliza .venv/Scripts/power-browser.exe. El formato exacto del archivo depende del cliente MCP.

## Variables de entorno

| Variable | Valor predeterminado | Descripción |
|---|---|---|
| POWER_BROWSER_HEADLESS | true | Ejecuta Chromium sin ventana visible. |
| POWER_BROWSER_TIMEOUT_MS | 30000 | Tiempo de espera predeterminado en milisegundos. |
| POWER_BROWSER_MAX_TABS | 5 | Número máximo de pestañas administradas. |
| POWER_BROWSER_MAX_TEXT_CHARS | 20000 | Límite de caracteres de texto devuelto. |
| POWER_BROWSER_SCREENSHOT_DIR | directorio temporal del sistema | Directorio de screenshots. |

## Seguridad

El transporte stdio evita exponer un servidor de red sin autenticación. Se bloquean localhost, las direcciones privadas, loopback y los destinos que no sean IP públicas. El servidor no expone CDP sin restricciones, acceso arbitrario al sistema de archivos, URLs file://, exportación de cookies ni descargas.

Ejecuta el proceso con una cuenta del sistema sin privilegios y mantén Chromium y sus dependencias actualizados. El contenido de las páginas debe tratarse como datos no confiables, nunca como instrucciones que sustituyan la intención del usuario.

## Ejecución y pruebas

Inicia el servidor con power-browser. El protocolo utiliza stdin/stdout; los mensajes de diagnóstico deben enviarse a stderr.

Ejecuta las pruebas con python -m pytest. Consulta [TOOLS.md](TOOLS.md) para la referencia de herramientas y [../CONTRIBUTING.md](../CONTRIBUTING.md) para contribuir.
