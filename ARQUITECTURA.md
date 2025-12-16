# 📐 Arquitectura de MyGardenVerse

## Resumen General

MyGardenVerse es una aplicación web Flask que implementa un ecosistema colaborativo para jardines urbanos. La aplicación sigue una arquitectura **MVC (Modelo-Vista-Controlador)** simplificada con almacenamiento en memoria y una interfaz web moderna.

---

## 🗂️ Estructura de Archivos

```
my_gardenverse/
├── app.py                    # ⚙️ Núcleo de la aplicación (Backend)
├── requirements.txt          # 📦 Dependencias Python
├── .env                      # 🔐 Variables de entorno (creado automáticamente)
│
├── templates/                # 🎨 Plantillas HTML (Vistas)
│   ├── base.html            # Plantilla base con navegación
│   ├── auth.html            # Login/Registro
│   ├── forum.html           # Red social de jardines
│   ├── marketplace.html     # Marketplace verde
│   ├── impact_map.html      # Mapa de impacto
│   ├── dashboard.html       # Dashboard personal
│   └── 404.html             # Página de error
│
└── static/                   # 🎨 Recursos estáticos
    ├── css/
    │   └── styles.css       # Estilos personalizados
    └── js/
        ├── impact-map.js    # Lógica del mapa interactivo
        └── dashboard.js     # Lógica del dashboard
```

---

## 🔧 Componentes Principales

### 1. **app.py** - El Corazón del Backend

**Responsabilidades:**
- Define la aplicación Flask
- Gestiona rutas y endpoints
- Maneja autenticación y sesiones
- Proporciona almacenamiento en memoria (MemoryStore)
- Expone APIs REST para JavaScript

**Componentes clave:**

#### **MemoryStore (Líneas 24-136)**
```python
class MemoryStore:
    - users: Diccionario de usuarios registrados
    - posts: Lista de publicaciones del foro
    - marketplace_services: Productos y servicios
    - impact_zones: Zonas geográficas con jardines
    - dashboard: Métricas del jardín personal
```
**Función:** Almacena todos los datos en memoria (se pierden al reiniciar). En producción se reemplazaría por una base de datos.

#### **Rutas Principales:**

| Ruta | Método | Función | Template |
|------|--------|---------|----------|
| `/` | GET | Página de login/registro | `auth.html` |
| `/login` | POST | Autenticación con email/password | → Redirige |
| `/register` | POST | Registro de nuevo usuario | → Redirige |
| `/auth/google` | GET | Inicio OAuth con Google | → Redirige |
| `/auth/google/callback` | GET | Callback de Google OAuth | → Redirige |
| `/logout` | GET | Cerrar sesión | → Redirige |
| `/foro` | GET/POST | Foro social (ver/crear posts) | `forum.html` |
| `/marketplace` | GET | Marketplace verde | `marketplace.html` |
| `/impacto` | GET | Mapa de impacto | `impact_map.html` |
| `/dashboard` | GET | Dashboard personal | `dashboard.html` |

#### **APIs REST (JSON):**

| Endpoint | Método | Función |
|----------|--------|---------|
| `/api/impact-zones` | GET | Devuelve zonas con jardines (para el mapa) |
| `/api/dashboard` | GET | Devuelve métricas del dashboard |
| `/api/dashboard/actions` | POST | Registra acciones de cuidado de plantas |

#### **Decoradores de Seguridad:**
- `@login_required`: Protege rutas que requieren autenticación
- `inject_user()`: Inyecta el usuario actual en todos los templates

---

### 2. **templates/** - Capa de Presentación

#### **base.html** - Plantilla Base
**Función:** Define la estructura común de todas las páginas.

**Componentes:**
- **Head:** Bootstrap 5, estilos personalizados, meta tags
- **Navbar:** Navegación principal con menú condicional
  - Si hay usuario: muestra Foro, Marketplace, Mapa, Dashboard
  - Si no hay usuario: muestra botón "Entrar"
- **Bloques Jinja2:**
  - `{% block title %}`: Título de la página
  - `{% block head %}`: CSS/JS adicionales
  - `{% block content %}`: Contenido principal

**Relación:** Todas las demás plantillas extienden esta con `{% extends "base.html" %}`

#### **auth.html** - Autenticación
**Función:** Página de login y registro.

**Características:**
- Formulario de login (email/password)
- Formulario de registro (nombre/email/password)
- Botón de Google OAuth (si está configurado)
- Manejo de mensajes flash (éxito/error)

**Flujo:**
1. Usuario llena formulario → POST a `/login` o `/register`
2. Flask valida credenciales
3. Si es válido: crea sesión → redirige a `/dashboard`
4. Si es inválido: muestra mensaje flash → permanece en página

#### **forum.html** - Red Social
**Función:** Muestra y permite crear publicaciones sobre jardines.

**Características:**
- Lista de posts con fotos, autor, fecha, likes
- Formulario para crear nuevo post (título, descripción, foto URL, tags)
- Diseño tipo feed de red social

**Flujo:**
1. GET `/foro`: Flask renderiza template con `posts` del MemoryStore
2. POST `/foro`: Usuario crea post → Flask guarda en MemoryStore → redirige

#### **marketplace.html** - Marketplace Verde
**Función:** Muestra productos y servicios ecológicos.

**Características:**
- Cards con productos/servicios
- Información: nombre, tipo, proveedor, precio, descripción
- Diseño tipo catálogo

**Flujo:**
1. GET `/marketplace`: Flask renderiza con `listings` del MemoryStore

#### **impact_map.html** - Mapa de Impacto
**Función:** Muestra mapa interactivo con jardines por zona.

**Características:**
- Integración con Leaflet.js (mapa OpenStreetMap)
- Carga datos dinámicamente desde `/api/impact-zones`
- Marcadores circulares con tamaño según cantidad de jardines
- Popups con información de cada zona

**Flujo:**
1. GET `/impacto`: Flask renderiza template
2. JavaScript (`impact-map.js`) se ejecuta al cargar
3. Fetch a `/api/impact-zones` → recibe JSON
4. Crea marcadores en el mapa según coordenadas

#### **dashboard.html** - Dashboard Personal
**Función:** Muestra métricas ambientales y estado de plantas.

**Características:**
- 4 tarjetas de métricas: CO₂, Oxígeno, Agua, Biodiversidad
- Lista de plantas con estado de salud
- Formulario para registrar acciones de cuidado
- Datos pasados desde Flask via `data` variable

**Flujo:**
1. GET `/dashboard`: Flask renderiza con `dashboard` del MemoryStore
2. JavaScript (`dashboard.js`) maneja el formulario de acciones
3. POST a `/api/dashboard/actions` registra la acción

---

### 3. **static/** - Recursos Estáticos

#### **css/styles.css**
**Función:** Estilos personalizados que complementan Bootstrap.

**Características:**
- Colores temáticos (verde bosque, gradientes)
- Estilos para cards, métricas, avatares
- Diseño responsive
- Animaciones sutiles

**Relación:** Se carga en `base.html` y aplica a todas las páginas.

#### **js/impact-map.js**
**Función:** Inicializa y gestiona el mapa interactivo.

**Flujo:**
1. Detecta elemento `#impact-map`
2. Inicializa mapa Leaflet centrado en Ciudad de México
3. Añade capa de tiles de OpenStreetMap
4. Hace fetch a `/api/impact-zones`
5. Crea marcadores circulares con popups
6. Tamaño y opacidad según cantidad de jardines

**Relación:**
- Se carga en `impact_map.html` via `<script>`
- Consume API `/api/impact-zones` definida en `app.py`

#### **js/dashboard.js**
**Función:** Maneja el formulario de acciones de cuidado.

**Flujo:**
1. Detecta formulario `#care-action`
2. Intercepta submit (preventDefault)
3. Serializa datos del formulario
4. POST a `/api/dashboard/actions` con JSON
5. Muestra mensaje de éxito y resetea formulario

**Relación:**
- Se carga en `dashboard.html` via `<script>`
- Consume API `/api/dashboard/actions` definida en `app.py`

---

## 🔄 Flujo de Datos

### Flujo de Autenticación:
```
Usuario → auth.html → POST /login → Flask valida → 
Crea sesión → Redirige a /dashboard
```

### Flujo de Foro:
```
Usuario → forum.html → POST /foro → Flask guarda en MemoryStore → 
Redirige a /foro → Renderiza con nuevo post
```

### Flujo de Mapa:
```
Usuario → impact_map.html → impact-map.js se ejecuta → 
Fetch /api/impact-zones → Flask devuelve JSON → 
JavaScript crea marcadores en mapa
```

### Flujo de Dashboard:
```
Usuario → dashboard.html → Flask pasa data → 
Renderiza métricas → dashboard.js maneja formulario → 
POST /api/dashboard/actions → Flask registra acción
```

---

## 🔐 Sistema de Autenticación

### Métodos:
1. **Email/Password:** Hash con Werkzeug (`generate_password_hash` / `check_password_hash`)
2. **Google OAuth:** Authlib maneja el flujo OAuth 2.0

### Sesiones:
- Flask usa `session` (cookies firmadas)
- Variables: `user_email`, `user_name`
- Decorador `@login_required` protege rutas

### Contexto Global:
- `inject_user()` inyecta `current_user` y `current_email` en todos los templates
- Permite mostrar info del usuario en navbar sin pasar manualmente

---

## 📊 Almacenamiento de Datos

### MemoryStore (Actual):
- **Tipo:** Diccionarios y listas en memoria
- **Ventaja:** Simple, sin configuración
- **Desventaja:** Datos se pierden al reiniciar
- **Uso:** Prototipo/Demo

### Migración Futura (Recomendada):
- Base de datos SQL (PostgreSQL + SQLAlchemy)
- O NoSQL (MongoDB)
- Persistencia real de usuarios, posts, métricas

---

## 🎨 Tecnologías Utilizadas

### Backend:
- **Flask 3.0.3:** Framework web
- **Authlib 1.3.2:** OAuth con Google
- **Werkzeug:** Hashing de passwords, utilidades
- **python-dotenv:** Variables de entorno
- **requests:** HTTP client (requerido por Authlib)

### Frontend:
- **Bootstrap 5.3.3:** Framework CSS
- **Leaflet.js:** Mapas interactivos
- **JavaScript Vanilla:** Interactividad
- **Jinja2:** Motor de templates (incluido en Flask)

---

## 🔌 APIs REST

### GET `/api/impact-zones`
**Respuesta:**
```json
[
  {
    "zone": "Centro Histórico",
    "count": 28,
    "lat": 19.434,
    "lng": -99.133
  }
]
```

### GET `/api/dashboard`
**Respuesta:**
```json
{
  "co2_sequestered": 184.5,
  "oxygen_generated": 133.2,
  "water_saved": 740,
  "biodiversity_index": 0.78,
  "plants": [...]
}
```

### POST `/api/dashboard/actions`
**Request:**
```json
{
  "action": "riego",
  "note": "Riego matutino completo"
}
```

---

## 🚀 Puntos de Extensión

### Para Producción:
1. **Base de datos:** Reemplazar MemoryStore con SQLAlchemy
2. **Subida de archivos:** Implementar upload real de imágenes
3. **Pagos:** Integrar pasarela para marketplace
4. **IoT:** Conectar sensores reales para métricas
5. **Notificaciones:** Sistema de alertas para cuidado de plantas
6. **IA:** Recomendaciones personalizadas basadas en datos

### Mejoras de Seguridad:
- Validación más estricta de inputs
- Rate limiting
- CSRF protection
- Sanitización de HTML en posts

---

## 📝 Resumen de Relaciones

```
app.py (Backend)
    ↓ renderiza
templates/*.html (Vistas)
    ↓ extiende
base.html (Layout común)
    ↓ carga
static/css/styles.css (Estilos)
static/js/*.js (Interactividad)
    ↓ consume
app.py → APIs REST (/api/*)
    ↓ usa
MemoryStore (Datos en memoria)
```

**Flujo completo:**
1. Usuario accede a URL → Flask (`app.py`) recibe request
2. Flask valida autenticación (si es necesario)
3. Flask consulta MemoryStore para datos
4. Flask renderiza template HTML con datos
5. Browser carga HTML + CSS + JS
6. JavaScript hace requests a APIs REST si es necesario
7. Flask responde con JSON
8. JavaScript actualiza UI dinámicamente

---

## 🎯 Conclusión

MyGardenVerse es una aplicación **monolítica Flask** con:
- **Backend:** `app.py` maneja toda la lógica
- **Frontend:** Templates HTML + JavaScript vanilla
- **Datos:** MemoryStore (temporal, para producción usar DB)
- **APIs:** Endpoints REST para interactividad dinámica
- **Autenticación:** Sesiones Flask + OAuth opcional

La arquitectura es **simple y escalable**, fácil de entender y modificar, ideal para prototipos y base para producción.


