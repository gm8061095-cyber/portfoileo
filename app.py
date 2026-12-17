from flask import Flask, render_template
import content

app = Flask(__name__, static_folder="public", static_url_path="")


@app.route("/")
def home():
    return render_template(
        "index.html",
        site=content.SITE,
        results=content.RESULTS,
        services=content.SERVICES,
        projects=content.PROJECTS,
    )


if __name__ == "__main__":
    app.run(debug=True)
