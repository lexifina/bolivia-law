"""Notes on the Constitución Política del Estado (2009) of Bolivia: constitucion/notes.json.

Writes constitucion/notes.json with the rulings of the Tribunal Constitucional Plurinacional (TCP) that bear on the
re-election clauses of Articles 156, 168, 285.II and 288 without changing their words, and adds one line about it
to constitucion/README.md. The dispositive text of SCP 0084/2017 is quoted as reproduced by
jurisprudenciaconstitucional.com (the TCP's own search service, buscador.tcpbolivia.bo, serves resolutions only
through a script-driven search page).

Usage (stdlib only), from the repository root:
    python tools/constitution/append.py --notes
"""
import argparse, json, os

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
SRC_0084 = 'https://jurisprudenciaconstitucional.com/resolucion/16361-sentencia-constitucionalplurinacional-0084-2017'
SRC_1010 = 'https://jurisprudenciaconstitucional.com/resolucion/125651-sentencia-constitucional-plurinacional-1010-2023-s4'
NOTES = {
    "status": [],
    "notes": [
        {"provision": "Artículos 156, 168, 285.II y 288",
         "note": "SCP 0084/2017 (Sucre, 28 de noviembre de 2017), POR TANTO 1º: \"De acuerdo a lo dispuesto por el art. "
                 "256 de la Norma Suprema, declarar la APLICACIÓN PREFERENTE del art. 23 de la Convención Americana "
                 "sobre Derechos Humanos, por ser la norma más favorable en relación a los Derechos Políticos, sobre "
                 "los arts. 156, 168, 285.II y 288 de la Constitución Política del Estado, en las frases: “por una sola "
                 "vez de manera continua” de los arts. 156 y 168 y “de manera continua por una sola vez” de los arts. "
                 "285.II y 288, conforme a los fundamentos jurídico constitucionales expresados en la presente "
                 "Sentencia Constitucional Plurinacional\". El texto de los artículos no fue modificado.",
         "source": SRC_0084},
        {"provision": "Artículos 156, 168, 285.II y 288",
         "note": "SCP 1010/2023-S4 (28 de diciembre de 2023) sostiene, con base en la Opinión Consultiva OC-28/21 de la "
                 "Corte Interamericana de Derechos Humanos, que no existe un derecho a la reelección indefinida, que el "
                 "art. 23 de la Convención Americana no impide los límites del art. 168, y recuerda que la declaración de "
                 "aplicación preferente de la SCP 0084/2017 no tiene efecto derogatorio ni abrogatorio: los límites "
                 "constitucionales a la reelección siguen aplicándose.",
         "source": SRC_1010},
    ],
}
NOTES_LINE = ('Notas: [notes.json](notes.json) - SCP 0084/2017 (aplicación preferente del art. 23 de la Convención '
              'Americana sobre los arts. 156, 168, 285.II y 288) y SCP 1010/2023-S4; el texto no cambió.')


def write(path, text):
    with open(path, 'w', encoding='utf-8', newline='\n') as f:
        f.write(text)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--notes', action='store_true')
    a = ap.parse_args()
    if a.notes:
        d = os.path.join(ROOT, 'constitucion')
        write(os.path.join(d, 'notes.json'), json.dumps(NOTES, ensure_ascii=False, indent=2) + '\n')
        t = open(os.path.join(d, 'README.md'), encoding='utf-8').read()
        if NOTES_LINE not in t:
            write(os.path.join(d, 'README.md'), t.rstrip('\n') + '\n\n' + NOTES_LINE + '\n')


if __name__ == '__main__':
    main()
