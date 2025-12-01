// Navigation Active State
document.addEventListener('DOMContentLoaded', function () {
    // Set active navigation link based on current page
    const currentPage = window.location.pathname.split('/').pop() || 'index.html';
    const navLinks = document.querySelectorAll('.nav-links a');

    navLinks.forEach(link => {
        if (link.getAttribute('href') === currentPage) {
            link.classList.add('active');
        }
    });
});

// EmailJS Configuration
// IMPORTANT: Replace these placeholders with your actual EmailJS credentials
// Sign up at https://www.emailjs.com/ to get your credentials
const EMAILJS_CONFIG = {
    serviceID: 'YOUR_SERVICE_ID',      // Replace with your EmailJS Service ID
    templateID: 'YOUR_TEMPLATE_ID',    // Replace with your EmailJS Template ID
    publicKey: 'YOUR_PUBLIC_KEY'       // Replace with your EmailJS Public Key
};

// Initialize EmailJS
(function () {
    if (typeof emailjs !== 'undefined') {
        emailjs.init(EMAILJS_CONFIG.publicKey);
    }
})();

// Contact Form Submission
const contactForm = document.getElementById('contact-form');
if (contactForm) {
    contactForm.addEventListener('submit', function (event) {
        event.preventDefault();

        const formStatus = document.getElementById('form-status');
        const submitButton = contactForm.querySelector('button[type="submit"]');

        // Disable submit button and show loading state
        submitButton.disabled = true;
        submitButton.textContent = 'Sending...';
        formStatus.textContent = '';
        formStatus.style.color = '';

        // Check if EmailJS is loaded
        if (typeof emailjs === 'undefined') {
            formStatus.textContent = 'Error: EmailJS not loaded. Please check your internet connection.';
            formStatus.style.color = '#8B0000';
            submitButton.disabled = false;
            submitButton.textContent = 'Send Message';
            return;
        }

        // Check if credentials are configured
        if (EMAILJS_CONFIG.serviceID === 'YOUR_SERVICE_ID' ||
            EMAILJS_CONFIG.templateID === 'YOUR_TEMPLATE_ID' ||
            EMAILJS_CONFIG.publicKey === 'YOUR_PUBLIC_KEY') {
            formStatus.textContent = 'Please configure EmailJS credentials in main.js';
            formStatus.style.color = '#8B0000';
            submitButton.disabled = false;
            submitButton.textContent = 'Send Message';
            return;
        }

        // Prepare template parameters
        const templateParams = {
            from_name: document.getElementById('name').value,
            from_email: document.getElementById('email').value,
            subject: document.getElementById('subject').value,
            message: document.getElementById('message').value,
            to_email: 'ahmadmobasher2002@email.com'
        };

        // Send email using EmailJS
        emailjs.send(EMAILJS_CONFIG.serviceID, EMAILJS_CONFIG.templateID, templateParams)
            .then(function (response) {
                console.log('SUCCESS!', response.status, response.text);
                formStatus.textContent = 'Message sent successfully! I will get back to you soon.';
                formStatus.style.color = '#006400';
                contactForm.reset();
                submitButton.disabled = false;
                submitButton.textContent = 'Send Message';
            }, function (error) {
                console.error('FAILED...', error);
                formStatus.textContent = 'Failed to send message. Please try again or email directly.';
                formStatus.style.color = '#8B0000';
                submitButton.disabled = false;
                submitButton.textContent = 'Send Message';
            });
    });
}

// Smooth Scrolling for Anchor Links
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
