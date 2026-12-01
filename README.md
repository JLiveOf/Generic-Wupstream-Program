# Generic Wupstream Program

# Aviso oficial: Fin del desarrollo de Generic Wupstream Program

**1 de diciembre de 2026**

Lamento anunciar que el desarrollo de **Generic Wupstream Program** ha sido oficialmente descontinuado.

El motivo principal de esta decisión es la finalización del desarrollo de **WUP Stream** por parte de su creador original, ravensclawx. Dado que Generic Wupstream Program depende directamente de este proyecto para establecer la comunicación entre el Wii U GamePad y el ordenador, la discontinuación del software original limita considerablemente las posibilidades de continuar mejorando y ampliando sus funcionalidades.

Como consecuencia de esta decisión:

- No se desarrollarán nuevas versiones ni funcionalidades.
- Se dará por finalizado el mantenimiento activo del programa.
- No se garantizará la compatibilidad con futuras actualizaciones de los sistemas operativos.
- El proyecto permanecerá disponible como referencia para la comunidad, sin garantías de funcionamiento ni soporte técnico.

Generic Wupstream Program nació con el objetivo de dar una segunda vida al Wii U GamePad, aprovechando sus capacidades como dispositivo de transmisión multimedia y controlador para PC.

Quiero agradecer especialmente a ravensclawx por su trabajo en WUP Stream, sin el cual este proyecto no habría sido posible, así como a todas las personas que han utilizado, probado y apoyado el programa durante su desarrollo.

Aunque este proyecto llega a su fin, espero que el trabajo realizado pueda servir de inspiración para futuros proyectos dentro de la comunidad homebrew de Wii U.

**Gracias por haber formado parte de este proyecto.**

— JLiveOf



[English guide](README.en.md)

Conecta un Wii U GamePad WUP-010 a Windows por la red local. Envía la pantalla y el audio del PC al GamePad y usa sus controles como un mando Xbox 360 virtual.

El selector **Español / English** cambia el idioma de la app antes de conectar.

## Conectar

1. En el GamePad, abre el **Homebrew Menu**, conéctalo al Wi‑Fi desde **Settings** e instala **WUP Stream** desde la **App Store**. Si aún no tienes el menú, sigue la [guía del autor](https://github.com/ravensclawx/wup-homebrew#get-it). El método habitual usa una Wii U con Aroma y el firmware 7677 del GamePad.
2. Abre el **WUP Stream** oficial hasta que aparezca **Waiting for a Stream** y apunta la dirección IP. El GamePad y el PC deben estar en la misma red.
3. En Windows 10 u 11 x64 con .NET Framework 4.8 y [ViGEmBus](https://github.com/nefarius/ViGEmBus/releases/latest), ejecuta el instalador de [Releases](https://github.com/JLiveOf/Generic-Wupstream-Program/releases) o extrae el ZIP portátil. Abre **Generic Wupstream Program**, selecciona el monitor, introduce la IP del GamePad y pulsa **Conectar por IP**. Puedes dejar el campo vacío para buscar el GamePad por UDP 50001. Si Windows pide permiso para la búsqueda, selecciona la red privada.

El instalador en español e inglés instala la app para el usuario actual, crea un acceso en Inicio y añade una entrada de desinstalación. ViGEmBus se obtiene por separado. Cierra la app antes de actualizarla.

**Consejo de conexión.** Si tu PC tiene Wi-Fi, prueba a crear una red local para el GamePad en **Configuración → Red e Internet → Zona con cobertura inalámbrica móvil**. Elige compartir por Wi-Fi y conecta el GamePad a esa red desde **Homebrew Menu → Settings → Network → Wi-Fi**. Abre WUP Stream y usa en la app de PC la nueva IP que muestra el mando. Si el PC y el GamePad están cerca, este enlace directo puede reducir los cortes. [Guía de Microsoft](https://support.microsoft.com/es-es/windows/experience/connectivity-networking/use-your-windows-device-as-a-mobile-hotspot)

Si el enlace se interrumpe, la app suelta los controles, pausa el vídeo e intenta recuperar la sesión durante 20 segundos en la misma IP. Al volver el GamePad, el vídeo arranca con un fotograma clave. El vídeo empieza con un límite de 3,2 Mb/s y lo ajusta según las solicitudes de reenvío. La ventana muestra ambos valores durante la transmisión. El sonido también ocupa ancho de banda además del vídeo.

## Controles y multimedia

- **Enviar pantalla** captura el monitor seleccionado y mantiene su proporción en los 854 × 480 píxeles del GamePad. La captura funciona con aplicaciones normales y juegos en ventana o sin bordes. El escritorio seguro, el contenido protegido y algunos juegos a pantalla completa exclusiva pueden aparecer negros.
- Elige **FPS** (de 15 a 60 fps de captura) y **Calidad** antes de conectar. El emisor repite fotogramas para mantener el ritmo de la pantalla del GamePad. La calidad baja, media y alta limita el bitrate a 1,8, 3,2 y 5,5 Mb/s, respectivamente.
- Desactiva **Enviar pantalla** para que el GamePad muestre **Modo mando** sin capturar el escritorio.
- **Enviar audio del PC** copia el sonido de la salida predeterminada de Windows al GamePad. El audio sigue activo también en el PC. El volumen del GamePad se regula con su deslizador.
- **Táctil como ratón** activa clic izquierdo y arrastre con el lápiz o el dedo en la imagen del monitor. Se puede activar y desactivar durante la conexión. Está desactivado al iniciar la aplicación.
- **Probar vibración** activa el motor durante un tercio de segundo. Los juegos que usan la vibración del mando virtual también pueden activarlo. El selector **Brillo** ajusta la pantalla durante la conexión.
- **Usar micrófono** activa la recepción y el medidor de nivel del micrófono del GamePad. Para grabarlo, pulsa **Grabar WAV…** y elige el archivo antes de conectar. Se guarda en PCM mono a 48 kHz y se finaliza al desconectar.
- Para usar el micrófono en Discord, OBS u otra aplicación, instala [VB-CABLE](https://vb-audio.com/Cable/), activa **Usar micrófono** y **Enviar a VB-CABLE**, y selecciona **CABLE Output** como entrada en la otra aplicación. Mantén tus altavoces o auriculares como salida predeterminada de Windows para seguir enviando el audio del PC al GamePad.
- **Probar en Windows** abre el panel de mandos. Deja los sticks en reposo al conectar para que se calibren. De forma predeterminada, A, B, X e Y siguen las letras impresas. Activa **ABXY por posición Xbox** para intercambiar A/B y X/Y y que los botones coincidan con las posiciones de un mando Xbox. Puedes cambiarlo mientras juegas. **+** es Start, **−** es Back y **HOME** es Guide. La ventana muestra valores de acelerómetro y giroscopio para diagnóstico. El mando XInput solo transporta botones, sticks, gatillos y vibración.

La cámara, el NFC/Amiibo y el infrarrojo requieren soporte adicional en el software del GamePad. WUP Stream no transmite esos periféricos. El enlace usa UDP sin cifrar en la red local.

## Linux

La [guía de Linux en español](host/linux/README.md) cubre la captura en X11 y Wayland. [English guide](host/linux/README.en.md)

## Compilar y licencias

En Windows x64, instala .NET Framework 4.8, Git para Windows y un compilador MinGW-w64 x64 con Make, como [w64devkit](https://github.com/skeeto/w64devkit). Añade [NASM](https://www.nasm.us/) al PATH para compilar x264 con SIMD. Desde la raíz del código, ejecuta en PowerShell:

    .\host\windows\Build.ps1 -ToolchainBin 'C:\ruta\a\w64devkit\bin'

Los binarios aparecen en `build/windows`. La compilación de Windows exige x264 con SIMD porque, sin esa optimización, el codificador puede perder plazos y bloquear el decodificador del GamePad. El script obtiene la revisión fijada de x264, le aplica el parche DRH de wup-stream y verifica el hash del paquete Nefarius.ViGEm.Client. Si tu copia de Git Bash está en otra ubicación, indícala con `-GitBash`.

Para generar el instalador después de compilar la app, ejecuta `host/windows/BuildSetup.ps1` con [NSIS 3](https://nsis.sourceforge.io/Download) en el PATH o indica su compilador mediante `-MakeNsis`.

El cliente y las modificaciones de la biblioteca son GPL-3.0-or-later. Basado en [wup-stream de ravensclawx](https://github.com/ravensclawx/wup-stream/tree/790aef47a28146f01a535ab1afdc7990ddcb2dfb). El motor incluye [x264](https://github.com/mirror/x264/tree/b35605ace3ddf7c1a5d67a2eb553f034aef41d55) bajo licencia GPL. Nefarius.ViGEm.Client se distribuye bajo licencia MIT.
