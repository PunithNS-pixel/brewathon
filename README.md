# 🎓 WebAR Visual Learning Platform for Deaf Students

A modern web-based augmented reality (AR) platform designed to make education more accessible and engaging for deaf students in India. Using 3D visualization and WebAR technology, students can interact with complex concepts through animated 3D models instead of relying solely on verbal explanations.

## 🎯 Features

- **QR Code Integration**: Teachers display QR codes in class, students scan with mobile devices
- **3D AR Visualization**: Interactive 3D models created with Blender that explain concepts visually
- **Text Captions**: All lessons include detailed text captions for easy understanding
- **Sign Language Ready**: Framework for sign language video overlays (ready for integration)
- **Dark Theme UI**: Eye-friendly interface designed for long study sessions
- **Teacher Dashboard**: Manage lessons, generate QR codes, and track student engagement
- **Multiple Lessons**: Science, Biology, Geography, and more
- **Mobile Responsive**: Works seamlessly on smartphones, tablets, and desktops

## 🛠️ Technology Stack

- **Backend**: Flask (Python)
- **Frontend**: HTML5, CSS3, JavaScript
- **3D Rendering**: Three.js
- **QR Code Generation**: qrcode-python
- **Dark Theme**: Custom CSS with WCAG-compliant colors

## 📋 Available Lessons

1. **Water Cycle** - Learn how water moves between Earth and atmosphere
2. **Solar System** - Understand planets and their orbits
3. **Photosynthesis** - How plants convert sunlight into energy
4. **Earth Tectonic Plates** - Plate movements and earthquakes

## 🚀 Installation & Setup

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

### Installation Steps

1. **Clone/Navigate to the project**:
```bash
cd /path/to/webar-platform
```

2. **Install dependencies**:
```bash
pip install -r requirements.txt
```

3. **Run the application**:
```bash
python run.py
```

4. **Access the platform**:
Open your browser and go to:
```
http://localhost:5000
```

## 📱 How to Use

### For Students:
1. Open the home page (http://localhost:5000)
2. Click on any lesson card to view details
3. Click "View in AR" or scan the QR code with your mobile device
4. Interact with the 3D model using the controls:
   - Rotate Left/Right
   - Zoom In/Out
   - Reset view
5. Read the captions to understand the concept

### For Teachers:
1. Go to Teacher Dashboard (http://localhost:5000/dashboard)
2. View all lessons and statistics
3. Generate QR codes for each lesson
4. Download QR codes to print and display in class
5. Print and paste in textbooks or presentation slides

## 🎨 Project Structure

```
webar-platform/
├── app/
│   ├── __init__.py              # Flask app initialization
│   ├── routes.py                # All route handlers
│   ├── models.py                # Data models
│   ├── templates/
│   │   ├── index.html           # Home page
│   │   ├── dashboard.html       # Teacher dashboard
│   │   ├── lesson.html          # Lesson details
│   │   ├── ar-viewer.html       # AR viewer
│   │   └── 404.html             # Error page
│   └── static/
│       ├── css/
│       │   └── style.css        # Dark theme styles
│       ├── js/
│       │   ├── main.js          # Main JavaScript
│       │   ├── dashboard.js     # Dashboard scripts
│       │   └── ar-viewer.js     # AR viewer Three.js code
│       └── models/
│           └── gltf/            # 3D model files (Blender exports)
├── run.py                       # Entry point
├── requirements.txt             # Python dependencies
└── README.md                    # This file
```

## 🔧 API Endpoints

### Public Endpoints
- `GET /` - Home page
- `GET /lesson/<id>` - Lesson details
- `GET /ar/view/<id>` - AR viewer

### Dashboard Endpoints
- `GET /dashboard` - Teacher dashboard

### API Endpoints
- `GET /api/lessons` - Get all lessons (JSON)
- `GET /api/lessons/<id>` - Get specific lesson (JSON)
- `GET /api/qrcode/<id>` - Generate QR code
- `GET /api/qrcode/<id>/download` - Download QR code image
- `GET /api/stats` - Platform statistics

## 🎯 Future Enhancements

- [ ] User authentication system
- [ ] Sign language video integration
- [ ] Custom lesson creation interface
- [ ] Student progress tracking
- [ ] Multi-language support
- [ ] Real Blender 3D model support
- [ ] Cloud storage for models
- [ ] Mobile app wrapper
- [ ] Offline mode support
- [ ] AR capabilities for iOS (WebARKit)

## 🌐 Accessibility Features

- ✅ Dark theme for reduced eye strain
- ✅ WCAG 2.1 Level AA compliant colors
- ✅ Large touch targets for mobile
- ✅ Text captions for all content
- ✅ Sign language video ready (infrastructure)
- ✅ Semantic HTML structure
- ✅ Keyboard navigable interface

## 📝 Customization

### Adding New Lessons

Edit `app/routes.py` and add to the `LESSONS` dictionary:

```python
LESSONS[5] = {
    'id': 5,
    'title': 'New Lesson Title',
    'description': 'Description here',
    'category': 'Category',
    'model': 'model-filename.gltf',
    'caption': 'Caption text for lesson',
    'video_url': None  # Add sign language video URL later
}
```

### Customizing Colors

Edit the CSS variables in `app/static/css/style.css`:

```css
:root {
    --primary-color: #667eea;
    --secondary-color: #764ba2;
    /* More colors... */
}
```

## 🤝 Contributing

This platform is designed to support deaf students in India. Contributions are welcome:
- Add new lessons
- Improve accessibility
- Translate to Indian sign language
- Create 3D Blender models
- Optimize performance

## 📄 License

This project is open-source and created for educational purposes.

## 🙏 Acknowledgments

Built with ❤️ for inclusive education and accessibility.

---

**Made to empower deaf students with visual learning in India**
