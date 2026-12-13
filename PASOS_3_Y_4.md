# Guía de ejecución: pasos 3 y 4 de la actividad

Esta guía se limita a la inicialización del repositorio local y la creación/vinculación del repositorio remoto.

## Paso 3. Inicializar el repositorio

1. Abre una terminal (Símbolo del sistema, PowerShell o terminal de VS Code).
2. Entra a la carpeta `calculadora_operaciones_basicas`, donde están `main.py`, `README.md` y `.gitignore`.
3. Ejecuta los comandos, uno por uno:

```bash
git init
git status
git add .
git status
git commit -m "Primera versión de la calculadora"
```

Qué hace cada comando:

- `git init`: crea el repositorio local dentro de la carpeta.
- `git status`: muestra el estado de los archivos y permite revisar qué cambios detecta Git.
- `git add .`: prepara los archivos del proyecto para incluirlos en la siguiente confirmación.
- `git commit -m "Primera versión de la calculadora"`: guarda la primera versión en el historial local con un mensaje descriptivo.

**Nota:** si Git informa que no conoce el nombre o el correo del autor, configura los datos reales del estudiante que realizará el commit:

```bash
git config --global user.name "TU NOMBRE COMPLETO"
git config --global user.email "TU CORREO"
```

Después, vuelve a ejecutar el comando `git commit`.

## Paso 4. Crear un repositorio remoto

1. Ingresa a GitHub (o a la plataforma elegida por el grupo) e inicia sesión.
2. Crea un repositorio nuevo llamado `calculadora-operaciones-basicas`.
3. Para que el docente pueda consultar el enlace sin pedir acceso, selecciona **Public** si el grupo no tiene una razón para mantenerlo privado.
4. Como los archivos ya existen en el proyecto local, crea el repositorio remoto vacío: no marques las opciones para agregar un README, `.gitignore` o licencia desde la página.
5. Copia la URL HTTPS del repositorio. Reemplaza `USUARIO` en el siguiente comando por el nombre de usuario real de GitHub y ejecuta:

```bash
git remote add origin https://github.com/USUARIO/calculadora-operaciones-basicas.git
git branch -M main
git push -u origin main
```

Qué hace cada comando:

- `git remote add origin ...`: vincula el repositorio local con el repositorio remoto y le asigna el nombre `origin`.
- `git branch -M main`: establece el nombre de la rama principal como `main`.
- `git push -u origin main`: publica la rama `main` en GitHub y configura su seguimiento remoto.

Para comprobar la vinculación, ejecuta:

```bash
git remote -v
```

Finalmente, abre la página del repositorio en GitHub y comprueba que aparecen `main.py`, `README.md` y `.gitignore`.

**Importante para el trabajo en grupo:** compartan el mismo repositorio remoto. La persona propietaria deberá dar acceso de colaborador al compañero que necesite subir su rama. La integración de ramas y los cambios conjuntos corresponden al paso 7 de la guía; no se realizan en estos pasos 3 y 4.

## Si `origin` ya existe

Si Git muestra que `origin` ya está definido, no repitas `git remote add`. Actualiza la dirección con:

```bash
git remote set-url origin https://github.com/USUARIO/calculadora-operaciones-basicas.git
```
