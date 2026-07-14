import os
from flask import Flask, render_template, send_from_directory

app = Flask(__name__)

# ==============================================================================
# 1. تفعيل حقول الأمان الإلزامية (Security Headers)
# بدون هذه الحقول، متصفح العميل سيرفض تشغيل مكتبة FFmpeg.wasm لأسباب أمنية
# ==============================================================================
@app.after_request
def add_security_headers(response):
    response.headers["Cross-Origin-Opener-Policy"] = "same-origin"
    response.headers["Cross-Origin-Embedder-Policy"] = "require-corp"
    # مسح الكاش أثناء التطوير لضمان ظهور التعديلات فوراً
    response.headers["Cache-Control"] = "no-cache, no-store, must-revalidate"
    return response

# ==============================================================================
# 2. المسار الرئيسي للموقع
# ==============================================================================
@app.route('/')
def index():
    return render_template('index.html')

# ==============================================================================
# 3. حل مشكلة أخطاء الترمنال (404 Not Found) للصور والأيقونات
# ==============================================================================
@app.route('/favicon.ico')
def favicon():
    # سيقوم بجلب الأيقونة من مجلد static إذا كانت موجودة، وإلا سيتجاهل الأمر بصمت
    if os.path.exists(os.path.join(app.root_path, 'static', 'favicon.ico')):
        return send_from_directory(os.path.join(app.root_path, 'static'), 'favicon.ico', mimetype='image/vnd.microsoft.icon')
    return '', 204  # إرجاع حالة "لا يوجد محتوى" لمنع ظهور خطأ 404

@app.route('/logo.png')
def logo():
    if os.path.exists(os.path.join(app.root_path, 'static', 'logo.png')):
        return send_from_directory(os.path.join(app.root_path, 'static'), 'logo.png', mimetype='image/png')
    return '', 204

if __name__ == '__main__':
    print("=" * 60)
    print("CBB Server Status: Active (0% Server Compute Mode)")
    print("All heavy video processing now runs on the client's device.")
    print("Open your browser at: http://localhost:5000")
    print("=" * 60)
    
    # تشغيل السيرفر
    app.run(debug=True, port=5000)