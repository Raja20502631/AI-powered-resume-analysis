// Theme Switcher Functionality
document.addEventListener('DOMContentLoaded', () => {
    const themeToggle = document.getElementById('checkbox');
    const mobileThemeToggle = document.getElementById('checkbox-mobile');
    const mobileMenuThemeToggle = document.getElementById('checkbox-mobile-menu');
    const htmlElement = document.documentElement;
    
    // Check for saved theme preference or use OS preference
    const saveTheme = localStorage.getItem('theme');
    const prefersDarkScheme = window.matchMedia('(prefers-color-scheme: dark)');
    
    // Function to switch theme
    function switchTheme(theme) {
        htmlElement.setAttribute('data-bs-theme', theme);
        localStorage.setItem('theme', theme);
        
        // Update checkbox state to match theme for all toggles
        const isDark = (theme === 'dark');
        if (themeToggle) themeToggle.checked = isDark;
        if (mobileThemeToggle) mobileThemeToggle.checked = isDark;
        if (mobileMenuThemeToggle) mobileMenuThemeToggle.checked = isDark;
        
        // Add animation effect
        document.body.classList.add('theme-transition');
        setTimeout(() => {
            document.body.classList.remove('theme-transition');
        }, 1000);
        
        // Dispatch theme change event for other scripts
        const themeChangeEvent = new Event('themeChanged');
        document.dispatchEvent(themeChangeEvent);
    }
    
    // Initialize theme based on preference
    if (savedTheme === 'dark' || (savedTheme === null && prefersDarkScheme.matches)) {
        switchTheme('dark');
    } else {
        switchTheme('light');
    }
    
    // Toggle theme when desktop switch is clicked
    if (themeToggle) {
        themeToggle.addEventListener('change', () => {
            switchTheme(themeToggle.checked ? 'dark' : 'light');
        });
    }
    
    // Toggle theme when mobile header switch is clicked
    if (mobileThemeToggle) {
        mobileThemeToggle.addEventListener('change', () => {
            switchTheme(mobileThemeToggle.checked ? 'dark' : 'light');
        });
    }
    
    // Toggle theme when mobile menu switch is clicked
    if (mobileMenuThemeToggle) {
        mobileMenuThemeToggle.addEventListener('change', () => {
            switchTheme(mobileMenuThemeToggle.checked ? 'dark' : 'light');
        });
    }
    
    // Listen for OS theme changes
    prefersDarkScheme.addEventListener('change', (e) => {
        if (!localStorage.getItem('theme')) {
            // Only auto-switch if user hasn't explicitly set a preference
            switchTheme(e.matches ? 'dark' : 'light');
        }
    });
    
    // Update year in footer
    const yearElement = document.getElementById('current-year');
    if (yearElement) {
        yearElement.innerText = new Date().getFullYear();
    }
    
    // Close mobile menu when clicking on a link
    const navLinks = document.querySelectorAll('.navbar-nav .nav-link');
    const menuToggle = document.querySelector('.navbar-toggler');
    const navbarCollapse = document.querySelector('.navbar-collapse');
    
    if (navLinks && menuToggle && navbarCollapse) {
        navLinks.forEach(link => {
            link.addEventListener('click', () => {
                if (window.innerWidth < 992 && navbarCollapse.classList.contains('show')) {
                    menuToggle.click();
                }
            });
        });
    }
    
    // Check for saved theme preference or use system preference
    const savedTheme = localStorage.getItem('theme');
    const prefersDark = window.matchMedia('(prefers-color-scheme: dark)').matches;
    
    if (savedTheme === 'dark' || (!savedTheme && prefersDark)) {
        document.documentElement.setAttribute('data-bs-theme', 'dark');
        document.getElementById('themeIcon').classList.remove('bi-moon-fill');
        document.getElementById('themeIcon').classList.add('bi-sun-fill');
    } else {
        document.documentElement.setAttribute('data-bs-theme', 'light');
    }
    
    // Theme toggle functionality
    document.getElementById('themeToggle').addEventListener('click', function() {
        const currentTheme = document.documentElement.getAttribute('data-bs-theme');
        const themeIcon = document.getElementById('themeIcon');
        
        if (currentTheme === 'light') {
            document.documentElement.setAttribute('data-bs-theme', 'dark');
            localStorage.setItem('theme', 'dark');
            themeIcon.classList.remove('bi-moon-fill');
            themeIcon.classList.add('bi-sun-fill');
        } else {
            document.documentElement.setAttribute('data-bs-theme', 'light');
            localStorage.setItem('theme', 'light');
            themeIcon.classList.remove('bi-sun-fill');
            themeIcon.classList.add('bi-moon-fill');
        }
    });
});
