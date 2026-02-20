from flask import Flask, request, render_template_string

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Number System Calculator</title>
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <style>
        body {
            background: #121212;
            color: white;
            font-family: Arial, sans-serif;
            text-align: center;
            padding: 30px;
        }
        input, select, button {
            width: 90%;
            max-width: 300px;
            padding: 12px;
            margin: 8px 0;
            font-size: 16px;
            border-radius: 8px;
            border: none;
        }
        button {
            background: #1f6aa5;
            color: white;
            cursor: pointer;
        }
        .result {
            margin-top: 15px;
            font-size: 18px;
            word-break: break-all;
        }
    </style>
</head>
<body>

<h2>Number System Calculator</h2>

<form method="post">
    <input name="number" placeholder="Enter number" required>

    <select name="from_base">
        <option value="10">DEC (10)</option>
        <option value="2">BIN (2)</option>
        <option value="8">OCT (8)</option>
        <option value="16">HEX (16)</option>
    </select>

    <select name="to_base">
        <option value="2">BIN (2)</option>
        <option value="8">OCT (8)</option>
        <option value="10">DEC (10)</option>
        <option value="16">HEX (16)</option>
    </select>

    <button type="submit">Convert</button>
</form>

{% if result %}
<div class="result">
    <strong>Result:</strong><br>{{ result }}
</div>
{% endif %}

</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def index():
    result = ""

    if request.method == "POST":
        number = request.form["number"]
        from_base = int(request.form["from_base"])
        to_base = int(request.form["to_base"])

        try:
            value = int(number, from_base)

            if to_base == 10:
                result = str(value)
            elif to_base == 2:
                result = bin(value)[2:]
            elif to_base == 8:
                result = oct(value)[2:]
            elif to_base == 16:
                result = hex(value)[2:].upper()

        except ValueError:
            result = "Input error"

    return render_template_string(HTML, result=result)

if __name__ == "__main__":
    app.run()