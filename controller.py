import os
import sys
from django.conf import settings
from django.urls import path, re_path
from django.core.management import execute_from_command_line
from django.http import HttpResponse
from django.shortcuts import redirect
from django.template import Context, Engine

# ==============================
# CONFIGURACIÓN BÁSICA DE DJANGO
# ==============================
BASE_DIR = os.path.dirname(__file__)

if not settings.configured:
    settings.configure(
        DEBUG=True,
        SECRET_KEY='clave-secreta-para-dev',
        ROOT_URLCONF=__name__,
        ALLOWED_HOSTS=['*'],
        MIDDLEWARE=[
            'django.middleware.common.CommonMiddleware',
            'django.middleware.csrf.CsrfViewMiddleware',
            'django.middleware.clickjacking.XFrameOptionsMiddleware',
        ],
        INSTALLED_APPS=[
            'django.contrib.contenttypes',
            'django.contrib.staticfiles',
        ],
        TEMPLATES=[{
            'BACKEND': 'django.template.backends.django.DjangoTemplates',
            'DIRS': [],
        }],
        STATIC_URL='/static/',
    )

# ==============================
# DATOS DE EJEMPLO (CARRITO)
# ==============================
PRODUCTOS = [
    {"id": 1, "nombre": "Laptop", "precio": 1200},
    {"id": 2, "nombre": "Mouse", "precio": 25},
    {"id": 3, "nombre": "Teclado", "precio": 45},
    {"id": 4, "nombre": "Monitor", "precio": 300},
]

CARRITO = []

# ==============================
# VISTAS
# ==============================
def index(request):
    template = Engine().from_string("""
    <!DOCTYPE html>
    <html lang="es">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1">
        <title>Tienda Online</title>
        <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css" rel="stylesheet">
    </head>
    <body>
        <nav class="navbar navbar-expand-lg navbar-dark bg-dark">
            <div class="container-fluid">
                <a class="navbar-brand" href="#">Mi Tienda</a>
            </div>
        </nav>

        <div class="container my-4">
            <h1 class="mb-4 text-center">Productos disponibles</h1>
            <div class="row">
                {% for p in productos %}
                <div class="col-md-3">
                    <div class="card mb-4 shadow-sm">
                        <div class="card-body">
                            <h5 class="card-title">{{p.nombre}}</h5>
                            <p class="card-text">Precio: ${{p.precio}}</p>
                            <form method="post" action="/agregar/{{p.id}}/">
                                <button type="submit" class="btn btn-primary w-100">Agregar al carrito</button>
                            </form>
                        </div>
                    </div>
                </div>
                {% endfor %}
            </div>

            <hr>
            <h2 class="text-center mb-3">Carrito de compras ({{carrito|length}} items)</h2>
            {% if carrito %}
            <ul class="list-group mb-3">
                {% for c in carrito %}
                <li class="list-group-item d-flex justify-content-between align-items-center">
                    {{c.nombre}}
                    <span class="badge bg-success rounded-pill">${{c.precio}}</span>
                </li>
                {% endfor %}
            </ul>
            <form method="post" action="/vaciar/">
                <button type="submit" class="btn btn-danger w-100">Vaciar carrito</button>
            </form>
            {% else %}
            <div class="alert alert-warning text-center">El carrito está vacío.</div>
            {% endif %}
        </div>

        <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/js/bootstrap.bundle.min.js"></script>
    </body>
    </html>
    """)
    return HttpResponse(template.render(Context({
        "productos": PRODUCTOS,
        "carrito": CARRITO
    })))

def agregar(request, pid):
    prod = next((p for p in PRODUCTOS if p["id"] == int(pid)), None)
    if prod:
        CARRITO.append(prod)
    return redirect("/")

def vaciar(request):
    CARRITO.clear()
    return redirect("/")

# ==============================
# URLS
# ==============================
urlpatterns = [
    path('', index),
    re_path(r'^agregar/(?P<pid>\d+)/$', agregar),
    path('vaciar/', vaciar),
]

# ==============================
# EJECUTAR SERVIDOR
# ==============================
if __name__ == "__main__":
    os.environ.setdefault("DJANGO_SETTINGS_MODULE", __name__)
    execute_from_command_line([sys.argv[0], "runserver", "8000"])
