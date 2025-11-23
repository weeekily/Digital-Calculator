from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    expression = request.form.get("expression", "")
    result = ""

    if request.method == "POST":
        btn = request.form.get("btn")


        if btn == "C":
            expression = ""
            result = ""


        elif btn == "=":
            try:
                result = eval(expression)
            except:
                result = "Error"

        else:
            expression += btn

    return render_template("index.html", expression=expression, result=result)


if __name__ == "__main__":
    app.run(debug=True)
