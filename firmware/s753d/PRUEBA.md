# S753D — diagnóstico

S753D = Alpha 7.53 + trampas (`udf`) en 21 tramos de código del stock que nuestras modificaciones ya no usan (2 648 B; sobre todo el modo de prueba de fábrica que quitó `factcut`). Si algo ejecuta uno de esos tramos, la caja negra lo congela con su PC y Save parpadea en violeta tras el reinicio.

**Qué hacer:** usar el aparato con normalidad unas horas (todo funciona como en la Alpha 7.53, deshacer incluido), y sobre todo lo que toca la tarjeta y el USB:
- cambiar de pack, cargar y guardar proyectos, guardar patches;
- capturar un sample (Master FX pad 32) y guardarlo;
- copiar con la app de la tarjeta por USB y, si se usa, una sesión de Components;
- encender y apagar varias veces.

Después: `python tools/bbread.py` (caja negra). Vacía = los 2,6 KB se pueden reutilizar (sitio para el bombo y la fuente metálica del VA-drum). Con un registro: ese tramo está vivo y se queda fuera.

Tramos: `tools/build_s753d.py` (`RUNS53`); ninguno alcanzable en `fullwalk` con las raíces del arranque (`prel=True`). Emulación: `emu_undo.py` y `emu_patrev.py` pasan sobre S753D.
