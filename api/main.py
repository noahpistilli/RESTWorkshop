from flask import Flask, Response, redirect, request
from werkzeug.exceptions import InternalServerError
from typing import Any
import psycopg2
import json

conn = psycopg2.connect("dbname=notes user=noahpistilli")
app = Flask(__name__)

@app.route("/folders/all", methods=["GET"])
def get_all_folders():
    pass


@app.route("/folders/<folder_id>", methods=["GET"])
def get_notes_for_folder(folder_id):
    pass

@app.route('/notes/delete/<note_id>', methods=['DELETE'])
def delete_note(note_id):
    pass

@app.route('/notes/all', methods=['GET'])
def get_notes():
    pass

@app.route('/notes/add', methods=['POST'])
def add_note():
    pass

if __name__ == '__main__':
    app.run(host="::", port=8080, debug=True)