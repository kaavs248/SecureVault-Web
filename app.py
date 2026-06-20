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

        uploaded_file = request.files.get("file")

        if not uploaded_file or uploaded_file.filename == "":
            message = "❌ Please select a file."
            return render_template(
                "index.html",
                message=message,
                download_file=download_file
            )

        password = request.form.get("password", "")

        if password.strip() == "":
            message = "❌ Please enter a password."
            return render_template(
                "index.html",
                message=message,
                download_file=download_file
            )

        action = request.form.get("action")

        filepath = os.path.join(
            UPLOAD_FOLDER,
            uploaded_file.filename
        )

        uploaded_file.save(filepath)

        try:

            if action == "encrypt":

                output = encrypt_file(
                    filepath,
                    password
                )

                message = "✅ File encrypted successfully!"
                download_file = output

            elif action == "decrypt":

                result = decrypt_file(
                    filepath,
                    password
                )

                if result is None:

                    message = "❌ Wrong password or corrupted file!"

                else:

                    output, integrity_status = result

                    message = (
                        "✅ File decrypted successfully!<br>"
                        + integrity_status
                    )

                    download_file = output

        except Exception as e:

            message = f"❌ Error: {str(e)}"

    return render_template(
        "index.html",
        message=message,
        download_file=download_file
    )


@app.route("/download")
def download():

    filepath = request.args.get("file")

    if not filepath or not os.path.exists(filepath):
        return "File not found", 404

    return send_file(
        filepath,
        as_attachment=True
    )


if __name__ == "__main__":
    app.run(debug=True)