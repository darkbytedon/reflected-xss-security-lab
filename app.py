from flask import Flask, request, render_template_string

app = Flask(__name__)

PAGE = """
<!DOCTYPE html>
<html>
<head>
    <title>Day 9 - XSS Training Lab</title>
</head>
<body>
    <h1>Search Portal</h1>

    <form method="GET">
        <input type="text" name="q" placeholder="Enter search term">
        <button type="submit">Search</button>
    </form>

    <h2>Search results</h2>
    <p>You searched for: {{ search_term  }}</p>
</body>
</html>
"""

@app.route("/")
def home():
    search_term = request.args.get("q", "")
    return render_template_string(PAGE, search_term=search_term)

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5004, debug=False)
