# MyGardenVerse · Plataforma Flask

MyGardenVerse es una plataforma colaborativa que conecta jardines, jardineros y ciudadanía para acelerar la regeneración urbana mediante datos en tiempo real. Esta versión incluye una aplicación web construida con Flask que cubre las experiencias clave solicitadas: autenticación, foro social, marketplace verde, mapa de impacto y tablero personal del jardín.

## Características principales

- **Autenticación** con registro clásico y opción de iniciar sesión mediante Google OAuth 2.0.
- **Foro vivo** para compartir avances, fotos e historias de jardines urbanos.
- **Marketplace verde** con servicios regenerativos y productos sostenibles.
- **Mapa de impacto** interactivo (Leaflet + datos dinámicos) que muestra densidad de jardines por zona.
- **Dashboard personal** con métricas ambientales, salud de plantas y registro de acciones de cuidado.

## Requisitos

- Python 3.10+
- Entorno virtual recomendado (`python -m venv .venv`)

## Instalación

```bash
python -m venv .venv
.venv\Scripts\activate        # Windows PowerShell
pip install -r requirements.txt
```

### Variables de entorno

Crea un archivo `.env` en la raíz con:

```
FLASK_SECRET_KEY=tu_clave_segura
GOOGLE_CLIENT_ID=tu_id.apps.googleusercontent.com
GOOGLE_CLIENT_SECRET=tu_secreto
```

> Si no configuras Google, la app seguirá funcionando y mostrará una nota en la pantalla de acceso.

## Ejecución

```bash
python app.py
# o usando Flask CLI:
set FLASK_APP=app.py
flask --app app run --debug
```

La aplicación estará disponible en `http://127.0.0.1:5000`.

## Flujo sugerido

1. Regístrate o inicia sesión con el usuario demo (`demo@gardenverse.com` / `demo123`).
2. Explora el foro y publica una historia con foto.
3. Revisa ofertas del marketplace y simula compartir un nuevo servicio.
4. Observa los nodos del mapa de impacto y sus métricas por zona.
5. Consulta tu dashboard, registra acciones de cuidado y monitorea el estado de las plantas.

## Próximos pasos recomendados

- Persistir datos en una base real (PostgreSQL + SQLAlchemy).
- Conectar el mapa y dashboard a fuentes IoT o APIs climáticas.
- Habilitar subida real de imágenes y pasarela de pagos ética para el marketplace.
- Complementar con notificaciones y automatización vía IA generativa.

