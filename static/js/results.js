document.addEventListener('DOMContentLoaded', function() {
    // Set up score circle animation
    const scoreValue = document.getElementById('score-value');
    
    if(scoreValue) {
        const score = parseInt(scoreValue.getAttribute('data-score'));
        const circumference = 2 * Math.PI * 45;
        const dashValue = (score / 100) * circumference;
        
        // Set CSS variable for the dash value
        document.documentElement.style.setProperty('--dash-value', dashValue);
        
        // Add pulse animation for high scores
        const scoreCircle = document.querySelector('.score-container');
        if(score >= 90 && scoreCircle) {
            scoreCircle.classList.add('score-ring-90-plus');
        }
    }
    
    // Animate progress bars with improved visual feedback
    function animateProgressBars() {
        const progressBars = document.querySelectorAll('.progress-fill');
        
        progressBars.forEach((bar, index) => {
            const width = bar.getAttribute('data-width');
            // Stagger animation for better visual effect
            setTimeout(() => {
                bar.style.transform = `scaleX(${width / 100})`;
                
                // Add pulsing effect for low scores to draw attention
                if (bar.classList.contains('low-score')) {
                    bar.style.animation = 'pulse 2s infinite';
                }
                
                // Trigger the shine animation with staggered delay
                bar.style.animationDelay = `${index * 0.3}s`;
            }, 300 + (index * 100));
        });
    }
    
    // Animate sections when they come into view
    function setupAnimations() {
        const animateSections = document.querySelectorAll('.animate-section');
        const observer = new IntersectionObserver((entries) => {
            entries.forEach(entry => {
                if (entry.isIntersecting) {
                    entry.target.classList.add('visible');
                    observer.unobserve(entry.target);
                    
                    // If this is a recommendation section, animate items inside
                    if(entry.target.classList.contains('recommendation-section')) {
                        animateItems('.recommendation-item', 100);
                    }
                    
                    // If this is a keyword section, animate tags
                    if(entry.target.classList.contains('keyword-section')) {
                        animateItems('.keyword-tag', 50);
                    }
                    
                    // If this is a company section, animate badges
                    if(entry.target.classList.contains('company-section')) {
                        animateItems('.company-badge', 50);
                    }
                    
                    // If this is a sections section, animate badges
                    if(entry.target.classList.contains('sections-section')) {
                        animateItems('.section-badge', 50);
                    }
                    
                    // If this is a stats section, animate stats
                    if(entry.target.classList.contains('stats-section')) {
                        animateItems('.stat-card', 100);
                    }
                }
            });
        }, {
            threshold: 0.2
        });
        
        animateSections.forEach(section => {
            observer.observe(section);
        });
    }
    
    // Function to animate items with delay
    function animateItems(selector, delay) {
        const items = document.querySelectorAll(selector);
        items.forEach((item, index) => {
            setTimeout(() => {
                item.style.opacity = '1';
                item.style.transform = 'translateY(0)';
            }, delay * index);
        });
    }
    
    // Initialize animations
    animateProgressBars();
    setupAnimations();
    
    // Specifically target stats section if it's not properly detected
    const statsSection = document.querySelector('.stats-section');
    if (statsSection) {
        const statCards = statsSection.querySelectorAll('.stat-card');
        setTimeout(() => {
            statCards.forEach((card, index) => {
                setTimeout(() => {
                    card.style.opacity = '1';
                    card.style.transform = 'translateY(0)';
                }, 100 * index);
            });
        }, 800); // Slightly delayed to ensure other animations finish
    }
    
    // Add hover effects for progress containers
    const progressContainers = document.querySelectorAll('.progress-container');
    progressContainers.forEach(container => {
        container.addEventListener('mouseenter', function() {
            const label = this.querySelector('.progress-label');
            const value = this.querySelector('.progress-value');
            
            // Emphasize on hover
            if (label && value) {
                label.style.transform = 'translateX(-3px)';
                value.style.transform = 'translateX(3px)';
                value.style.fontWeight = '800';
            }
        });
        
        container.addEventListener('mouseleave', function() {
            const label = this.querySelector('.progress-label');
            const value = this.querySelector('.progress-value');
            
            // Return to normal state
            if (label && value) {
                label.style.transform = 'translateX(0)';
                value.style.transform = 'translateX(0)';
                value.style.fontWeight = '700';
            }
        });
    });
    
    // Handle theme switch events
    document.addEventListener('themeChanged', function() {
        // Refresh animations if theme changes
        setTimeout(() => {
            animateProgressBars();
            
            // Refresh progress container colors
            const progressContainers = document.querySelectorAll('.progress-container');
            progressContainers.forEach(container => {
                const score = container.getAttribute('data-score');
                const label = container.querySelector('.progress-label');
                const value = container.querySelector('.progress-value');
                
                if (label && value) {
                    // Reset and reapply styles
                    label.style.transition = 'color 0.6s ease';
                    value.style.transition = 'color 0.6s ease';
                }
            });
        }, 300);
    });
});
