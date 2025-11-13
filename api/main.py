from flask import Flask, Response, redirect, request
from typing import Any
import psycopg2
import json

conn = psycopg2.connect("dbname=notes user=noahpistilli")
app = Flask(__name__)

@app.route("/folders/all", methods=["GET"])
def get_all_folders():
    folders_obj: list[dict[str, Any]] = []

    with conn.cursor() as cursor:
        cursor.execute(f"SELECT * FROM folders")
        folders = cursor.fetchall()
        for folder in folders:
            folders_obj.append({
                "id": folder[0],
                "name": folder[1],
            })

    return json.dumps(folders_obj)


@app.route("/folders/<folder_id>", methods=["GET"])
def get_notes_for_folder(folder_id):
    notes_obj = {
        "name": "",
        "notes": [],
    }

    with conn.cursor() as cursor:
        cursor.execute("SELECT id, title, content FROM notes WHERE folder_id = %s", (folder_id,))
        notes = cursor.fetchall()
        for note in notes:
            notes_obj["notes"].append({
                "id": note[0],
                "title": note[1],
                "content": note[2],
            })

        cursor.execute("SELECT name FROM folders WHERE folder_id = %s", (folder_id,))
        folder = cursor.fetchone()
        notes_obj["name"] = folder[0]

    return json.dumps(notes_obj)

@app.route('/notes/delete/<note_id>', methods=['DELETE'])
def delete_note(note_id):
    try:
        with conn.cursor() as cursor:
            cursor.execute("DELETE FROM notes WHERE id=%s", (note_id,))
            conn.commit()
    except psycopg2.Error as e:
        return Response(json.dumps({
            "success": False,
            "error": str(e)
        }), 500)

    return json.dumps({
        "success": True,
    })


@app.route('/notes/all', methods=['GET'])
def get_notes():
    notes_obj: list[dict[str, Any]] = []

    with conn.cursor() as cursor:
        cursor.execute("SELECT id, title, content FROM notes")
        notes = cursor.fetchall()
        for note in notes:
            notes_obj.append({
                "id": note[0],
                "title": note[1],
                "content": note[2],
            })

    return json.dumps(notes_obj)

@app.route('/notes/add', methods=['POST'])
def add_note():
    title = request.form["title"]
    content = request.form["content"]
    folder_id = request.form["folder_id"]
    with conn.cursor() as cursor:
        cursor.execute("INSERT INTO notes (title, content, folder_id) VALUES (%s, %s, %s)", (title, content, folder_id))
        conn.commit()


    return redirect("http://localhost:80/notes")

if __name__ == '__main__':
    app.run(host="::", port=8080, debug=True)
