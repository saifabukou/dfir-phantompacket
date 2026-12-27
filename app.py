from flask import Flask, request, send_file
import os

app = Flask(__name__)

UPLOAD_DIR = "received_uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

@app.route("/", methods=["GET"])
def home():
    return "<h1>DocumentHelper Service</h1><p>Status: Online</p>"

@app.route("/download/decoy.pdf", methods=["GET"])
def download_decoy():
    decoy_path = "decoy.pdf"
    if not os.path.exists(decoy_path):
        with open(decoy_path, "wb") as f:
            f.write(b"%PDF-1.7\n1 0 obj\n<< /Type /Catalog >>\nendobj\n")
            f.write(b"DFIR PHANTOMPACKET - DECOY DOCUMENT\n" * 20)
    return send_file(decoy_path, as_attachment=True)

@app.route("/upload/<filename>", methods=["POST"])
def upload_file(filename):
    save_path = os.path.join(UPLOAD_DIR, filename)
    with open(save_path, "wb") as f:
        f.write(request.data)
    print(f"[+] Received exfiltrated file: {filename} ({len(request.data)} bytes)")
    return "UPLOAD_OK", 200

if __name__ == "__main__":
    print("[*] PhantomPacket C2 Server listening on http://127.0.0.1:5001")
    app.run(host="127.0.0.1", port=5001, debug=False)