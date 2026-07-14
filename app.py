import os
from flask import Flask, send_from_directory, Response

app = Flask(__name__)

# ==============================================================================
# 1. تفعيل حقول الأمان الإلزامية (Security Headers)
# ==============================================================================
@app.after_request
def add_security_headers(response):
    response.headers["Cross-Origin-Opener-Policy"] = "same-origin"
    response.headers["Cross-Origin-Embedder-Policy"] = "require-corp"
    response.headers["Cache-Control"] = "no-cache, no-store, must-revalidate"
    return response

# ==============================================================================
# 2. المسار الرئيسي – يقرأ ملف index.html من نفس المجلد
# ==============================================================================
@app.route('/')
def index():
    # قراءة محتوى ملف index.html الموجود بجانب app.py
    with open('index.html', 'r', encoding='utf-8') as f:
        html_content = f.read()
    return Response(html_content, mimetype='text/html')

# ==============================================================================
# 3. خدمة الملفات الثابتة من نفس المجلد (صور، أيقونات، إلخ)
# ==============================================================================
@app.route('/<path:filename>')
def static_files(filename):
    # إذا كان الملف موجوداً في نفس المجلد، أرسله مباشرة
    if os.path.exists(filename):
        return send_from_directory('.', filename)
    return '', 204  # لا يوجد محتوى

# ==============================================================================
# 4. تشغيل السيرفر
# ==============================================================================
if __name__ == '__main__':
    print("=" * 60)
    print("CBB Server Status: Active (0% Server Compute Mode)")
    print("All heavy video processing runs on the client's device.")
    print("Open your browser at: http://localhost:5000")
    print("=" * 60)
    app.run(debug=True, port=5000)
