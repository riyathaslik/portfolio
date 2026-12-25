"""Flask application for Riya Thasli K's editorial Full-Stack & Data Analyst portfolio."""

from __future__ import annotations

import json
import os
import re
import sqlite3
from datetime import datetime, timezone
from pathlib import Path
from urllib import error as urlerror
from urllib import request as urlrequest

from flask import Flask, abort, jsonify, render_template, request, send_from_directory

import data

BASE_DIR = Path(__file__).resolve().parent
IS_VERCEL = bool(os.environ.get("VERCEL"))
DB_PATH = Path("/tmp/portfolio_messages.db") if IS_VERCEL else (BASE_DIR / "portfolio_messages.db")
EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


def create_app() -> Flask:
    app = Flask(__name__)
    app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY", "riya-editorial-portfolio")
    init_db()

    @app.context_processor
    def inject_globals():
        return {
            "profile": data.PROFILE,
            "current_year": datetime.now(timezone.utc).year,
        }

    @app.route("/")
    def home():
        return render_template(
            "index.html",
            hero_backdrops=data.HERO_BACKDROPS,
            practices=data.PRACTICES,
            experience=data.EXPERIENCE,
            projects=data.PROJECTS,
            gallery=data.MEETING_GALLERY,
            skill_columns=data.SKILL_COLUMNS,
            education=data.EDUCATION,
            certifications=data.CERTIFICATIONS,
        )

    @app.route("/project/<slug>")
    def project_detail(slug: str):
        project = next((p for p in data.PROJECTS if p["slug"] == slug), None)
        if not project:
            abort(404)
        related = [p for p in data.PROJECTS if p["slug"] != slug][:2]
        return render_template("project_detail.html", project=project, related=related)

    @app.route("/api/contact", methods=["POST"])
    def api_contact():
        payload = request.get_json(silent=True) or request.form
        name = (payload.get("name") or "").strip()
        email = (payload.get("email") or "").strip()
        subject = (payload.get("subject") or "Portfolio Inquiry").strip()
        message = (payload.get("message") or "").strip()

        if len(name) < 2:
            return jsonify({"ok": False, "error": "Please enter your name."}), 400
        if not EMAIL_RE.match(email):
            return jsonify({"ok": False, "error": "Please provide a valid email address."}), 400
        if len(message) < 10:
            return jsonify({"ok": False, "error": "Please share a brief message (10+ characters)."}), 400
        if len(message) > 3000 or len(subject) > 160 or len(name) > 120:
            return jsonify({"ok": False, "error": "One of the fields is too long."}), 400

        created_at = datetime.now(timezone.utc).isoformat(timespec="seconds")
        record = {
            "name": name,
            "email": email,
            "subject": subject,
            "message": message,
            "created_at": created_at,
        }

        webhook_url = os.environ.get("CONTACT_WEBHOOK_URL")
        if webhook_url:
            try:
                req = urlrequest.Request(
                    webhook_url,
                    data=json.dumps(record).encode("utf-8"),
                    headers={"Content-Type": "application/json"},
                    method="POST",
                )
                with urlrequest.urlopen(req, timeout=10) as resp:
                    if resp.status >= 400:
                        return jsonify({"ok": False, "error": "Could not deliver your message."}), 502
            except (urlerror.URLError, TimeoutError):
                return jsonify({"ok": False, "error": "Could not deliver your message right now."}), 502

        try:
            init_db()
            with sqlite3.connect(DB_PATH, timeout=5) as conn:
                conn.execute(
                    "INSERT INTO messages (name, email, subject, message, created_at) VALUES (?, ?, ?, ?, ?)",
                    (name, email, subject, message, created_at),
                )
                conn.commit()
        except sqlite3.Error:
            if not webhook_url:
                return jsonify({"ok": False, "error": "Message storage is temporarily unavailable."}), 503

        return jsonify({
            "ok": True,
            "message": f"Thank you, {name}. Your note has been received.",
        })

    @app.route("/resume/download")
    def download_resume():
        resume_dir = BASE_DIR / "static" / "resume"
        resume_file = resume_dir / "Riya_Thasli_K_Resume.pdf"
        if not resume_file.is_file():
            abort(404)
        return send_from_directory(
            resume_dir,
            "Riya_Thasli_K_Resume.pdf",
            as_attachment=True,
            download_name="Riya_Thasli_K_Resume.pdf",
        )

    @app.errorhandler(404)
    def not_found(_err):
        return render_template("404.html"), 404

    return app


def init_db() -> None:
    try:
        DB_PATH.parent.mkdir(parents=True, exist_ok=True)
        with sqlite3.connect(DB_PATH, timeout=5) as conn:
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS messages (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL,
                    email TEXT NOT NULL,
                    subject TEXT NOT NULL,
                    message TEXT NOT NULL,
                    created_at TEXT NOT NULL
                )
                """
            )
            conn.commit()
    except sqlite3.Error:
        pass


app = create_app()

if __name__ == "__main__":
    port = int(os.environ.get("PORT", "5000"))
    app.run(host="127.0.0.1", port=port, debug=False)