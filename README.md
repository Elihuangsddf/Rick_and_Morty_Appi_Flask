# ¡Hola! Bienvenido a Rick and Morty Flask 🧪

¡Hola a todos! Este es mi proyecto de **explorador del universo de Rick and Morty**, una aplicación web con **Python y Flask** para practicar el consumo de una API y la presentación de sus datos mediante plantillas HTML.

La idea es sencilla: eliges entre personajes, ubicaciones y episodios, y descubres un resultado aleatorio. También puedes buscar un personaje por su ID. Flask consulta The Rick and Morty API y muestra la información en una interfaz con portales, colores neón y animaciones.

---

## Un vistazo a la app

### Pantalla principal 🌀

Elige tu destino desde las tarjetas de **Personajes**, **Ubicaciones** y **Episodios**. La barra de navegación permite cambiar de sección en cualquier momento.

![Pantalla principal de Rick and Morty Flask con el menú de personajes, ubicaciones y episodios](docs/images/inicio.png)

### Personajes 🧑‍🔬

Consulta la imagen, el estado, la especie, el origen, la ubicación, el género y el ID de un personaje. Escribe un ID, como `12`, y pulsa **Buscar**, o utiliza **Generar otro personaje** para descubrir uno aleatorio.

![Pantalla de personajes con el buscador por ID y la ficha de Chair-Waiter](docs/images/personajes.png)

### Ubicaciones 🌌

Explora una ubicación con su tipo, dimensión y número de residentes. Pulsa **Generar otra ubicación** para descubrir otro lugar.

![Pantalla de ubicaciones con la ficha del planeta Alphabetrium](docs/images/ubicaciones.png)

### Episodios 🍿

Consulta un episodio con su código, fecha de estreno y número de personajes. Pulsa **Generar otro episodio** para obtener otro resultado.

![Pantalla de episodios con la ficha de Rixty Minutes, código S01E08](docs/images/episodios.png)

Las imágenes de ubicaciones y episodios son ilustraciones fijas tomadas de avatares de personajes; no representan el resultado consultado.

---

## ¿Qué puede hacer esta app?

- **Personajes aleatorios y búsqueda por ID:** muestra una ficha con los datos del personaje.
- **Ubicaciones aleatorias:** presenta el nombre, tipo, dimensión, cantidad de residentes e ID.
- **Episodios aleatorios:** presenta el nombre, código, fecha de estreno, cantidad de personajes e ID.
- **Validación básica del formulario:** muestra avisos cuando el ID no es numérico o no existe, conservando un personaje aleatorio.
- **Interfaz adaptable:** incluye estilos para pantallas pequeñas y respeta la preferencia del sistema de reducir las animaciones.

El backend consulta `https://rickandmortyapi.com/api` mediante Requests, sin enviar credenciales al proveedor. No utiliza una base de datos ni guarda un catálogo local. Los datos y las imágenes dependen del servicio externo; las tipografías se solicitan a Google Fonts.

## Con qué está construido

| Parte | Tecnología |
| --- | --- |
| Backend | Python y Flask |
| Consultas a la API | Requests |
| Plantillas | Jinja2, integrado con Flask |
| Interfaz | HTML5 y CSS3 |
| Tipografías | Bangers y Nunito mediante Google Fonts |

`requirements.txt` declara `Flask>=3.0` y `requests>=2.31`: son versiones mínimas, no versiones fijadas. No necesitas Node.js ni configurar una base de datos.

---

## Cómo probarlo en tu compu

### 1. Descarga el código

En GitHub, usa **Code → Download ZIP**, extrae el proyecto y abre una terminal en la carpeta que contiene `app.py`.

### 2. Crea un entorno virtual

Necesitas tener Python instalado y disponible en la terminal.

**Windows (PowerShell):**

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**macOS/Linux:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Instala lo necesario

```bash
python -m pip install -r requirements.txt
```

Si PowerShell no permite activar el entorno, puedes usar directamente `.\.venv\Scripts\python.exe` en lugar de `python` en los comandos de instalación y arranque.

### 4. Inicia la aplicación

```bash
python app.py
```

Abre **http://127.0.0.1:5000/** y elige una sección. Para cargar sus datos necesitas conexión a Internet.

La versión actual no requiere crear un archivo `.env` ni lo carga automáticamente. El comando anterior inicia Flask con `debug=True`, pensado para desarrollo local.

---

## Así está organizado

```text
.
├── app.py                 # Rutas, búsqueda por ID y consultas a la API
├── requirements.txt       # Dependencias de Python
├── README.md              # Presentación y guía de uso
├── .gitignore             # Exclusiones de archivos locales y privados
├── docs/images/           # Capturas de la aplicación para el README
├── templates/
│   ├── base.html          # Navegación, mensajes y estructura compartida
│   ├── index.html         # Menú principal
│   ├── personajes.html    # Ficha y formulario de búsqueda
│   ├── ubicaciones.html   # Ficha de ubicación
│   └── episodios.html     # Ficha de episodio
└── static/
    └── style.css          # Estilos, animaciones y diseño adaptable
```

## Cómo comprobarlo

El proyecto todavía no incluye una suite de pruebas automatizadas. Puedes hacer esta comprobación manual con la aplicación iniciada y la API disponible:

1. Abre la página principal y entra en cada una de las tres secciones.
2. Comprueba que aparecen los datos y que los botones para generar otro resultado funcionan. Un resultado aleatorio puede repetirse.
3. Busca el personaje con ID `12` y verifica que la ficha muestra ese ID.
4. Busca `abc` y comprueba que aparece el aviso de ID numérico inválido.
5. Busca `0` y comprueba que aparece el aviso de personaje inexistente.

## Configuración y publicación

El `.gitignore` excluye entornos virtuales, cachés de Python, registros, archivos `.env`, la carpeta `instance/` y varios formatos habituales de claves privadas. Permite compartir plantillas como `.env.example`, que deben contener únicamente valores de ejemplo.

**Pendiente de seguridad:** `app.py` contiene una clave de sesión fija en `app.secret_key`. Antes de publicar el proyecto para su uso, conviene sustituirla por una clave privada cargada desde una variable de entorno. Agregar `app.py` al `.gitignore` impediría compartir el código principal y no resolvería este problema. Las exclusiones tampoco eliminan archivos ya rastreados ni secretos de un historial existente.

### Limitaciones actuales

- Las consultas tienen un tiempo de espera configurado de 10 segundos por petición. Las excepciones de conexión, tiempo de espera, respuestas HTTP fallidas y JSON inválido todavía no se capturan, por lo que pueden interrumpir la página.
- La búsqueda por ID consulta primero un personaje aleatorio, incluso cuando se va a buscar uno concreto, lo que añade peticiones al proveedor.
- La selección aleatoria supone que los IDs van de `1` al total de registros sin huecos.
- La validación usa `isdigit()` antes de convertir a entero; ciertas entradas Unicode o números excesivamente largos pueden provocar errores.
- No hay caché, paginación ni búsquedas por nombre. Los datos se muestran en el idioma devuelto por la API.

## Contacto

Si tienes alguna pregunta, feedback o propuesta, ¡no dudes en escribirme!

- **Correo:** elihuangper@gmail.com
- **LinkedIn:** [Elihú Neftalí Ángeles Pérez](https://www.linkedin.com/in/elihú-neftalí-ángeles-pérez-866942377)
