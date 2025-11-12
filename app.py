from flask import Flask, render_template, redirect
from werkzeug import exceptions
import requests

app = Flask(__name__)

@app.route("/folders", methods=["GET"])
def list_folders():
    pass

@app.route("/folders/<folder_id>", methods=["GET"])
def view_folder(folder_id):
    pass

@app.route("/notes/delete/<note_id>", methods=["POST"])
def delete_note(note_id):
    pass

@app.route("/notes/add", methods=["GET", "POST"])
def add_note():
    pass

@app.route("/notes")
def list_notes():
    pass

if __name__ == '__main__':
    app.run(host="::", port=80, debug=True)
