from flask import Flask
import os

def create_app():
    app = Flask(__name__, template_folder='templates', static_folder='static')
    app.config['SECRET_KEY'] = 'webar-deaf-learning-platform-2025'

    # Serverless filesystems (Vercel) are read-only except /tmp; keep writable paths there
    runtime_tmp = os.environ.get('TMPDIR', '/tmp')
    app.config['RUNTIME_TMP'] = runtime_tmp

    # Best-effort create writable temp dirs; ignore if not needed
    os.makedirs(os.path.join(runtime_tmp, 'qrcodes'), exist_ok=True)
    os.makedirs(os.path.join(runtime_tmp, 'uploads'), exist_ok=True)
    
    # Register blueprints
    from app.routes import main_bp, ar_bp, api_bp
    app.register_blueprint(main_bp)
    app.register_blueprint(ar_bp)
    app.register_blueprint(api_bp)
    
    return app

app = create_app()
