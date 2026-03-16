Sistema de Biblioteca – Django

Sistema web desarrollado en Django para la gestión de libros y préstamos en una biblioteca.

Este proyecto permite:

Visualizar catálogo de libros

Ver detalles de cada libro

Consultar disponibilidad (prestado / disponible)

Gestionar préstamos

Administrar datos desde el panel de Django

Tecnologías utilizadas

Python 

Django

SQLite

HTML / CSS

PowerShell (Windows)

⚙️ Instalación y ejecución (PowerShell)
1️⃣ Clonar el repositorio
cd biblioteca
2️⃣ Crear entorno virtual
python -m venv venv
3️⃣ Activar entorno virtual
venv\Scripts\activate

Debe aparecer:

(venv)
4️⃣ Instalar dependencias
pip install -r requirements.txt
5️⃣ Aplicar migraciones
python manage.py makemigrations
python manage.py migrate
6️⃣ Crear superusuario (opcional)
python manage.py createsuperuser
7️⃣ Ejecutar servidor
python manage.py runserver

Abrir en navegador:

http://127.0.0.1:8000/

Panel admin:

http://127.0.0.1:8000/admin/
📂 Estructura del proyecto
biblioteca-django/
│
├── biblioteca/        → Configuración principal Django
├── catalog/           → App catálogo de libros
├── loans/             → App préstamos
│
├── templates/         → Plantillas HTML
├── static/            → Archivos CSS / JS
│
├── manage.py
├── requirements.txt
└── README.md
Funcionalidades

✔ Listado de libros
✔ Detalle de libro
✔ Estado prestado / disponible
✔ Gestión de préstamos
✔ Panel administrativo



El sistema sigue una arquitectura modular:

catalog → Consulta de libros

loans → Gestión de préstamos

admin → Administración de datos
