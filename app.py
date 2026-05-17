from flask import Flask, render_template, request

app = Flask(__name__)
def explain_code(code):
    if "for" in code:
        return "This is a loop that repeats actions."
    elif "while" in code:
        return "This is a while loop that runs until condition is false."
    elif "if" in code:
        return "This is a conditional statement."
    elif "print" in code:
        return "This prints output to the screen."
    elif "def" in code:
        return "This defines a function."
    else:
        return "Basic code explanation not available."


@app.route("/", methods=["GET", "POST"])
def home():
    explanation = ""
    if request.method == "POST":
        code = request.form["code"]
        explanation = explain_code(code)
    return render_template("index.html", explanation=explanation)

if __name__ == "__main__":
    app.run(debug=True)