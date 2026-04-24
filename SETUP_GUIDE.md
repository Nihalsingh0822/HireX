# HireX - AI-Powered Job Portal Frontend

A modern, Gen-Z inspired interactive job portal frontend with real-time search, filtering, AI recommendations, and saved jobs functionality.

## Features

✨ **Modern Design**
- Sleek gradient backgrounds and smooth animations
- Dark and light theme toggle
- Responsive mobile-first design
- Interactive cards with hover effects

🔍 **Smart Search & Filtering**
- Real-time job search across title, company, and description
- Location-based filtering
- Job type filtering (Full-time, Part-time, Contract)
- AI-powered match scoring

💜 **Job Management**
- Save your favorite jobs
- Persistent storage using localStorage
- Quick access to saved jobs section
- Share jobs with others

🤖 **AI Features**
- AI-curated job recommendations
- Match scoring based on relevance
- Smart filtering algorithms

📊 **Statistics & Analytics**
- Live job count tracking
- Company diversity metrics
- Visual statistics dashboard

## Tech Stack

### Frontend
- **HTML5** - Semantic markup
- **CSS3** - Modern styling with CSS variables, gradients, and animations
- **Vanilla JavaScript** - No framework dependencies
- **Responsive Design** - Mobile, tablet, and desktop

### Backend
- **Flask** - Python web framework
- **Flask-CORS** - Cross-origin resource sharing
- **SQLAlchemy** - ORM for database
- **PostgreSQL** - Database

## Installation & Setup

### Prerequisites
- Python 3.8+
- PostgreSQL 12+ (running and accessible)
- Node.js (optional, for development server)

### Step 1: Install Python Dependencies

```bash
pip install -r requirements.txt
```

### Step 2: Configure Database Connection

Update the database URI in `backend/app.py`:

```python
app.config['SQLALCHEMY_DATABASE_URI'] = "postgresql://username:password@localhost:5432/jobdb"
```

Replace:
- `username` - Your PostgreSQL username
- `password` - Your PostgreSQL password
- `jobdb` - Your database name

### Step 3: Initialize Database

```bash
python -c "from backend.app import app; app.app_context().push()"
```

### Step 4: Run the Application

```bash
python -m flask --app backend.app run
```

The application will be available at: **http://localhost:5000**

## Project Structure

```
project/
├── frontend/
│   ├── index.html      # Main HTML structure
│   ├── style.css       # Complete styling (modern design)
│   ├── script.js       # Interactive JavaScript
│   └── index.css       # (Empty - using style.css)
├── backend/
│   ├── app.py          # Flask app & API endpoints
│   ├── models.py       # Database models
│   ├── database.py     # Database configuration
│   └── routes.py       # (API routes in app.py)
├── requirements.txt    # Python dependencies
└── SETUP_GUIDE.md      # This file
```

## API Endpoints

### Get All Jobs
```
GET /api/jobs
Query Parameters:
  - search: String (search term)
  - location: String (location filter)
  - type: String (job type filter)
  - limit: Integer (default: 50)
  - offset: Integer (default: 0)

Response:
{
  "success": true,
  "data": [
    {
      "id": 1,
      "title": "Frontend Developer",
      "company": "Tech Inc",
      "location": "San Francisco",
      "description": "...",
      "salary": "$120k - $180k",
      "type": "Full-time",
      "applyUrl": "https://...",
      "postedDate": "2024-01-15",
      "requirements": [],
      "matchScore": 85
    }
  ],
  "total": 100,
  "limit": 50,
  "offset": 0
}
```

### Get Single Job
```
GET /api/jobs/<id>

Response:
{
  "success": true,
  "data": {
    "id": 1,
    "title": "Frontend Developer",
    ...
  }
}
```

### Get Statistics
```
GET /api/stats

Response:
{
  "success": true,
  "data": {
    "totalJobs": 100,
    "uniqueCompanies": 25
  }
}
```

## Frontend Features

### Navigation
- **Discover** - Hero section with search and trending jobs
- **Jobs** - Browse all available positions
- **Saved** - Access your saved jobs
- **Profile** - User profile (currently shows saved jobs)

### Search & Filtering
- Real-time search across job titles, companies, and descriptions
- Filter by location and job type
- Instant results update

### Job Cards
- Job title and company name
- Location, type, and posting date
- Tags and skills
- Salary range
- AI match percentage
- Save/unsave functionality

### Job Modal
- Detailed job information
- Full job description
- Requirements and experience level
- Apply button linking to job URL
- Share functionality
- Save/unsave from modal

### Theme Toggle
- Switch between dark and light themes
- Preference saved to localStorage
- Smooth theme transitions

### Saved Jobs
- Persistent storage using browser localStorage
- Quick access to saved positions
- Easy removal of saved jobs
- Same card layout as main job list

## Customization

### Colors
Edit the CSS variables in `frontend/style.css`:

```css
:root {
    --primary: #8b5cf6;
    --secondary: #ec4899;
    --accent: #06b6d4;
    --bg-primary: #0f172a;
    --text-primary: #f1f5f9;
    /* ... more variables */
}
```

### Typography
Modify font families and sizes in the CSS file to match your brand.

### Animation Speed
Adjust the `--transition-base`, `--transition-fast`, and `--transition-slow` variables:

```css
--transition-fast: 150ms ease-in-out;
--transition-base: 300ms ease-in-out;
--transition-slow: 500ms ease-in-out;
```

## Browser Support

- Chrome/Edge 90+
- Firefox 88+
- Safari 14+
- Mobile browsers (iOS Safari 14+, Chrome Mobile)

## Performance Considerations

- Lazy loading for job cards (can be added)
- Debounced search to reduce API calls
- Cached job data in state
- Optimized CSS animations using GPU acceleration

## Future Enhancements

- [ ] User authentication and profiles
- [ ] Advanced AI recommendations using ML models
- [ ] Application tracking system
- [ ] Interview scheduling integration
- [ ] Salary comparison tools
- [ ] Company reviews and ratings
- [ ] Push notifications for new jobs
- [ ] Social sharing integration
- [ ] Resume uploading and parsing
- [ ] Video interview support

## Troubleshooting

### Database Connection Error
- Verify PostgreSQL is running
- Check database credentials in `backend/app.py`
- Ensure database exists

### API Not Responding
- Check Flask server is running
- Verify port 5000 is not in use
- Check browser console for CORS errors

### Jobs Not Loading
- Check browser console for errors
- Verify API endpoint is accessible
- Ensure database has job records (run scraper)

### Styling Issues
- Clear browser cache
- Check if style.css is loaded (Network tab)
- Verify CSS variables are supported in browser

## Running the Job Scraper

To populate the database with jobs:

```bash
curl http://localhost:5000/scrape
```

Or call the scraper from Python:

```python
from backend.app import app
from services.scrapper_services import run_all_scrapers

with app.app_context():
    jobs = run_all_scrapers()
    print(f"Scraped {len(jobs)} jobs")
```

## Deployment

### Heroku
1. Add `Procfile`:
```
web: python -m flask --app backend.app run --host=0.0.0.0
```

2. Set environment variables:
```bash
heroku config:set DATABASE_URL=postgresql://...
```

3. Deploy:
```bash
git push heroku main
```

### Docker
1. Create `Dockerfile`:
```dockerfile
FROM python:3.9-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["python", "-m", "flask", "--app", "backend.app", "run", "--host=0.0.0.0"]
```

2. Build and run:
```bash
docker build -t hirex .
docker run -e DATABASE_URL=postgresql://... -p 5000:5000 hirex
```

## License

MIT License - feel free to use this project for any purpose.

## Support

For issues or questions, please check the browser console for error messages or refer to the troubleshooting section above.

---

**Built with ✨ for the future workforce**
