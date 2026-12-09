# Material impreso

## cartel-qr-a5.png

Cartel con el codigo QR del sitio, en la paleta actual.

- **Medida:** A5 (14.8 x 21 cm) a 300 dpi — 1748 x 2480 px. Se puede imprimir
  mas grande sin problema; a A4 queda a 212 dpi, que sigue siendo nitido.
- **QR:** apunta a https://robersus.github.io/Ary_reyes/ con correccion de
  errores alta (nivel H, tolera hasta un 30% de dano), asi que sigue leyendose
  con reflejos, un roce o si queda detras de un acrilico.
- **Tamano del QR impreso:** 4.9 cm de lado en A5.

Comprobado con un lector real: se lee a tamano completo, reducido a 420 px,
girado 12 grados y en blanco y negro.

## generar-cartel.py

El script que genera el cartel. Si cambia el telefono, un servicio o la
direccion del sitio, se edita aqui y se vuelve a generar en vez de retocar
el PNG a mano.

Necesita Python con Pillow y segno:

    pip install Pillow segno

Las tipografias (Cormorant Garamond y Jost) se descargan de Google Fonts a la
carpeta que indica la variable `F` al principio del script.
