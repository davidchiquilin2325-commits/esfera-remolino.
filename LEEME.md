# Esfera Remolino – Pixel Watch 3

Esfera en Watch Face Format (formato oficial de Wear OS, v2). Se edita desde el reloj
(mantén pulsada la esfera → Personalizar):

- **Color**: Lavanda, Menta, Coral, Ámbar, Hielo, Rosa, Blanco y rojo
- **Fondo**: Remolino, Rayos o Negro liso
- **Manecillas**: Cápsula, Sólidas o Finas
- **Segundero**: sí / no
- **2 widgets** (arriba y abajo): pasos, pulso, batería, tiempo, Gemini, temporizador…

En modo siempre activo (AOD) el fondo se atenúa y el segundero se oculta para ahorrar batería.

## 1. Compilar (sin instalar nada en el PC)
1. Crea un repositorio en github.com y sube todo el contenido de esta carpeta.
2. Pestaña **Actions** → "Compilar esfera" → se ejecuta solo (o pulsa *Run workflow*).
3. Al terminar (~3 min) descarga el artefacto **EsferaRemolino-apk** (zip con el .apk).

Alternativa: abrir la carpeta con Android Studio → Build → Build APK.

## 2. Instalar en el reloj
1. Reloj: Ajustes → Sistema → Información → pulsa 7 veces "Número de compilación".
2. Ajustes → Opciones de desarrollador → activa **Depuración por ADB** y **Depurar por Wi‑Fi**
   (reloj y móvil en la misma wifi). Apunta la IP:puerto que aparece.
3. Desde el móvil Android con la app **Wear Installer 2** o **Bugjaeger**: conecta a esa IP
   y elige el .apk. Desde PC: `adb connect IP:PUERTO` y `adb install app-release.apk`.
4. En el reloj: mantén pulsada la esfera actual → desliza hasta **Esfera Remolino**.

## Cambiar cosas
- Colores: `app/src/main/res/raw/watchface.xml`, bloque `ColorConfiguration`
  (cada opción lleva 4 colores: fondo, horaria, minutero, segundero/widgets).
- Gráficos: `scripts/assets.py` regenera los PNG.
