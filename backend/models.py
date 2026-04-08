from backend.database import db
from datetime import datetime

class rawjob(db.Model):
    __tablename__ = 'rawjob'

    id = db.Column(db.Integer, primary_key=True)

    title = db.Column(db.String(255), nullable=False)
    company = db.Column(db.String(255), nullable=False)
    location = db.Column(db.String(255), nullable=True)

    description_raw = db.Column(db.Text, nullable=True)
    description_clean = db.Column(db.Text, nullable=True)
    summary = db.Column(db.Text, nullable=True)

    apply_url = db.Column(db.String(255), nullable=False, unique=True)
    requirements = db.Column(db.JSON, nullable=True)
    experience = db.Column(db.String(100), nullable=True)
    employment_type = db.Column(db.String(100), nullable=True)
    salary = db.Column(db.String(100), nullable=True)

    processing_status = db.Column(db.String(50), default="pending")

    date_posted = db.Column(db.DateTime, default=datetime.utcnow)
    

    def __repr__(self):
        return f"<rawjob {self.title} at {self.company}>"




    
    