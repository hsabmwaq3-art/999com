// Mobile Menu Toggle
document.addEventListener('DOMContentLoaded', function() {
    const mobileToggle = document.querySelector('.mobile-menu-toggle');
    const navMenu = document.querySelector('.nav-menu');
    
    if (mobileToggle && navMenu) {
        mobileToggle.addEventListener('click', function() {
            navMenu.classList.toggle('active');
        });
    }

    // Close mobile menu when clicking outside
    document.addEventListener('click', function(e) {
        if (!mobileToggle.contains(e.target) && !navMenu.contains(e.target)) {
            navMenu.classList.remove('active');
        }
    });
});

// Smooth Scrolling
document.querySelectorAll('a[href^="#"]').forEach(anchor => {
    anchor.addEventListener('click', function (e) {
        e.preventDefault();
        const target = document.querySelector(this.getAttribute('href'));
        if (target) {
            target.scrollIntoView({
                behavior: 'smooth',
                block: 'start'
            });
        }
    });
});

// Header Scroll Effect
window.addEventListener('scroll', function() {
    const header = document.querySelector('.header');
    if (window.scrollY > 100) {
        header.style.boxShadow = '0 4px 20px rgba(0,0,0,0.2)';
    } else {
        header.style.boxShadow = '0 2px 10px rgba(0,0,0,0.1)';
    }
});

// FAQ Toggle
document.querySelectorAll('.faq-question').forEach(question => {
    question.addEventListener('click', function() {
        const answer = this.nextElementSibling;
        const isActive = answer.classList.contains('active');
        
        // Close all FAQ answers
        document.querySelectorAll('.faq-answer').forEach(ans => {
            ans.classList.remove('active');
        });
        
        // Open clicked FAQ answer if it wasn't active
        if (!isActive) {
            answer.classList.add('active');
        }
    });
});

// Form Validation
function validateForm(formElement) {
    const inputs = formElement.querySelectorAll('.form-control[required]');
    let isValid = true;
    
    inputs.forEach(input => {
        if (!input.value.trim()) {
            input.style.borderColor = '#e53e3e';
            isValid = false;
        } else {
            input.style.borderColor = '#ddd';
        }
    });
    
    return isValid;
}

// Contact Form Handler
const contactForm = document.querySelector('#contact-form');
if (contactForm) {
    contactForm.addEventListener('submit', function(e) {
        e.preventDefault();
        
        if (validateForm(this)) {
            // Show success message
            const successDiv = document.createElement('div');
            successDiv.className = 'success';
            successDiv.textContent = 'تم إرسال رسالتك بنجاح. سنتواصل معك قريباً.';
            this.insertBefore(successDiv, this.firstChild);
            
            // Reset form
            this.reset();
            
            // Remove success message after 5 seconds
            setTimeout(() => {
                successDiv.remove();
            }, 5000);
        }
    });
}

// Click to Call Tracking
document.querySelectorAll('a[href^="tel:"]').forEach(link => {
    link.addEventListener('click', function() {
        // Track phone call clicks (you can integrate with analytics here)
        console.log('Phone call initiated to:', this.href);
    });
});

// WhatsApp Click Tracking
document.querySelectorAll('a[href*="wa.me"]').forEach(link => {
    link.addEventListener('click', function() {
        // Track WhatsApp clicks (you can integrate with analytics here)
        console.log('WhatsApp chat initiated:', this.href);
    });
});

// Service Card Animations
const observerOptions = {
    threshold: 0.1,
    rootMargin: '0px 0px -50px 0px'
};

const observer = new IntersectionObserver(function(entries) {
    entries.forEach(entry => {
        if (entry.isIntersecting) {
            entry.target.style.opacity = '1';
            entry.target.style.transform = 'translateY(0)';
        }
    });
}, observerOptions);

// Observe service cards for animation
document.querySelectorAll('.service-card, .emirate-card').forEach(card => {
    card.style.opacity = '0';
    card.style.transform = 'translateY(20px)';
    card.style.transition = 'opacity 0.6s ease, transform 0.6s ease';
    observer.observe(card);
});

// Search Functionality
function initializeSearch() {
    const searchInput = document.querySelector('#site-search');
    const searchResults = document.querySelector('#search-results');
    
    if (searchInput && searchResults) {
        searchInput.addEventListener('input', function() {
            const query = this.value.toLowerCase().trim();
            
            if (query.length < 2) {
                searchResults.innerHTML = '';
                return;
            }
            
            // Simple search implementation (you can enhance this)
            const searchableContent = [
                { title: 'ونش دبي', url: '/emirates/dubai.html', description: 'خدمات الونش في دبي' },
                { title: 'ونش أبوظبي', url: '/emirates/abu-dhabi.html', description: 'خدمات الونش في أبوظبي' },
                { title: 'ونش الشارقة', url: '/emirates/sharjah.html', description: 'خدمات الونش في الشارقة' },
                { title: 'صيانة السيارات', url: '/services/maintenance.html', description: 'خدمات صيانة السيارات' },
                { title: 'قطع الغيار', url: '/services/spare-parts.html', description: 'قطع غيار السيارات الأصلية' }
            ];
            
            const results = searchableContent.filter(item => 
                item.title.toLowerCase().includes(query) || 
                item.description.toLowerCase().includes(query)
            );
            
            if (results.length > 0) {
                searchResults.innerHTML = results.map(result => 
                    `<div class="search-result">
                        <h4><a href="${result.url}">${result.title}</a></h4>
                        <p>${result.description}</p>
                    </div>`
                ).join('');
            } else {
                searchResults.innerHTML = '<p>لا توجد نتائج مطابقة لبحثك</p>';
            }
        });
    }
}

// Initialize search when page loads
document.addEventListener('DOMContentLoaded', initializeSearch);

// Emergency Button Animation
function pulseEmergencyButton() {
    const emergencyButtons = document.querySelectorAll('.btn-emergency');
    emergencyButtons.forEach(button => {
        button.classList.add('pulse-animation');
    });
}

// Start emergency button animation
setInterval(pulseEmergencyButton, 3000);

// Lazy Loading for Images
function initializeLazyLoading() {
    const images = document.querySelectorAll('img[loading="lazy"]');
    
    if ('IntersectionObserver' in window) {
        const imageObserver = new IntersectionObserver((entries, observer) => {
            entries.forEach(entry => {
                if (entry.isIntersecting) {
                    const img = entry.target;
                    img.src = img.dataset.src || img.src;
                    img.classList.remove('lazy');
                    imageObserver.unobserve(img);
                }
            });
        });
        
        images.forEach(img => imageObserver.observe(img));
    }
}

// Initialize lazy loading
document.addEventListener('DOMContentLoaded', initializeLazyLoading);

// Back to Top Button
function createBackToTopButton() {
    const backToTopButton = document.createElement('div');
    backToTopButton.className = 'back-to-top';
    backToTopButton.innerHTML = '<i class="fas fa-chevron-up"></i>';
    backToTopButton.style.cssText = `
        position: fixed;
        bottom: 90px;
        left: 20px;
        width: 50px;
        height: 50px;
        background: #1a365d;
        color: white;
        border-radius: 50%;
        display: none;
        align-items: center;
        justify-content: center;
        cursor: pointer;
        z-index: 999;
        transition: all 0.3s;
    `;
    
    document.body.appendChild(backToTopButton);
    
    // Show/hide button based on scroll position
    window.addEventListener('scroll', () => {
        if (window.pageYOffset > 300) {
            backToTopButton.style.display = 'flex';
        } else {
            backToTopButton.style.display = 'none';
        }
    });
    
    // Scroll to top on click
    backToTopButton.addEventListener('click', () => {
        window.scrollTo({
            top: 0,
            behavior: 'smooth'
        });
    });
}

// Create back to top button
document.addEventListener('DOMContentLoaded', createBackToTopButton);

// Local Storage for User Preferences
function saveUserPreference(key, value) {
    localStorage.setItem('carservices_' + key, JSON.stringify(value));
}

function getUserPreference(key) {
    const stored = localStorage.getItem('carservices_' + key);
    return stored ? JSON.parse(stored) : null;
}

// Track Visited Pages
function trackPageVisit() {
    const currentPage = window.location.pathname;
    let visitedPages = getUserPreference('visited_pages') || [];
    
    if (!visitedPages.includes(currentPage)) {
        visitedPages.push(currentPage);
        saveUserPreference('visited_pages', visitedPages);
    }
}

// Initialize page tracking
document.addEventListener('DOMContentLoaded', trackPageVisit);

// Print Functionality
function initializePrintButton() {
    const printButton = document.querySelector('.print-button');
    if (printButton) {
        printButton.addEventListener('click', () => {
            window.print();
        });
    }
}

document.addEventListener('DOMContentLoaded', initializePrintButton);

// Share Functionality
function initializeShareButtons() {
    const shareButtons = document.querySelectorAll('.share-button');
    shareButtons.forEach(button => {
        button.addEventListener('click', (e) => {
            e.preventDefault();
            const url = encodeURIComponent(window.location.href);
            const title = encodeURIComponent(document.title);
            const platform = button.dataset.platform;
            
            let shareUrl = '';
            switch (platform) {
                case 'facebook':
                    shareUrl = `https://www.facebook.com/sharer/sharer.php?u=${url}`;
                    break;
                case 'twitter':
                    shareUrl = `https://twitter.com/intent/tweet?url=${url}&text=${title}`;
                    break;
                case 'whatsapp':
                    shareUrl = `https://wa.me/?text=${title} ${url}`;
                    break;
                case 'telegram':
                    shareUrl = `https://t.me/share/url?url=${url}&text=${title}`;
                    break;
            }
            
            if (shareUrl) {
                window.open(shareUrl, '_blank', 'width=600,height=400');
            }
        });
    });
}

document.addEventListener('DOMContentLoaded', initializeShareButtons);