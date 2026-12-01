from flask import Flask, request, render_template_string

app = Flask(__name__)

PAGE = """
<!DOCTYPE html>
<html>
<head>
    <title>Intentional Reflected XSS Demonstration</title>
</head>
<body>
    <h1>Search Portal - Vulnerable Version</h1>

    <form method="GET">
        <input type="text" name="q" placeholder="Enter search term">
        <button type="submit">Search</button>
    </form>

    <h2>Search Results</h2>
    <p>You searched for: {{ search_term | safe }}</p>
</body>
</html>
"""


@app.route("/")
def home():
    search_term = request.args.get("q", "")
    return render_template_string(
        PAGE,
        search_term=search_term
    )


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5003, debug=False)
