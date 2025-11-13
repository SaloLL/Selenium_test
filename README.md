# Bot de Automatización con Selenium

Automatización del formulario de registro en [QA Practice - Bugs Form](https://qa-practice.netlify.app/bugs-form), desarrollada por **Salomón Orozco Jaramillo**, Data Scientist & Backend Developer.  
El robot utiliza **Selenium WebDriver** para interactuar con elementos web, llenar formularios y validar el registro exitoso.

---

## Autor

**Salomón Orozco Jaramillo**  
📍 Manizales, Caldas - Colombia  
📧 [salomonorozcojaramillo@gmail.com](mailto:salomonorozcojaramillo@gmail.com)  
📱 +57 300 257 0086  
🔗 [LinkedIn](http://www.linkedin.com/in/sojgstd)  
💻 [GitHub](https://github.com/SaloLL)

---

## Perfil Profesional

Ingeniero Mecatrónico especializado en **Data Science** y **Desarrollo Backend**, con experiencia en:
- Automatización de procesos y scraping con Selenium.
- Diseño de APIs y arquitecturas de datos.
- Despliegue de soluciones en la nube (GCP, Docker, Render).
- Integración de flujos CI/CD y herramientas DevOps.

---

## Tecnologías y Herramientas

| Categoría | Herramientas |
|------------|---------------|
| Lenguajes | Python 3.14.0 |
| Frameworks | Selenium|
| Control de versiones | Git, GitHub |
| Entorno | Visual Studio Code, ChromeDriver |

---

## Gestor de Dependencias

Se utiliza **pip** (Python Package Installer) como gestor de dependencias.

Para instalar todas las librerías necesarias, ejecuta:

```bash
pip install -r requirements.txt
```

## Librerías Empleadas:
``` bash
attrs==25.4.0
certifi==2025.11.12
cffi==2.0.0
h11==0.16.0
idna==3.11
outcome==1.3.0.post0
pycparser==2.23
PySocks==1.7.1
selenium==4.38.0
sniffio==1.3.1
sortedcontainers==2.4.0
trio==0.32.0
trio-websocket==0.12.2
typing_extensions==4.15.0
urllib3==2.5.0
websocket-client==1.9.0
wsproto==1.3.1
```

## Ejecución del Script

Asegúrate de tener instalado **Google Chrome** y **ChromeDriver** compatible con tu versión del navegador.

### 1. Clonar el repositorio

```bash
git clone https://github.com/SaloLL/selenium-bugs-form-bot.git
cd selenium-bugs-form-bot
```

### 2.  Crear entorno virtual (Recomendado)
``` bash
python -m venv venv
source venv/bin/activate    # En macOS/Linux
venv\Scripts\activate       # En Windows
```
### 3. Instalar dependencias
``` bash
pip install -r requirements.txt
```

### 4. Ejecutar la automatización
``` bash
python main.py
```

## Estructura del Proyecto

```text
📂 selenium-bugs-form-bot
 ┣  main.py               # Script principal del robot
 ┣  requirements.txt      # Dependencias del proyecto
 ┣  runtime.txt           # Documento de texto con la versión de Python usada (3.14.0)
 ┗  README.md             # Documentación del proyecto
```

## Licencia
Este proyecto es de uso libre con fines educativos y demostrativos.
Creado por Salomón Orozco Jaramillo.

``` text
“La automatización no reemplaza al humano, lo potencia.” – S.O.J.
```