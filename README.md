# Proyecto_IA

Proyecto académico de **Tendencias de Inteligencia Artificial Aplicada** (INACAP), orientado a explorar el uso práctico de **GitHub Copilot** como asistente de programación y el flujo de control de versiones en GitHub.

## Descripción

Este repositorio contiene un prototipo básico de clasificación y recomendación de productos desarrollado en Python (`recommendation_system.py`) utilizando el algoritmo **K-Nearest Neighbors (KNN)** de `scikit-learn`, junto con la documentación paso a paso del proceso de configuración, desarrollo y sincronización con GitHub.

## Objetivo

Aplicar herramientas de inteligencia artificial generativa aplicadas al desarrollo de software (**GitHub Copilot**) para estructurar código funcional en Python y documentar ordenadamente el ciclo de trabajo mediante Visual Studio Code y Git.

## Contenido del Repositorio

* `recommendation_system.py`: Script en Python que carga un conjunto de datos (`products.csv`), divide los datos en entrenamiento y prueba, entrena un clasificador KNN, evalúa su precisión (*accuracy*) y define una función de recomendación.
* `README.md`: Documentación del proceso desarrollado con evidencias visuales.
* `img/`: Carpeta con las capturas de pantalla de cada etapa.

---

## Proceso Desarrollado

### 1. Acceso a GitHub y Activación de GitHub Copilot
Se ingresó a GitHub con la cuenta estudiantil (`carlosperalesa`) verificando la habilitación de **GitHub Copilot Student** para su integración con Visual Studio Code.

![Estado de GitHub Copilot Student](img/01_copilot_activo.png)

### 2. Creación del Repositorio en GitHub
Se creó el repositorio público `Proyecto_IA` inicializado con `README.md` y `.gitignore` configurado para Python.

![Creación del repositorio Proyecto_IA](img/02_creacion_repo.png)

### 3. Clonación Local y Desarrollo con GitHub Copilot
Se clonó el repositorio localmente con `git clone https://github.com/carlosperalesa/Proyecto_IA` y se creó `recommendation_system.py` asistido por las sugerencias de GitHub Copilot en Visual Studio Code.

![Desarrollo en Visual Studio Code con GitHub Copilot](img/03_vscode_copilot.png)

### 4. Documentación en README.md
Se redactó la documentación del proceso en `README.md` desde Visual Studio Code, integrando la descripción de cada etapa y sus capturas de pantalla.

![Edición de README.md en Visual Studio Code](img/04_readme_vscode.png)

### 5. Sincronización con el Repositorio Remoto
Finalmente, se registraron y subieron los cambios a la rama `main` mediante `git add`, `git commit` y `git push -u origin main`.

![Sincronización mediante git add, commit y push](img/05_git_push.png)