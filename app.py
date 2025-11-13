from flask import Flask, render_template, redirect
from werkzeug import exceptions
import requests

app = Flask(__name__)

@app.route("/folders", methods=["GET"])
def list_folders():
    resp = requests.get("http://localhost:8080/folders/all")
    return render_template("folders.html", folders=resp.json())

@app.route("/folders/<folder_id>", methods=["GET"])
def view_folder(folder_id):
    resp = requests.get(f"http://localhost:8080/folders/{folder_id}")
    data = resp.json()

    return render_template("folder.html", name=data["name"], notes=data["notes"])

@app.route("/notes/delete/<note_id>", methods=["POST"])
def delete_note(note_id):
    resp = requests.delete(f"http://localhost:8080/notes/delete/{note_id}")
    if resp.status_code != 200:
        print(resp.status_code)
        return exceptions.InternalServerError()

    return redirect("/notes")

@app.route("/notes/add", methods=["GET", "POST"])
def add_note():
    resp = requests.get("http://localhost:8080/folders/all")
    return render_template("add_note.html", folders=resp.json())

@app.route("/notes")
def list_notes():
    resp = requests.get("http://localhost:8080/notes/all")
    return render_template("index.html", notes=resp.json())


if __name__ == '__main__':
    app.run(host="::", port=80, debug=True)
