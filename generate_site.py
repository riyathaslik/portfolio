"""
generate_site.py
-----------------
Builds a static index.html from data.py for local preview or static export.
"""

import html
import os
from data import (
    PROFILE,
    EXPERIENCE,
    PROJECTS,
    EDUCATION,
    CERTIFICATIONS,
    SKILL_COLUMNS,
)

OUT_FILE = "index.html"
esc = lambda v: html.escape(str(v), quote=True)


def hero_photo_html():
    path = PROFILE.get("photo_path") or PROFILE.get("portrait_editorial", "")
    return f"""
    <img class="hero-photo" src="{esc(path)}" alt="{esc(PROFILE['name'])}"
         onerror="this.style.display='none'; document.getElementById('photoPh').style.display='flex';">
    <div class="hero-photo-placeholder" id="photoPh" style="display:none;">
        ADD PHOTO<br>{esc(path)}
    </div>
    """


def kpi_html(metrics):
    cards = "".join(
        f"""<div class="kpi-card"><div class="kpi-value">{esc(k['value'])}</div>
            <div class="kpi-label">{esc(k['label'])}</div></div>"""
        for k in metrics
    )
    return f'<div class="kpi-strip">{cards}</div>'


def skills_html(columns):
    cards = "".join(
        f"""<div class="card reveal"><h4>{esc(col['title'])}</h4>
            {''.join(f'<span class="tag">{esc(it)}</span>' for it in col['items'])}</div>"""
        for col in columns
    )
    return f'<div class="grid-2">{cards}</div>'


def experience_html(experience):
    return "".join(
        f"""<div class="timeline-item reveal">
            <h4>{esc(e['role'])} - {esc(e['company'])}</h4>
            <div class="period">{esc(e['period'])} · {esc(e['location'])}</div>
            <ul>{''.join(f'<li><b>{esc(label)}:</b> {esc(text)}</li>' for label, text in e['points'])}</ul>
        </div>"""
        for e in experience
    )


def projects_html(projects):
    return "".join(
        f"""<div class="card reveal">
            <h4>{esc(p['title'])}</h4>
            <div class="muted" style="margin-bottom:0.6rem;">{esc(p['subtitle'])}</div>
            <p style="margin-bottom:0.6rem;">{esc(p['summary'])}</p>
            <ul>{''.join(f'<li>{esc(h)}</li>' for h in p['highlights'])}</ul>
            {''.join(f'<span class="pill">{esc(s)}</span>' for s in p['stack'])}
        </div>"""
        for p in projects
    )


def edu_cert_html(education, certifications):
    edu = "".join(
        f"<li><b>{esc(e['degree'])}</b> - {esc(e['institution'])}<br><span class='muted'>{esc(e['period'])}</span></li>"
        for e in education
    )
    cert = "".join(
        f"<li><b>{esc(c['title'])}</b> - {esc(c['issuer'])}<br><span class='muted'>{esc(c['note'])}</span></li>"
        for c in certifications
    )
    return f"""<div class="grid-2">
        <div class="card reveal"><h4>Education</h4><ul>{edu}</ul></div>
        <div class="card reveal"><h4>Certifications</h4><ul>{cert}</ul></div>
    </div>"""


def build_html():
    socials = PROFILE.get("socials", {})
    contact_bits = [
        f"<a href='mailto:{esc(PROFILE['email'])}'>{esc(PROFILE['email'])}</a>",
        f"<span>{esc(PROFILE['phone'])}</span>",
    ]
    if socials.get("linkedin"):
        contact_bits.append(f"<a href='{esc(socials['linkedin'])}' target='_blank' rel='noopener'>LinkedIn</a>")
    if socials.get("github"):
        contact_bits.append(f"<a href='{esc(socials['github'])}' target='_blank' rel='noopener'>GitHub</a>")

    title = PROFILE.get("title") or PROFILE["role_short"]
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{esc(PROFILE['name'])} · Portfolio</title>
<meta name="description" content="{esc(PROFILE['tagline'])}">
<link rel="stylesheet" href="style.css">
</head>
<body>

<section class="hero">
    <canvas id="diveCanvas"></canvas>
    <div class="hero-content container">
        {hero_photo_html()}
        <div class="eyebrow">Portfolio</div>
        <h1>{esc(PROFILE['name'])}</h1>
        <div class="role">{esc(title)}</div>
        <div class="tagline">{esc(PROFILE['tagline'])}</div>
        <div class="hero-contact">{''.join(contact_bits)}</div>
    </div>
</section>

<div class="container">
    {kpi_html(PROFILE.get("metrics", []))}
</div>

<div class="container">
    <section class="section reveal">
        <div class="section-head"><div class="eyebrow">01 · Overview</div><h2>Summary</h2></div>
        <div class="card">{esc(PROFILE['summary'])}</div>
    </section>
    <hr class="line">

    <section class="section">
        <div class="section-head reveal"><div class="eyebrow">02 · Capabilities</div><h2>Skills</h2></div>
        {skills_html(SKILL_COLUMNS)}
    </section>
    <hr class="line">

    <section class="section">
        <div class="section-head reveal"><div class="eyebrow">03 · Track Record</div><h2>Experience</h2></div>
        {experience_html(EXPERIENCE)}
    </section>
    <hr class="line">

    <section class="section">
        <div class="section-head reveal"><div class="eyebrow">04 · Projects</div><h2>Selected Work</h2></div>
        {projects_html(PROJECTS)}
    </section>
    <hr class="line">

    <section class="section">
        <div class="section-head reveal"><div class="eyebrow">05 · Foundation</div><h2>Education & Certifications</h2></div>
        {edu_cert_html(EDUCATION, CERTIFICATIONS)}
    </section>
</div>

<footer>© {esc(PROFILE['name'])} · 2026</footer>

<script src="script.js"></script>
</body>
</html>
"""


if __name__ == "__main__":
    html_out = build_html()
    with open(OUT_FILE, "w", encoding="utf-8") as f:
        f.write(html_out)
    size_kb = os.path.getsize(OUT_FILE) / 1024
    print(f"Generated {OUT_FILE} ({size_kb:.1f} KB).")