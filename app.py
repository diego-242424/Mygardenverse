import os
from datetime import datetime
from functools import wraps
from typing import Dict, List, Optional

from authlib.integrations.flask_client import OAuth
from dotenv import load_dotenv
from flask import (
    Flask,
    flash,
    jsonify,
    redirect,
    render_template,
    request,
    session,
    url_for,
)
from werkzeug.security import check_password_hash, generate_password_hash


load_dotenv()


class MemoryStore:
    """Simple in-memory persistence layer with demo data."""

    def __init__(self) -> None:
        self.users: Dict[str, Dict] = {
            "demo@gardenverse.com": {
                "name": "Luna Rivera",
                "password": generate_password_hash("demo123"),
                "avatar": "https://images.unsplash.com/photo-1521572163474-6864f9cf17ab?auto=format&fit=facearea&w=200&h=200&q=80",
            }
        }
        self.posts: List[Dict] = [
            {
                "author": "Luna Rivera",
                "title": "Huerta comunitaria La Floresta",
                "photo": "https://images.unsplash.com/photo-1457530378978-8bac673b8062?auto=format&fit=crop&w=900&q=80",
                "summary": "Compartimos semillas ancestrales y logramos subir 8% la biodiversidad del barrio.",
                "created_at": datetime(2025, 3, 12, 9, 30),
                "likes": 42,
                "tags": ["huerta", "biodiversidad"],
            },
            {
                "author": "Tomás Vega",
                "title": "Jardín vertical en balcones",
                "photo": "https://images.unsplash.com/photo-1501004318641-b39e6451bec6?auto=format&fit=crop&w=900&q=80",
                "summary": "Instalamos sensores de humedad conectados al panel solar del edificio.",
                "created_at": datetime(2025, 5, 6, 18, 15),
                "likes": 31,
                "tags": ["tecnología", "sensores"],
            },
        ]
        self.marketplace_services = [
            {
                "name": "Kits de polinizadores",
                "type": "Producto",
                "provider": "Semillas Aurora",
                "price": 45,
                "description": "Flores nativas y refugios para abejas urbanas.",
            },
            {
                "name": "Diseño de jardín de lluvia",
                "type": "Servicio",
                "provider": "EcoRaíces",
                "price": 180,
                "description": "Captura y reutiliza el agua de tormenta en tu vereda.",
            },
            {
                "name": "Mantenimiento biomimético",
                "type": "Servicio",
                "provider": "Bosque Azul",
                "price": 130,
                "description": "Rutinas mensuales con monitoreo remoto mediante IA.",
            },
        ]
        self.impact_zones = [
            {"zone": "Centro Histórico", "count": 28, "lat": 19.434, "lng": -99.133},
            {"zone": "La Floresta", "count": 17, "lat": 19.428, "lng": -99.148},
            {"zone": "Río Verde", "count": 34, "lat": 19.422, "lng": -99.116},
            {"zone": "Bosques del Sur", "count": 22, "lat": 19.404, "lng": -99.152},
        ]
        self.dashboard = {
            "co2_sequestered": 184.5,
            "oxygen_generated": 133.2,
            "water_saved": 740,
            "biodiversity_index": 0.78,
            "plants": [
                {
                    "name": "Lavanda Munstead",
                    "status": "Salud óptima",
                    "soil_moisture": 62,
                    "sun_hours": 6.5,
                },
                {
                    "name": "Tomate Andino",
                    "status": "Necesita riego ligero",
                    "soil_moisture": 41,
                    "sun_hours": 7.2,
                },
                {
                    "name": "Helecho serrano",
                    "status": "Sombra ideal",
                    "soil_moisture": 71,
                    "sun_hours": 3.1,
                },
            ],
        }

    def get_user(self, email: str) -> Optional[Dict]:
        return self.users.get(email.lower())

    def add_user(self, name: str, email: str, password: Optional[str], avatar: Optional[str]) -> Dict:
        record = {
            "name": name,
            "password": generate_password_hash(password) if password else None,
            "avatar": avatar,
        }
        self.users[email.lower()] = record
        return record

    def add_post(self, author: str, title: str, summary: str, photo: str, tags: List[str]) -> None:
        self.posts.insert(
            0,
            {
                "author": author,
                "title": title,
                "summary": summary,
                "photo": photo,
                "tags": tags,
                "created_at": datetime.utcnow(),
                "likes": 0,
            },
        )


store = MemoryStore()

app = Flask(__name__)
app.secret_key = os.getenv("FLASK_SECRET_KEY", "dev-secret-key")

oauth = OAuth(app)
google = None
if os.getenv("GOOGLE_CLIENT_ID") and os.getenv("GOOGLE_CLIENT_SECRET"):
    google = oauth.register(
        "google",
        client_id=os.getenv("GOOGLE_CLIENT_ID"),
        client_secret=os.getenv("GOOGLE_CLIENT_SECRET"),
        access_token_url="https://oauth2.googleapis.com/token",
        authorize_url="https://accounts.google.com/o/oauth2/auth",
        api_base_url="https://www.googleapis.com/oauth2/v2/",
        userinfo_endpoint="https://openidconnect.googleapis.com/v1/userinfo",
        client_kwargs={"scope": "openid email profile"},
    )


def login_required(view):
    @wraps(view)
    def wrapped(*args, **kwargs):
        if "user_email" not in session:
            flash("Inicia sesión para acceder a esta sección.", "warning")
            return redirect(url_for("auth"))
        return view(*args, **kwargs)

    return wrapped


@app.context_processor
def inject_user():
    email = session.get("user_email")
    user = store.get_user(email) if email else None
    return {"current_user": user, "current_email": email}


@app.route("/", methods=["GET"])
def auth():
    if "user_email" in session:
        return redirect(url_for("dashboard"))
    return render_template("auth.html", google_enabled=google is not None)


@app.post("/login")
def login():
    email = request.form.get("email", "").strip().lower()
    password = request.form.get("password", "")
    user = store.get_user(email)

    if not user or not user["password"] or not check_password_hash(user["password"], password):
        flash("Credenciales inválidas.", "danger")
        return redirect(url_for("auth"))

    session["user_email"] = email
    session["user_name"] = user["name"]
    flash(f"¡Bienvenida/o de nuevo, {user['name']}!", "success")
    return redirect(url_for("dashboard"))


@app.post("/register")
def register():
    name = request.form.get("name", "").strip()
    email = request.form.get("email", "").strip().lower()
    password = request.form.get("password", "")

    if store.get_user(email):
        flash("El usuario ya existe. Inicia sesión.", "warning")
        return redirect(url_for("auth"))

    store.add_user(name=name, email=email, password=password, avatar=None)
    session["user_email"] = email
    session["user_name"] = name
    flash("Registro exitoso.", "success")
    return redirect(url_for("dashboard"))


@app.get("/logout")
def logout():
    session.clear()
    flash("Sesión cerrada correctamente.", "info")
    return redirect(url_for("auth"))


@app.get("/auth/google")
def auth_google():
    if not google:
        flash("Configura las credenciales de Google para activar esta opción.", "warning")
        return redirect(url_for("auth"))
    redirect_uri = url_for("auth_google_callback", _external=True)
    return google.authorize_redirect(redirect_uri)


@app.get("/auth/google/callback")
def auth_google_callback():
    if not google:
        return redirect(url_for("auth"))

    token = google.authorize_access_token()
    user_info = google.get("userinfo").json()
    email = user_info["email"].lower()
    name = user_info.get("name") or user_info.get("given_name") or "Cuidador Verde"
    avatar = user_info.get("picture")

    if not store.get_user(email):
        store.add_user(name=name, email=email, password=None, avatar=avatar)

    session["user_email"] = email
    session["user_name"] = name
    flash("Sesión iniciada con Google.", "success")
    return redirect(url_for("dashboard"))


@app.route("/foro", methods=["GET", "POST"])
@login_required
def forum():
    if request.method == "POST":
        title = request.form.get("title", "").strip()
        summary = request.form.get("summary", "").strip()
        photo = request.form.get("photo", "").strip()
        tags = [tag.strip() for tag in request.form.get("tags", "").split(",") if tag.strip()]

        if not title or not summary:
            flash("El título y la historia son obligatorios.", "danger")
        else:
            author = session.get("user_name") or "Cuidador Verde"
            store.add_post(author=author, title=title, summary=summary, photo=photo, tags=tags)
            flash("Publicación compartida con la red.", "success")
        return redirect(url_for("forum"))

    return render_template("forum.html", posts=store.posts)


@app.route("/marketplace", methods=["GET"])
@login_required
def marketplace():
    return render_template("marketplace.html", listings=store.marketplace_services)


@app.route("/impacto", methods=["GET"])
@login_required
def impact_map():
    return render_template("impact_map.html")


@app.route("/dashboard", methods=["GET"])
@login_required
def dashboard():
    return render_template("dashboard.html", data=store.dashboard)


@app.get("/api/impact-zones")
@login_required
def api_impact_zones():
    return jsonify(store.impact_zones)


@app.get("/api/dashboard")
@login_required
def api_dashboard():
    return jsonify(store.dashboard)


@app.post("/api/dashboard/actions")
@login_required
def api_dashboard_actions():
    action = request.json.get("action")
    note = request.json.get("note")
    return jsonify({"message": "Acción registrada", "action": action, "note": note}), 201


@app.errorhandler(404)
def not_found(_):
    return render_template("404.html"), 404


if __name__ == "__main__":
    app.run(debug=True)

