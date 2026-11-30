# S752D2 (diagnóstico) = S752D + centinelas en la memoria compartida del DSP y en la RAM del ARM

| Fichero | SHA-256 del `.syx` | Marca |
|---|---|---|
| `firmware/s752d2/circuittracks-4486-S752D2.syx` | `d26774a659fb6946d530653602004bf829f152d6a6da1d03b4ea55628d8a4c0e` | `S752D2` |

**Para qué:** el mapa de S752D (2026-11-26: A al encender, B tras usarlo con el pack más grande, C tras apagar) dejó a cero `$030900-$0356FF` y `$035800-$036FFF` de la memoria compartida del DSP (≈ 26 K palabras) y `0x2000B500-0x2000C2FF` de la RAM del ARM. A cero no distingue «borrado al arrancar y sin usar» de «se usa de vez en cuando». Esta build deja escribir ahí unos centinelas y volver a mirarlos tras un buen rato de uso.

**Qué hace:** lo de S752D y, por USB, dos órdenes más de `rdiag`: **21** = la copia por bloques del sampler de `Y:origen` a `Y:destino` (hasta 127 palabras por petición, bajo el semáforo del servicio del DSP) y **16 / 17** (`rfill` / `rchk`) = centinelas en la RAM del ARM. **Escribe la memoria compartida del DSP (nunca la tarjeta ni la flash)**; si esa memoria la usara alguien, el sonido podría fallar hasta apagar. Como la 7.52, se instala en modo bootloader.

## Qué probar
1. Instala S752D2 en modo bootloader, enciende y carga el pack más grande.
2. `python tools/sharedmap.py fill` (copia samples del pack, `Y:$580000…`, sobre `$030A00-$0356FF` y `$035800-$036FFF`, y los lee).
3. Usa el aparato un buen rato (como en S752D; mejor con los motores del sinte propio, Sample Rec, el Glitch y cambios de pack).
4. Sin apagar: `python tools/sharedmap.py check` → `build/sharedmap_fill.txt`: KEPT = nadie lo ha escrito; OVERWRITTEN = en uso; KEPT(weak) = el centinela tenía más de la mitad de ceros.

## Verificación en emulación
- `emu_s752d.py` (las de S752D + la copia: ocupada = estado 3, orden de los registros, 200 palabras copiadas bajo el semáforo, n hasta 255, copia que no acaba = estado 4, versión).
