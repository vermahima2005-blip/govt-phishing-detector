const API_BASE_URL = 'http://localhost:5000/api';

// Navigation
document.querySelectorAll('.nav-links a').forEach(link => {
    link.addEventListener('click', (e) => {
        e.preventDefault();
        const targetId = link.getAttribute('href');
        document.querySelector(targetId).scrollIntoView({ behavior: 'smooth' });
        
        document.querySelectorAll('.nav-links a').forEach(l => l.classList.remove('active'));
        link.classList.add('active');
    });
});

// Check Website
document.getElementById('check-btn').addEventListener('click', async () => {
    const url = document.getElementById('url-input').value.trim();
    const resultDiv = document.getElementById('check-result');
    
    if (!url) {
        alert('Please enter a URL');
        return;
    }
    
    resultDiv.innerHTML = '<p>⏳ Checking website...</p>';
    resultDiv.classList.remove('hidden');
    
    try {
        const response = await fetch(`${API_BASE_URL}/check-website`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ url })
        });
        
        const data = await response.json();
        
        let resultClass = 'warning';
        if (data.is_legitimate) {
            resultClass = 'safe';
        } else if (data.confidence < 30) {
            resultClass = 'danger';
        }
        
        let html = `<div class="${resultClass}">
            <h3>${data.message}</h3>
            <p><strong>Confidence Score:</strong> ${data.confidence}%</p>`;
        
        if (data.details) {
            html += `
                <p><strong>Official Name:</strong> ${data.details.name}</p>
                <p><strong>Category:</strong> ${data.details.category}</p>
                <p><strong>Description:</strong> ${data.details.description}</p>
            `;
        } else if (data.reasons) {
            html += '<p><strong>Analysis:</strong></p><ul>';
            data.reasons.forEach(reason => {
                html += `<li>${reason}</li>`;
            });
            html += '</ul>';
        }
        
        if (data.domain) {
            html += `<p><strong>Domain:</strong> ${data.domain}</p>`;
        }
        
        html += '</div>';
        resultDiv.innerHTML = html;
        
    } catch (error) {
        resultDiv.innerHTML = `
            <div class="danger">
                <h3>❌ Connection Error</h3>
                <p>Backend server se connect nahi ho paaya.</p>
                <p>Check karein: Terminal mein 'python app.py' chal raha hai?</p>
            </div>
        `;
    }
});

// Search functionality
document.getElementById('search-btn').addEventListener('click', async () => {
    const query = document.getElementById('search-input').value;
    const resultsDiv = document.getElementById('search-results');
    
    if (!query || query.length < 2) {
        resultsDiv.innerHTML = '<p>⚠️ Enter at least 2 characters to search</p>';
        return;
    }
    
    resultsDiv.innerHTML = '<p>⏳ Searching...</p>';
    
    try {
        const response = await fetch(`${API_BASE_URL}/search?q=${encodeURIComponent(query)}`);
        const data = await response.json();
        
        if (data.results.length === 0) {
            resultsDiv.innerHTML = '<p>❌ No results found</p>';
            return;
        }
        
        let html = '<h3>📌 Search Results:</h3><div class="categories-grid">';
        data.results.forEach(result => {
            html += `
                <div class="category-card">
                    <h3>${result.name}</h3>
                    <p>${result.description}</p>
                    <a href="${result.url}" target="_blank">${result.url}</a>
                    <span class="category-tag">${result.category || result.category}</span>
                </div>
            `;
        });
        html += '</div>';
        
        resultsDiv.innerHTML = html;
        
    } catch (error) {
        resultsDiv.innerHTML = '<p>❌ Error performing search. Please try again.</p>';
    }
});

// Load categories
async function loadCategories(category = 'all') {
    const container = document.getElementById('categories-container');
    container.innerHTML = '<p>⏳ Loading...</p>';
    
    try {
        const response = await fetch(`${API_BASE_URL}/categories`);
        const data = await response.json();
        
        let html = '';
        
        if (category === 'all') {
            for (const [catName, sites] of Object.entries(data)) {
                html += `<h3 style="margin-top: 1rem;">${formatCategoryName(catName)}</h3>`;
                html += '<div class="categories-grid">';
                sites.forEach(site => {
                    html += createCategoryCard(site, catName);
                });
                html += '</div>';
            }
        } else {
            if (data[category]) {
                html += '<div class="categories-grid">';
                data[category].forEach(site => {
                    html += createCategoryCard(site, category);
                });
                html += '</div>';
            } else {
                html = '<p>No websites found in this category.</p>';
            }
        }
        
        container.innerHTML = html;
        
    } catch (error) {
        container.innerHTML = '<p>❌ Error loading categories. Please refresh the page.</p>';
    }
}

function formatCategoryName(category) {
    return category.split('_').map(word => 
        word.charAt(0).toUpperCase() + word.slice(1)
    ).join(' ');
}

function createCategoryCard(site, category) {
    return `
        <div class="category-card">
            <h3>${site.name}</h3>
            <p>${site.description}</p>
            <a href="${site.url}" target="_blank">${site.url}</a>
            <span class="category-tag">${formatCategoryName(category)}</span>
        </div>
    `;
}

// Category filter
document.querySelectorAll('.category-filter').forEach(filter => {
    filter.addEventListener('click', () => {
        document.querySelectorAll('.category-filter').forEach(f => f.classList.remove('active'));
        filter.classList.add('active');
        
        const category = filter.dataset.category;
        loadCategories(category);
    });
});

// Report form
document.getElementById('report-form').addEventListener('submit', async (e) => {
    e.preventDefault();
    
    const url = document.getElementById('report-url').value;
    const description = document.getElementById('report-description').value;
    const messageDiv = document.getElementById('report-message');
    
    try {
        const response = await fetch(`${API_BASE_URL}/report-phishing`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ url, description })
        });
        
        const data = await response.json();
        
        messageDiv.innerHTML = `
            <div class="result-card safe">
                <h3>✅ ${data.message}</h3>
            </div>
        `;
        messageDiv.classList.remove('hidden');
        
        document.getElementById('report-form').reset();
        
        setTimeout(() => {
            messageDiv.classList.add('hidden');
        }, 3000);
        
    } catch (error) {
        messageDiv.innerHTML = `
            <div class="result-card danger">
                <h3>❌ Error submitting report. Please try again.</h3>
            </div>
        `;
        messageDiv.classList.remove('hidden');
    }
});

// Initialize
document.addEventListener('DOMContentLoaded', () => {
    loadCategories('all');
});

// Enter key for URL input
document.getElementById('url-input').addEventListener('keypress', (e) => {
    if (e.key === 'Enter') {
        document.getElementById('check-btn').click();
    }
});