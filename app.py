from flask import Flask, render_template, request, send_file
import os

from encryption.encryptor import encrypt_file
from encryption.decryptor import decrypt_file

app = Flask(__name__)

os.makedirs("uploads", exist_ok=True)
os.makedirs("encrypted_files", exist_ok=True)
os.makedirs("decrypted_files", exist_ok=True)

UPLOAD_FOLDER = "uploads"


@app.route("/", methods=["GET", "POST"])
def home():

    message = ""
    download_file = None

    if request.method == "POST":

        uploaded_file = request.files["file"]

        password = request.form["password"]

        action = request.form["action"]

        filepath = os.path.join(
            UPLOAD_FOLDER,
            uploaded_file.filename
        )

        uploaded_file.save(filepath)

        if action == "encrypt":

            output = encrypt_file(
                filepath,
                password
            )

            message = "File encrypted successfully!"
            download_file = output

        elif action == "decrypt":

            output = decrypt_file(
                filepath,
                password
            )

            if output is None:

                message = "Wrong password!"

            else:

                message = "File decrypted successfully!"
                download_file = output

    return render_template(
        "index.html",
        message=message,
        download_file=download_file
    )


@app.route("/download")
def download():

    filepath = request.args.get("file")

    return send_file(
        filepath,
        as_attachment=True
    )


if __name__ == "__main__":
    app.run(debug=True)