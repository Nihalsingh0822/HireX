from flask import Flask, jsonify, request, send_from_directory
from flask_cors import CORS
from backend.database import db
from backend.models import rawjob
from services.scrapper_services import run_all_scrapers
from worker.html_cleaner import clean_html
import os

app = Flask(__name__, static_folder='../frontend', static_url_path='')

app.config['SQLALCHEMY_DATABASE_URI'] = "postgresql://postgres:Hania%402208@localhost:5432/jobdb"
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)
CORS(app)

with app.app_context():
    db.create_all()


@app.route('/')
def serve_index():
    """Serve the frontend index.html"""
    return send_from_directory(app.static_folder, 'index.html')


@app.route('/scrape', methods=['GET'])
def scrape_and_store():

    jobs = run_all_scrapers()
    inserted_count = 0

    for job in jobs:

        new_job_url = job.get("apply_link")
        existing = rawjob.query.filter_by(apply_url=new_job_url).first()

        if existing:
            print("Duplicate skipped")
        else:

            new_job = rawjob(
                company=job["company"],
                title=job["title"],
                location=job.get("location",) or "Not specified",
                description_raw=job.get("description") or "No description provided",
                apply_url=new_job_url,
                processing_status="pending"
            )

            db.session.add(new_job)
            inserted_count += 1

    db.session.commit()

    jobs_to_clean = rawjob.query.filter(rawjob.description_clean == None).all()

    for job in jobs_to_clean:
        job.description_clean = clean_html(job.description_raw)

    db.session.commit()

    return jsonify({
        "total_scraped": len(jobs),
        "inserted_new": inserted_count
    })


# API Endpoints for Frontend
@app.route('/api/jobs', methods=['GET'])
def get_jobs():
    """Get all jobs with optional filtering"""
    try:
        # Get query parameters
        search = request.args.get('search', '').lower()
        location = request.args.get('location', '')
        job_type = request.args.get('type', '')
        limit = request.args.get('limit', 50, type=int)
        offset = request.args.get('offset', 0, type=int)

        # Build query
        query = rawjob.query

        # Apply filters
        if search:
            query = query.filter(
                (rawjob.title.ilike(f'%{search}%')) |
                (rawjob.company.ilike(f'%{search}%')) |
                (rawjob.description_clean.ilike(f'%{search}%'))
            )

        if location:
            query = query.filter(rawjob.location.ilike(f'%{location}%'))

        if job_type:
            query = query.filter(rawjob.employment_type.ilike(f'%{job_type}%'))

        # Get total count
        total = query.count()

        # Get paginated results
        jobs = query.order_by(rawjob.date_posted.desc()).limit(limit).offset(offset).all()

        jobs_data = [{
            'id': job.id,
            'title': job.title,
            'company': job.company,
            'location': job.location or 'Not specified',
            'description': job.description_clean or job.description_raw,
            'salary': job.salary or 'Not specified',
            'type': job.employment_type or 'Not specified',
            'applyUrl': job.apply_url,
            'postedDate': job.date_posted.strftime('%Y-%m-%d') if job.date_posted else 'Unknown',
            'requirements': job.requirements or [],
            'matchScore': 75 + (hash(job.id) % 20)  # Simple match score calculation
        } for job in jobs]

        return jsonify({
            'success': True,
            'data': jobs_data,
            'total': total,
            'limit': limit,
            'offset': offset
        })

    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@app.route('/api/jobs/<int:job_id>', methods=['GET'])
def get_job(job_id):
    """Get a specific job by ID"""
    try:
        job = rawjob.query.get(job_id)

        if not job:
            return jsonify({
                'success': False,
                'error': 'Job not found'
            }), 404

        job_data = {
            'id': job.id,
            'title': job.title,
            'company': job.company,
            'location': job.location or 'Not specified',
            'description': job.description_clean or job.description_raw,
            'salary': job.salary or 'Not specified',
            'type': job.employment_type or 'Not specified',
            'applyUrl': job.apply_url,
            'postedDate': job.date_posted.strftime('%Y-%m-%d') if job.date_posted else 'Unknown',
            'requirements': job.requirements or [],
            'experience': job.experience or 'Not specified',
            'summary': job.summary or ''
        }

        return jsonify({
            'success': True,
            'data': job_data
        })

    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@app.route('/api/stats', methods=['GET'])
def get_stats():
    """Get job statistics"""
    try:
        total_jobs = rawjob.query.count()
        companies = db.session.query(rawjob.company).distinct().count()

        return jsonify({
            'success': True,
            'data': {
                'totalJobs': total_jobs,
                'uniqueCompanies': companies
            }
        })

    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


if __name__ == '__main__':
    app.run(debug=True)
