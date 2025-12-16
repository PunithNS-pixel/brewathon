/**
 * WebAR Learning Platform - Main JavaScript
 * Handles interactivity, animations, and utility functions
 */

document.addEventListener('DOMContentLoaded', function() {
    // Initialize page animations
    initializeAnimations();
    
    // Set up event listeners
    setupEventListeners();
    
    // Initialize lesson cards if present
    initializeLessonCards();
});

/**
 * Initialize page animations on load
 */
function initializeAnimations() {
    const elements = document.querySelectorAll('[class*="slide"]');
    elements.forEach((el, index) => {
        el.style.animation = `${el.className.match(/slide\w+/)} 0.6s ease forwards`;
        el.style.animationDelay = `${index * 0.1}s`;
    });
}

/**
 * Setup event listeners for interactive elements
 */
function setupEventListeners() {
    // Navigation menu toggle for mobile
    const navToggle = document.querySelector('.nav-toggle');
    const navMenu = document.querySelector('.nav-menu');
    
    if (navToggle) {
        navToggle.addEventListener('click', () => {
            navMenu.classList.toggle('active');
        });
    }

    // Close mobile menu when link is clicked
    const navLinks = document.querySelectorAll('.nav-menu a');
    navLinks.forEach(link => {
        link.addEventListener('click', () => {
            navMenu?.classList.remove('active');
        });
    });

    // Button hover effects
    const buttons = document.querySelectorAll('.btn');
    buttons.forEach(btn => {
        btn.addEventListener('mouseenter', function() {
            this.style.transform = 'translateY(-2px)';
        });
        btn.addEventListener('mouseleave', function() {
            this.style.transform = 'translateY(0)';
        });
    });
}

/**
 * Initialize lesson cards with hover effects
 */
function initializeLessonCards() {
    const cards = document.querySelectorAll('.lesson-card');
    
    cards.forEach(card => {
        card.addEventListener('mouseenter', function() {
            this.style.transform = 'translateY(-8px)';
        });
        
        card.addEventListener('mouseleave', function() {
            this.style.transform = 'translateY(0)';
        });
    });
}

/**
 * Utility function to fetch QR code
 */
async function fetchQRCode(lessonId) {
    try {
        const response = await fetch(`/api/qrcode/${lessonId}`);
        if (!response.ok) throw new Error('Failed to fetch QR code');
        return await response.json();
    } catch (error) {
        console.error('Error fetching QR code:', error);
        return null;
    }
}

/**
 * Display loading animation
 */
function showLoading(text = 'Loading...') {
    const loader = document.createElement('div');
    loader.className = 'loading';
    loader.innerHTML = `
        <div class="spinner"></div>
        <p>${text}</p>
    `;
    document.body.appendChild(loader);
    return loader;
}

/**
 * Hide loading animation
 */
function hideLoading(loader) {
    if (loader) loader.remove();
}

/**
 * Show notification/toast message
 */
function showNotification(message, type = 'info') {
    const notification = document.createElement('div');
    notification.className = `notification notification-${type}`;
    notification.style.cssText = `
        position: fixed;
        top: 20px;
        right: 20px;
        background: ${type === 'success' ? '#4CAF50' : type === 'error' ? '#f44336' : '#2196F3'};
        color: white;
        padding: 15px 20px;
        border-radius: 4px;
        box-shadow: 0 2px 10px rgba(0,0,0,0.3);
        z-index: 9999;
        animation: slideInDown 0.3s ease;
    `;
    notification.textContent = message;
    
    document.body.appendChild(notification);
    
    setTimeout(() => {
        notification.style.animation = 'slideInUp 0.3s ease';
        setTimeout(() => notification.remove(), 300);
    }, 3000);
}

/**
 * Format file size for display
 */
function formatFileSize(bytes) {
    if (bytes === 0) return '0 Bytes';
    
    const k = 1024;
    const sizes = ['Bytes', 'KB', 'MB', 'GB'];
    const i = Math.floor(Math.log(bytes) / Math.log(k));
    
    return Math.round((bytes / Math.pow(k, i)) * 100) / 100 + ' ' + sizes[i];
}

/**
 * Copy text to clipboard
 */
function copyToClipboard(text) {
    navigator.clipboard.writeText(text).then(() => {
        showNotification('Copied to clipboard!', 'success');
    }).catch(() => {
        showNotification('Failed to copy', 'error');
    });
}

/**
 * Debounce function for performance optimization
 */
function debounce(func, wait) {
    let timeout;
    return function executedFunction(...args) {
        const later = () => {
            clearTimeout(timeout);
            func(...args);
        };
        clearTimeout(timeout);
        timeout = setTimeout(later, wait);
    };
}

/**
 * Smooth scroll to element
 */
function smoothScroll(elementId) {
    const element = document.getElementById(elementId);
    if (element) {
        element.scrollIntoView({ behavior: 'smooth' });
    }
}

/**
 * Add scroll animation to elements
 */
function observeElements() {
    const observer = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.style.animation = 'fadeIn 0.6s ease forwards';
                observer.unobserve(entry.target);
            }
        });
    }, { threshold: 0.1 });

    document.querySelectorAll('[data-observe]').forEach(el => {
        observer.observe(el);
    });
}

// Initialize scroll observer
if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', observeElements);
} else {
    observeElements();
}

/**
 * API helper for consistent requests
 */
const API = {
    async get(endpoint) {
        try {
            const response = await fetch(endpoint);
            if (!response.ok) throw new Error(`HTTP ${response.status}`);
            return await response.json();
        } catch (error) {
            console.error('API GET error:', error);
            throw error;
        }
    },
    
    async post(endpoint, data) {
        try {
            const response = await fetch(endpoint, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify(data)
            });
            if (!response.ok) throw new Error(`HTTP ${response.status}`);
            return await response.json();
        } catch (error) {
            console.error('API POST error:', error);
            throw error;
        }
    }
};

// Export for use in other scripts
window.WebARUtils = {
    fetchQRCode,
    showLoading,
    hideLoading,
    showNotification,
    formatFileSize,
    copyToClipboard,
    debounce,
    smoothScroll,
    API
};
