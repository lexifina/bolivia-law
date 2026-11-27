# Estructura

| Carpeta | Contenido |
| --- | --- |
| `constitucion/` | La Constitución Política del Estado de 2009 (texto de la Gaceta Oficial) |
| `constituciones-historicas/<año>/` | Las Constituciones anteriores, de 1826 a 2004, tal como se promulgaron, p. ej. `constituciones-historicas/1967/` |
| `codigos/<código>/` | Los códigos, p. ej. `codigos/codigo-civil/`, `codigos/codigo-penal/`, `codigos/codigo-de-procedimiento-penal/`, `codigos/codigo-procesal-civil/`, `codigos/ley-general-del-trabajo/` |
| `leyes/<año>/<NNNN>-<objeto>/` | Una ley, por el año de su promulgación y su número, p. ej. `leyes/2010/0031-autonomias/`; `sn-<mmdd>-<objeto>` cuando la ley no tiene número |
| `decretos-leyes/<año>/<NNNNN>-<objeto>/` | Un decreto ley, p. ej. `decretos-leyes/1975/12760-...` |
| `decretos-supremos/<año>/<NNNNN>-<objeto>/` | Un decreto supremo, por el año y su número |

Cada carpeta de norma tiene un archivo por artículo (`art-0001.md` es el artículo 1; `art-0005-bis.md` el 5 bis;
`art-unico.md` el artículo único), por disposición (`disp-transitoria-01.md`, `disp-final-02.md`,
`disp-abrogatoria-01.md`), el encabezado (`encabezado.md`: fórmula de promulgación, considerandos) y el cierre
(`cierre.md`: lugar, fecha y firmas); `estructura.md` enumera los títulos y capítulos con el artículo en que empiezan,
y `README.md` las disposiciones. Cuando la numeración vuelve a empezar (un reglamento o estatuto anexo, un grupo de
disposiciones numerado de nuevo), los archivos llevan delante el nombre del título que los encabeza
(`disposiciones-transitorias-art-0001.md`) o `anexo-01-`. Una norma sin artículos marcados es un solo `texto.md`.
Ninguna carpeta tiene más de 1.000 entradas: una norma con más artículos los reparte en `parte-1/`, `parte-2/`...

## Fechas

Cada versión es un commit fechado a las 12:00 hora de La Paz (UTC-4) del día en que entró en vigor, que repite su
trailer `In-force:`; `In-force-basis:` dice de dónde viene ese día:

- `gaceta-publication`: el día de la edición de la Gaceta Oficial que publicó la norma, tal como lo registra
  LexiVox (edición en el trailer `Gaceta:`); las normas bolivianas rigen desde su publicación salvo que dispongan
  otra cosa;
- `stated-in-text`: el día que fija el propio texto ("entrará en vigencia plena el 6 de agosto de 2015"), o un plazo
  contado desde un día de publicación conocido;
- `promulgation`: el día de promulgación que da el título de la norma, cuando no hay día de publicación;
- para los textos consolidados del SILEP construidos antes de 2026-11-27, la copia archivada más antigua con las
  mismas palabras (véase `REPRODUCE.md`).

Una norma cuyo texto fija su vigencia a un plazo desde una publicación de fecha desconocida, o en días hábiles,
queda fuera hasta poder fecharla. Antes de 1970, que git no puede guardar, el commit lleva el 1 de enero de 1970 y
el día real va en el asunto y en `In-force:`. Ninguna fecha de este repositorio es el día en que se descargó algo.

Las normas de LexiVox son el texto tal como se promulgó: cada ley que modifica otra es su propia carpeta, y el texto
de la norma modificada no se reescribe. Cada uno de esos commits lleva `Source-status: secondary copy (LexiVox, ...)`
y, cuando LexiVox lo indica, `Official-source:` con la página de la Gaceta de la que se tomó.
