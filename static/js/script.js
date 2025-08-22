document.addEventListener("DOMContentLoaded", function() {
    // File input display
    const resumeInput = document.getElementById('resume');
    if (resumeInput) {
        resumeInput.addEventListener('change', function() {
            if (this.files.length > 0) {
                const fileName = this.files[0].name;
                const fileSize = (this.files[0].size / 1024 / 1024).toFixed(2); // in MB
                const fileInfo = `Selected: ${fileName} (${fileSize}MB)`;
                
                // Create or update file info display
                let fileInfoEl = document.getElementById('file-info');
                if (!fileInfoEl) {
                    fileInfoEl = document.createElement('div');
                    fileInfoEl.id = 'file-info';
                    fileInfoEl.className = 'mt-2 small text-success';
                    this.parentNode.parentNode.appendChild(fileInfoEl);
                }
                fileInfoEl.textContent = fileInfo;
            }
        });
    }
    
    // Add loading state to form submission
    const analyzeForm = document.querySelector('form');
    if (analyzeForm) {
        analyzeForm.addEventListener('submit', function() {
            const submitBtn = this.querySelector('button[type="submit"]');
            submitBtn.innerHTML = '<span class="spinner-border spinner-border-sm me-2" role="status" aria-hidden="true"></span> Analyzing...';
            submitBtn.disabled = true;
        });
    }
    
    // Initialize tooltips
    const tooltipTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="tooltip"]'));
    if (tooltipTriggerList.length > 0) {
        tooltipTriggerList.map(function (tooltipTriggerEl) {
            return new bootstrap.Tooltip(tooltipTriggerEl);
        });
    }

    // Animate How It Works section
    function animateHowItWorks() {
        const section = document.querySelector('.how-it-works-section');
        if (!section) return;

        const observer = new IntersectionObserver((entries) => {
            if (entries[0].isIntersecting) {
                // Animate the progress bar
                const progressFill = document.querySelector('.progress-fill');
                if (progressFill) progressFill.style.width = '100%';
                
                // Animate each step card with delay
                const stepCards = document.querySelectorAll('.step-card');
                stepCards.forEach((card, index) => {
                    setTimeout(() => {
                        card.classList.add('animated');
                    }, 300 * index);
                });
                
                observer.unobserve(section);
            }
        }, { threshold: 0.3 });
        
        observer.observe(section);
    }
    
    // Handle theme changes for the How It Works section
    function setupThemeChangeHandlers() {
        document.addEventListener('themeChanged', function() {
            // Refresh animations for How It Works section when theme changes
            const stepCards = document.querySelectorAll('.step-card.animated');
            const progressFill = document.querySelector('.progress-fill');
            
            // Only reset animations if section has already been animated
            if (stepCards.length > 0) {
                // Briefly reset animations for smooth transition
                stepCards.forEach(card => card.classList.remove('animated'));
                if (progressFill) progressFill.style.width = '0';
                
                // Reapply animations after a short delay
                setTimeout(() => {
                    if (progressFill) progressFill.style.width = '100%';
                    
                    stepCards.forEach((card, index) => {
                        setTimeout(() => {
                            card.classList.add('animated');
                        }, 100 * index);
                    });
                }, 50);
            }
        });
    }
    
    animateHowItWorks();
    setupThemeChangeHandlers();
});
