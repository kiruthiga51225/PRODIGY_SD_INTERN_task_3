from flask import Flask, render_template, request, redirect

app = Flask(__name__)

contacts = []

@app.route("/")
def home():
    return render_template("index.html", contacts=contacts)


@app.route("/add", methods=["POST"])
def add():
    name = request.form["name"]
    phone = request.form["phone"]
    email = request.form["email"]

    contacts.append({
        "name": name,
        "phone": phone,
        "email": email
    })

    return redirect("/")


@app.route("/delete/<int:index>")
def delete(index):
    contacts.pop(index)
    return redirect("/")


# 🔥 EDIT PAGE
@app.route("/edit/<int:index>")
def edit(index):
    contact = contacts[index]
    return render_template("edit.html", contact=contact, index=index)


# 🔥 UPDATE DATA
@app.route("/update/<int:index>", methods=["POST"])
def update(index):
    contacts[index]["name"] = request.form["name"]
    contacts[index]["phone"] = request.form["phone"]
    contacts[index]["email"] = request.form["email"]

    return redirect("/")


if __name__ == "__main__":
    app.run(debug=True)
