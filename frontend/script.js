// State Management
const appState = {
    jobs: [],
    savedJobs: [],
    filteredJobs: [],
    currentView: 'grid',
    currentSection: 'home',
    isDarkTheme: true
};

// API Configuration
const API_BASE_URL = window.location.origin;

// DOM Elements
const jobsContainer = document.getElementById('jobsContainer');
const recommendationsContainer = document.getElementById('recommendationsContainer');
const searchInput = document.getElementById('searchInput');
const locationFilter = document.getElementById('locationFilter');
const typeFilter = document.getElementById('typeFilter');
const jobModal = document.getElementById('jobModal');
const modalClose = document.querySelector('.modal-close');
const themeToggle = document.getElementById('themeToggle');
const navLinks = document.querySelectorAll('.nav-link');
const viewBtns = document.querySelectorAll('.view-btn');
const savedJobsContainer = document.getElementById('savedJobsContainer');
const savedSection = document.getElementById('saved');
const jobsSection = document.getElementById('jobs');
const homeSection = document.getElementById('home');

// Initialize App
document.addEventListener('DOMContentLoaded', () => {
    initializeApp();
});

async function initializeApp() {
    // Load theme preference
    const savedTheme = localStorage.getItem('theme');
    if (savedTheme === 'light') {
        appState.isDarkTheme = false;
        document.body.classList.add('light-theme');
        themeToggle.textContent = '☀️';
    }

    // Fetch jobs from API
    await fetchJobs();

    // Setup event listeners
    setupEventListeners();

    // Load saved jobs from localStorage
    loadSavedJobs();

    // Update stats
    fetchStats();
}

// Fetch Jobs from Backend
async function fetchJobs() {
    try {
        jobsContainer.innerHTML = `
            <div class="loading-spinner">
                <div class="spinner"></div>
                <p>Loading amazing opportunities...</p>
            </div>
        `;

        // Try to fetch from backend API
        const response = await fetch(`${API_BASE_URL}/api/jobs?limit=50`);

        if (!response.ok) {
            throw new Error('API not available');
        }

        const result = await response.json();

        if (result.success && result.data) {
            // Transform API data to app format
            appState.jobs = result.data.map(job => ({
                id: job.id,
                title: job.title,
                company: job.company,
                location: job.location,
                type: job.type,
                salary: job.salary,
                description: job.description,
                tags: job.requirements ? job.requirements.slice(0, 2) : [],
                matchScore: job.matchScore,
                postedDate: job.postedDate,
                applyUrl: job.applyUrl
            }));
        } else {
            // Fallback to mock data if API returns empty
            appState.jobs = generateMockJobs();
        }

        appState.filteredJobs = [...appState.jobs];
        renderJobs();
        renderRecommendations();
    } catch (error) {
        console.error('Error fetching jobs:', error);
        console.log('Falling back to mock data...');

        // Fallback to mock data
        appState.jobs = generateMockJobs();
        appState.filteredJobs = [...appState.jobs];

        renderJobs();
        renderRecommendations();
    }
}

// Fetch Stats from Backend
async function fetchStats() {
    try {
        const response = await fetch(`${API_BASE_URL}/api/stats`);

        if (response.ok) {
            const result = await response.json();
            if (result.success) {
                document.getElementById('totalJobs').textContent = result.data.totalJobs;
                document.getElementById('companiesCount').textContent = result.data.uniqueCompanies;
                return;
            }
        }
    } catch (error) {
        console.error('Error fetching stats:', error);
    }

    // Fallback: calculate from app state
    updateStats();
}

// Generate Mock Jobs (Replace with real API data)
function generateMockJobs() {
    const companies = [
        'Tech Innovations Inc',
        'Digital Futures Co',
        'Cloud Systems Ltd',
        'AI Solutions Pro',
        'Web Dynamics Inc'
    ];

    const roles = [
        'Frontend Developer',
        'Full Stack Engineer',
        'Backend Developer',
        'Product Designer',
        'DevOps Engineer',
        'Data Scientist',
        'UI/UX Designer',
        'Software Architect'
    ];

    const locations = [
        'San Francisco',
        'New York',
        'Remote',
        'Austin',
        'Seattle'
    ];

    const descriptions = [
        'Join our innovative team building cutting-edge web applications. We are looking for talented developers who are passionate about creating amazing user experiences.',
        'Work on challenging problems at scale. Help us build the infrastructure that powers the next generation of applications.',
        'Be part of a creative team designing beautiful and intuitive user interfaces. Your design will impact millions of users worldwide.',
        'Lead technical initiatives and mentor junior developers. Help shape the future of our technology stack.',
        'Work with modern tech stack including React, Node.js, and AWS. Help us scale our platform to millions of users.'
    ];

    const jobs = [];
    for (let i = 0; i < 12; i++) {
        jobs.push({
            id: i,
            title: roles[Math.floor(Math.random() * roles.length)],
            company: companies[Math.floor(Math.random() * companies.length)],
            location: locations[Math.floor(Math.random() * locations.length)],
            type: ['Full-time', 'Part-time', 'Contract'][Math.floor(Math.random() * 3)],
            salary: `$${50 + Math.floor(Math.random() * 150)}k - $${120 + Math.floor(Math.random() * 130)}k`,
            description: descriptions[Math.floor(Math.random() * descriptions.length)],
            tags: ['Remote', 'Startup', 'Growth'].filter(() => Math.random() > 0.5),
            matchScore: 70 + Math.floor(Math.random() * 30),
            postedDate: new Date(Date.now() - Math.random() * 30 * 24 * 60 * 60 * 1000).toLocaleDateString(),
            applyUrl: '#'
        });
    }
    return jobs;
}

// Render Jobs
function renderJobs() {
    if (appState.filteredJobs.length === 0) {
        jobsContainer.innerHTML = `
            <div class="empty-state">
                <p>No jobs found</p>
                <p class="empty-subtitle">Try adjusting your filters</p>
            </div>
        `;
        return;
    }

    jobsContainer.innerHTML = appState.filteredJobs.map(job => `
        <div class="job-card" data-job-id="${job.id}">
            <div class="job-header">
                <div>
                    <h3 class="job-title">${job.title}</h3>
                    <p class="job-company">${job.company}</p>
                </div>
                <button class="save-icon ${appState.savedJobs.includes(job.id) ? 'saved' : ''}" 
                        data-job-id="${job.id}" 
                        onclick="toggleSaveJob(event, ${job.id})">
                    ${appState.savedJobs.includes(job.id) ? '💜' : '🤍'}
                </button>
            </div>
            
            <div class="job-meta">
                <span class="meta-item">📍 ${job.location}</span>
                <span class="meta-item">💼 ${job.type}</span>
                <span class="meta-item">📅 ${job.postedDate}</span>
            </div>

            <div class="job-tags">
                ${job.tags.map(tag => `<span class="tag">${tag}</span>`).join('')}
            </div>

            <p class="job-description">${job.description}</p>

            <div class="job-footer">
                <span class="job-salary">${job.salary}</span>
                <span class="match-badge">✨ ${job.matchScore}% match</span>
            </div>
        </div>
    `).join('');

    // Add click handlers for job cards
    document.querySelectorAll('.job-card').forEach(card => {
        card.addEventListener('click', (e) => {
            if (!e.target.closest('.save-icon')) {
                const jobId = card.dataset.jobId;
                openJobModal(jobId);
            }
        });
    });
}

// Render Recommendations
function renderRecommendations() {
    const recommendations = appState.filteredJobs.slice(0, 3);

    recommendationsContainer.innerHTML = recommendations.map(job => `
        <div class="recommendation-card" data-job-id="${job.id}" onclick="openJobModal(${job.id})">
            <span class="ai-label">✨ AI Curated</span>
            <h3 class="job-title">${job.title}</h3>
            <p class="job-company">${job.company}</p>
            <div class="match-percentage">${job.matchScore}%</div>
            <p style="color: var(--text-secondary); font-size: 0.95rem;">
                Perfect match for your profile
            </p>
            <div class="job-meta" style="margin-top: var(--spacing-lg);">
                <span class="meta-item">📍 ${job.location}</span>
            </div>
        </div>
    `).join('');
}

// Open Job Modal
function openJobModal(jobId) {
    const job = appState.jobs.find(j => j.id == jobId);
    if (!job) return;

    document.getElementById('modalJobTitle').textContent = job.title;
    document.getElementById('modalCompanyName').textContent = job.company;
    document.getElementById('modalLocation').textContent = job.location;
    document.getElementById('modalSalary').textContent = job.salary;
    document.getElementById('modalPosted').textContent = `${job.postedDate}`;
    document.getElementById('modalDescription').textContent = job.description;
    document.getElementById('applyLink').href = job.applyUrl;
    
    // Update modal tags
    const tagsContainer = document.getElementById('modalTags');
    tagsContainer.innerHTML = `
        <span class="tag">${job.type}</span>
        ${job.tags.map(tag => `<span class="tag">${tag}</span>`).join('')}
    `;

    // Update save button
    const saveBtn = document.getElementById('saveJobBtn');
    if (appState.savedJobs.includes(job.id)) {
        saveBtn.classList.add('saved');
        saveBtn.textContent = '💜 Saved';
    } else {
        saveBtn.classList.remove('saved');
        saveBtn.textContent = '🤍 Save';
    }

    jobModal.classList.add('active');
}

// Close Modal
function closeJobModal() {
    jobModal.classList.remove('active');
}

// Toggle Save Job
function toggleSaveJob(e, jobId) {
    e.stopPropagation();
    const index = appState.savedJobs.indexOf(jobId);
    
    if (index > -1) {
        appState.savedJobs.splice(index, 1);
    } else {
        appState.savedJobs.push(jobId);
    }

    saveSavedJobsToStorage();
    renderJobs();
    renderSavedJobs();
    updateSavedCount();

    // Update modal button if modal is open
    if (jobModal.classList.contains('active')) {
        const saveBtn = document.getElementById('saveJobBtn');
        if (appState.savedJobs.includes(jobId)) {
            saveBtn.classList.add('saved');
            saveBtn.textContent = '💜 Saved';
        } else {
            saveBtn.classList.remove('saved');
            saveBtn.textContent = '🤍 Save';
        }
    }
}

// Save Job from Modal
document.addEventListener('click', (e) => {
    if (e.target.id === 'saveJobBtn') {
        // Find the currently open job's ID
        const jobTitle = document.getElementById('modalJobTitle').textContent;
        const job = appState.jobs.find(j => j.title === jobTitle);
        if (job) {
            toggleSaveJob(e, job.id);
        }
    }
});

// Filter & Search Jobs
function filterJobs() {
    const searchTerm = searchInput.value.toLowerCase();
    const location = locationFilter.value;
    const type = typeFilter.value;

    appState.filteredJobs = appState.jobs.filter(job => {
        const matchesSearch = !searchTerm || 
            job.title.toLowerCase().includes(searchTerm) ||
            job.company.toLowerCase().includes(searchTerm) ||
            job.description.toLowerCase().includes(searchTerm);
        
        const matchesLocation = !location || job.location === location;
        const matchesType = !type || job.type === type;

        return matchesSearch && matchesLocation && matchesType;
    });

    renderJobs();
    renderRecommendations();
}

// Setup Event Listeners
function setupEventListeners() {
    // Search and filter
    searchInput.addEventListener('input', filterJobs);
    locationFilter.addEventListener('change', filterJobs);
    typeFilter.addEventListener('change', filterJobs);

    // Modal controls
    modalClose.addEventListener('click', closeJobModal);
    jobModal.addEventListener('click', (e) => {
        if (e.target === jobModal) {
            closeJobModal();
        }
    });

    // Theme toggle
    themeToggle.addEventListener('click', toggleTheme);

    // Navigation
    navLinks.forEach(link => {
        link.addEventListener('click', (e) => {
            e.preventDefault();
            const section = link.dataset.section;
            navigateToSection(section);
        });
    });

    // View toggle
    viewBtns.forEach(btn => {
        btn.addEventListener('click', () => {
            viewBtns.forEach(b => b.classList.remove('active'));
            btn.classList.add('active');
            appState.currentView = btn.dataset.view;
            
            if (btn.dataset.view === 'grid') {
                jobsContainer.style.gridTemplateColumns = 'repeat(auto-fill, minmax(320px, 1fr))';
            } else {
                jobsContainer.style.gridTemplateColumns = '1fr';
            }
        });
    });

    // Share button
    document.getElementById('shareBtn').addEventListener('click', shareJob);
}

// Navigate to Section
function navigateToSection(section) {
    appState.currentSection = section;

    // Update nav links
    navLinks.forEach(link => {
        link.classList.toggle('active', link.dataset.section === section);
    });

    // Hide all sections
    homeSection.style.display = 'none';
    jobsSection.style.display = 'none';
    savedSection.style.display = 'none';

    // Show selected section
    switch(section) {
        case 'home':
            homeSection.style.display = 'flex';
            break;
        case 'jobs':
            jobsSection.style.display = 'block';
            break;
        case 'saved':
            savedSection.style.display = 'block';
            renderSavedJobs();
            break;
        case 'profile':
            navigateToSection('saved'); // For now, profile shows saved jobs
            break;
    }

    // Scroll to top
    window.scrollTo({ top: 0, behavior: 'smooth' });
}

// Render Saved Jobs
function renderSavedJobs() {
    const savedJobs = appState.jobs.filter(job => appState.savedJobs.includes(job.id));

    if (savedJobs.length === 0) {
        savedJobsContainer.innerHTML = `
            <div class="empty-state" style="grid-column: 1 / -1;">
                <p>No saved jobs yet</p>
                <p class="empty-subtitle">Start saving jobs you love!</p>
            </div>
        `;
        return;
    }

    savedJobsContainer.innerHTML = savedJobs.map(job => `
        <div class="job-card" data-job-id="${job.id}">
            <div class="job-header">
                <div>
                    <h3 class="job-title">${job.title}</h3>
                    <p class="job-company">${job.company}</p>
                </div>
                <button class="save-icon saved" data-job-id="${job.id}" onclick="toggleSaveJob(event, ${job.id})">
                    💜
                </button>
            </div>
            
            <div class="job-meta">
                <span class="meta-item">📍 ${job.location}</span>
                <span class="meta-item">💼 ${job.type}</span>
                <span class="meta-item">📅 ${job.postedDate}</span>
            </div>

            <p class="job-description">${job.description}</p>

            <div class="job-footer">
                <span class="job-salary">${job.salary}</span>
                <span class="match-badge">✨ ${job.matchScore}% match</span>
            </div>
        </div>
    `).join('');

    // Add click handlers
    document.querySelectorAll('#savedJobsContainer .job-card').forEach(card => {
        card.addEventListener('click', (e) => {
            if (!e.target.closest('.save-icon')) {
                const jobId = card.dataset.jobId;
                openJobModal(jobId);
            }
        });
    });
}

// Theme Toggle
function toggleTheme() {
    appState.isDarkTheme = !appState.isDarkTheme;

    if (appState.isDarkTheme) {
        document.body.classList.remove('light-theme');
        themeToggle.textContent = '🌙';
        localStorage.setItem('theme', 'dark');
    } else {
        document.body.classList.add('light-theme');
        themeToggle.textContent = '☀️';
        localStorage.setItem('theme', 'light');
    }
}

// Save/Load Saved Jobs from localStorage
function saveSavedJobsToStorage() {
    localStorage.setItem('savedJobs', JSON.stringify(appState.savedJobs));
}

function loadSavedJobs() {
    const saved = localStorage.getItem('savedJobs');
    if (saved) {
        appState.savedJobs = JSON.parse(saved);
    }
    updateSavedCount();
}

function updateSavedCount() {
    document.getElementById('savedCount').textContent = appState.savedJobs.length;
}

// Update Stats
function updateStats() {
    document.getElementById('totalJobs').textContent = appState.jobs.length;
    const uniqueCompanies = new Set(appState.jobs.map(j => j.company));
    document.getElementById('companiesCount').textContent = uniqueCompanies.size;
}

// Share Job
function shareJob() {
    const jobTitle = document.getElementById('modalJobTitle').textContent;
    const jobCompany = document.getElementById('modalCompanyName').textContent;
    const text = `Check out this job: ${jobTitle} at ${jobCompany}. Found on HireX! 🚀`;

    if (navigator.share) {
        navigator.share({
            title: 'HireX Job',
            text: text
        }).catch(err => console.log('Error sharing:', err));
    } else {
        // Fallback: Copy to clipboard
        navigator.clipboard.writeText(text).then(() => {
            alert('Job link copied to clipboard!');
        });
    }
}

// Keyboard navigation
document.addEventListener('keydown', (e) => {
    if (e.key === 'Escape' && jobModal.classList.contains('active')) {
        closeJobModal();
    }
});

// AI Recommendation Logic (simple version)
function getAIRecommendations() {
    // In a real app, this would use ML to recommend jobs
    // For now, just return top matched jobs
    return appState.filteredJobs
        .sort((a, b) => b.matchScore - a.matchScore)
        .slice(0, 3);
}
