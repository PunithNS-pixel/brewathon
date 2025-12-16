"""
Data models for WebAR Learning Platform
"""

class Lesson:
    def __init__(self, id, title, description, category, model, caption, video_url=None):
        self.id = id
        self.title = title
        self.description = description
        self.category = category
        self.model = model
        self.caption = caption
        self.video_url = video_url
    
    def to_dict(self):
        return {
            'id': self.id,
            'title': self.title,
            'description': self.description,
            'category': self.category,
            'model': self.model,
            'caption': self.caption,
            'video_url': self.video_url
        }

class QRCode:
    def __init__(self, lesson_id, url, image_path):
        self.lesson_id = lesson_id
        self.url = url
        self.image_path = image_path
