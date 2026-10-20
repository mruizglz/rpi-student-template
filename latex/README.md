# Memoria y presentación (LaTeX)

Esta carpeta contiene tu memoria (`report.tex`) y tu presentación (`slides.tex`).
Es autocontenida: puedes subirla tal cual a Overleaf y compila sin nada más.

| Fichero | Para qué sirve |
| --- | --- |
| `config/metadata.tex` | Tus datos: nombre, grupo, título, URL del repositorio. **Empieza por aquí.** |
| `report.tex` | Documento principal de la memoria (no hace falta tocarlo) |
| `report/*.tex` | Una sección de la memoria por fichero: aquí escribes |
| `slides.tex` | La presentación, unas 10 diapositivas |
| `figures/own/` | Tus capturas y fotos |
| `figures/course/` | Diagramas del curso que puedes reutilizar |
| `references.bib` | Bibliografía |
| `config/common.tex` | Estilo común (no hace falta tocarlo) |
| `generated/` | Lo crea un script a partir de git. **No lo edites y no lo subas a git.** |

Mientras escribes, la plantilla muestra recuadros azules con instrucciones y
marcas rojas **[Pendiente: …]**. Antes de entregar, pon `\instruccionesfalse`
en `config/metadata.tex` y comprueba que no queda ningún Pendiente.

## Git es la versión oficial

Lo que cuenta es lo que hay en tu repositorio de GitHub. Overleaf es solo un
editor cómodo. Cada PDF lleva en el pie la versión de git de la que sale
(por ejemplo `lab6-3-g1a2b3c4`); si pone *borrador*, no se compiló desde git.

## Opción A: Overleaf gratuito (subir y bajar un zip)

1. Prepara el zip (desde la raíz del repositorio):

   ```
   scripts/overleaf-pack.sh
   ```

2. En Overleaf: **New project → Upload project** y elige `overleaf-upload.zip`.
   Ve a **Menu → Main document** y elige `report.tex` o `slides.tex`.
3. Escribe en Overleaf.
4. Cuando termines una sesión, descarga el código: **Menu → Download → Source**.
5. Trae los cambios a git y haz commit:

   ```
   scripts/overleaf-unpack.sh ~/Downloads/<proyecto>.zip
   git diff latex
   git add latex
   git commit -m "memoria: sección de pruebas"
   git push
   ```

El script te protege de dos errores:

- Si tienes cambios sin commit en `latex/`, se para antes de tocar nada.
- Si cambiaste un fichero en git después de crear el proyecto de Overleaf y
  Overleaf todavía tiene la versión antigua, te dice qué ficheros son y se para,
  para no deshacer tu cambio. Copia ese cambio a Overleaf o empieza un proyecto
  nuevo con `scripts/overleaf-pack.sh`.

Lo más sencillo: escribe la memoria solo en Overleaf y sincroniza al final de
cada sesión.

## Opción B: Overleaf con integración git (cuenta premium)

Si tu cuenta de Overleaf tiene integración git, en las opciones de integración del proyecto (Git)
obtienes una URL de clonado. Úsala para traer los cambios en lugar del zip:

```
git clone <url-de-overleaf> /tmp/overleaf
scripts/overleaf-unpack.sh /tmp/overleaf
```

No uses la sincronización con GitHub de Overleaf sobre este repositorio:
Overleaf no admite submódulos (el repositorio tiene `buildroot/` como submódulo)
y vincularía todo el repositorio, no solo esta carpeta.

## Opción C: en tu PC

Con TeX Live instalado (`latexmk` y `biber`):

```
scripts/latex-build.sh        # deja report.pdf y slides.pdf en latex/build/
```

## Entrega

1. Comprueba que todo está en git: `git status` sin cambios.
2. Crea y sube el tag de entrega:

   ```
   git tag entrega
   git push origin entrega
   ```

3. GitHub Actions compila los dos PDF y los publica en la *Release* `entrega`
   de tu repositorio, con la versión en el nombre del fichero. Esos son los PDF
   que se evalúan.
