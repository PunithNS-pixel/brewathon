from flask import Blueprint, render_template, request, jsonify, send_file, url_for
import qrcode
import os
from io import BytesIO
import json
from datetime import datetime

main_bp = Blueprint('main', __name__)
ar_bp = Blueprint('ar', __name__, url_prefix='/ar')
api_bp = Blueprint('api', __name__, url_prefix='/api')

# Sample lessons database (in-memory for now)
LESSONS = {
    1: {
        'id': 1,
        'title': 'Water Cycle',
        'description': 'How water evaporates, condenses, and precipitates',
        'category': 'Science',
        'model': 'water-cycle.gltf',
        'caption': 'The water cycle shows how water moves between Earth and atmosphere',
        'video_url': None
    },
    2: {
        'id': 2,
        'title': 'Solar System',
        'description': 'Understanding planets and their orbits',
        'category': 'Science',
        'model': 'solar-system.gltf',
        'caption': 'Our solar system consists of the Sun and 8 planets',
        'video_url': None,
        # Embed the AR viewer for this lesson inside the iframe page
        'embed_url': '/ar/view/2'
    },
    3: {
        'id': 3,
        'title': 'Photosynthesis',
        'description': 'How plants convert sunlight to energy',
        'category': 'Biology',
        'model': 'photosynthesis.gltf',
        'caption': 'Plants use sunlight, water, and CO2 to create food',
        'video_url': None
    },
    4: {
        'id': 4,
        'title': 'Earth Tectonic Plates',
        'description': 'How Earth\'s crust moves and creates earthquakes',
        'category': 'Geography',
        'model': 'tectonic-plates.gltf',
        'caption': 'Tectonic plates move slowly and can cause earthquakes',
        'video_url': None
    }
}

@main_bp.route('/')
def index():
    """Home page with lesson catalog"""
    return render_template('index.html', lessons=LESSONS)

@main_bp.route('/teacher/login')
def teacher_login():
    """Teacher login page"""
    return render_template('teacher-login.html')

@main_bp.route('/teacher/dashboard')
def teacher_dashboard():
    """Teacher dashboard with parental controls"""
    return render_template('teacher-dashboard.html', lessons=LESSONS)

@main_bp.route('/dashboard')
def dashboard():
    """Teacher dashboard"""
    return render_template('dashboard.html', lessons=LESSONS)

@main_bp.route('/lesson/<int:lesson_id>')
def lesson_detail(lesson_id):
    """Lesson detail page"""
    lesson = LESSONS.get(lesson_id)
    if not lesson:
        return render_template('404.html'), 404
    return render_template('lesson.html', lesson=lesson, lesson_id=lesson_id)

# ===== AR Routes =====

@ar_bp.route('/view/<int:lesson_id>')
def view_lesson_ar(lesson_id):
    """AR viewer for lessons"""
    lesson = LESSONS.get(lesson_id)
    if not lesson:
        return render_template('404.html'), 404
    return render_template('ar-viewer.html', lesson=lesson)

# ===== Embed Routes =====

@main_bp.route('/embed/<int:lesson_id>')
def embed_lesson(lesson_id):
    """Minimal page that shows an iframe for the lesson."""
    lesson = LESSONS.get(lesson_id)
    if not lesson:
        return render_template('404.html'), 404

    # Allow overriding via query parameter ?u=
    embed_url = request.args.get('u') or lesson.get('embed_url')
    # Fallback to AR viewer if no embed_url defined
    if not embed_url:
        embed_url = url_for('ar.view_lesson_ar', lesson_id=lesson_id)
    return render_template('embed.html', lesson=lesson, embed_url=embed_url)

# ===== API Routes =====

@api_bp.route('/lessons', methods=['GET'])
def get_lessons():
    """Get all lessons as JSON"""
    return jsonify(list(LESSONS.values()))

@api_bp.route('/lessons/<int:lesson_id>', methods=['GET'])
def get_lesson(lesson_id):
    """Get specific lesson"""
    lesson = LESSONS.get(lesson_id)
    if not lesson:
        return jsonify({'error': 'Lesson not found'}), 404
    return jsonify(lesson)

@api_bp.route('/qrcode/<int:lesson_id>', methods=['GET'])
def generate_qrcode(lesson_id):
    """Return external QR code URL that redirects to external webpage."""
    lesson = LESSONS.get(lesson_id)
    if not lesson:
        return jsonify({'error': 'Lesson not found'}), 404
    
    # Use external QR code image URL for all lessons
    external_qr_url = 'https://cdn-aws.web-ar.studio/3191938766/386968/media/qrcode/default-trigger.jpg?dt=1765535809000866'
    embed_url = request.host_url.rstrip('/') + f'/embed/{lesson_id}'
    
    try:
        return jsonify({
            'success': True,
            'qrcode_url': external_qr_url,
            'embed_url': embed_url,
            'lesson_id': lesson_id,
            'title': lesson['title'],
            'message': 'QR code ready to scan'
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@api_bp.route('/qrcode/<int:lesson_id>/download', methods=['GET'])
def download_qrcode(lesson_id):
    """Download QR code as image"""
    lesson = LESSONS.get(lesson_id)
    if not lesson:
        return jsonify({'error': 'Lesson not found'}), 404
    
    # Always point QR to the embed page so the iframe view opens
    target_path = url_for('main.embed_lesson', lesson_id=lesson_id)
    qr_url = request.host_url.rstrip('/') + target_path
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_L,
        box_size=10,
        border=4,
    )
    qr.add_data(qr_url)
    qr.make(fit=True)
    
    img = qr.make_image(fill_color="white", back_color="#1a1a2e")
    
    # Return as image file
    img_io = BytesIO()
    img.save(img_io, 'PNG')
    img_io.seek(0)
    
    return send_file(
        img_io,
        mimetype='image/png',
        as_attachment=True,
        download_name=f"qrcode_lesson_{lesson_id}.png"
    )

# ===== Error Handlers =====

@main_bp.errorhandler(404)
def not_found_error(error):
    """Handle 404 errors"""
    return render_template('404.html'), 404

@main_bp.errorhandler(500)
def internal_error(error):
    """Handle 500 errors"""
    return render_template('404.html'), 500

@api_bp.route('/stats', methods=['GET'])
def get_stats():
    """Get platform statistics"""
    return jsonify({
        'total_lessons': len(LESSONS),
        'categories': list(set(l['category'] for l in LESSONS.values())),
        'timestamp': datetime.now().isoformat()
    })
