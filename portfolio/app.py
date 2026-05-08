from flask import Flask, render_template
from data.profile import PROFILE

app = Flask(__name__)


@app.route("/")
def index():
    # Kelompokkan skill berdasarkan kategori
    skill_categories = {}
    for skill in PROFILE["skills"]:
        cat = skill["category"]
        skill_categories.setdefault(cat, []).append(skill)

    return render_template(
        "index.html",
        profile=PROFILE,
        skill_categories=skill_categories,
    )


@app.route("/ping")
def ping():
    """Health check endpoint — berguna untuk deployment."""
    return {"status": "ok", "name": PROFILE["name"]}


if __name__ == "__main__":
    app.run(debug=True, port=5000)
