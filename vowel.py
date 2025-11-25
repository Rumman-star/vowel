from flask import Flask, request, render_template_string

app = Flask(__name__)

# HTML inside the Python file
html = """
<!DOCTYPE html>
<html>
<head>
    <title>Vowel Counter</title>
    <style>
        body { font-family: Arial; background: #f2f2f2; padding: 20px; }
        .container { background: white; padding: 20px; width: 400px; margin: auto; border-radius: 10px; box-shadow: 0 0 10px #ccc; }
        input, button { padding: 10px; width: 100%; margin-top: 10px; }
    </style>
</head>
<body>
    <div class="container">
        <h2>Vowel Counter App</h2>
        <form method="POST">
            <label>Enter any text:</label>
            <input type="text" name="text" required>
            <button type="submit">Count Vowels</button>
        </form>

        {% if result is not none %}
            <h3>Number of vowels: {{ result }}</h3>
        {% endif %}
    </div>
</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def count_vowels():
    result = None

    if request.method == "POST":
        text = request.form["text"]
        vowels = "aeiouAEIOU"
        result = sum(1 for char in text if char in vowels)

    return render_template_string(html, result=result)

if __name__ == "__main__":
    app.run(debug=True)
