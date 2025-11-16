

// Typing Effect with Cursor that Disappears
document.addEventListener('DOMContentLoaded', function() {
    
    const typingText = document.getElementById('typing-text');
    const tagline = document.getElementById('tagline');
    
    if (typingText) {
        const fullText = "Hi, I'm Hana Seyum"; // Change to your name
        const nameStart = fullText.indexOf("Hana Seyum");
        let index = 0;
        
        function type() {
            if (index < fullText.length) {
                // Remove existing cursor
                typingText.innerHTML = typingText.innerHTML.replace('<span class="cursor">|</span>', '');
                
                const currentChar = fullText.charAt(index);
                
                // Check if we're starting the name part
                if (index === nameStart) {
                    typingText.innerHTML += '<span class="cute-name">';
                }
                
                // Add the character
                typingText.innerHTML += currentChar;
                
                // Close the span after the name ends
                if (index === fullText.length - 1) {
                    typingText.innerHTML += '</span>';
                }
                
                // Add blinking cursor
                typingText.innerHTML += '<span class="cursor">|</span>';
                
                index++;
                setTimeout(type, 100); // Typing speed
            } else {
                // Typing finished - remove cursor after a short delay
                setTimeout(() => {
                    const cursor = typingText.querySelector('.cursor');
                    if (cursor) {
                        cursor.style.animation = 'none';
                        cursor.style.opacity = '0';
                        setTimeout(() => cursor.remove(), 300);
                    }
                    
                    // Fade in tagline
                    setTimeout(() => {
                        if (tagline) {
                            tagline.style.transition = 'opacity 0.8s ease';
                            tagline.style.opacity = '1';
                        }
                    }, 200);
                }, 500);
            }
        }
        
        // Start typing after a brief delay
        setTimeout(type, 800);
    }

    // Smooth scrolling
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

    // Highlight active navigation
    const currentLocation = window.location.pathname;
    const navLinks = document.querySelectorAll('.nav-links a');
    
    navLinks.forEach(link => {
        if (link.getAttribute('href') === currentLocation) {
            link.style.color = 'var(--pink)';
            link.style.fontWeight = '700';
        }
    });

    // Scroll animations for blog cards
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

    document.querySelectorAll('.blog-modern-card').forEach(el => {
        el.style.opacity = '0';
        el.style.transform = 'translateY(30px)';
        el.style.transition = 'opacity 0.8s ease, transform 0.8s ease';
        observer.observe(el);
    });

    // Button hover sparkle effect
    document.querySelectorAll('.btn-cute-primary, .btn-cute-secondary, .btn-view-all').forEach(button => {
        button.addEventListener('mouseenter', function() {
            const sparkle = document.createElement('span');
            sparkle.textContent = '✨';
            sparkle.style.cssText = `
                position: absolute;
                font-size: 1.2rem;
                pointer-events: none;
                animation: sparkle-fly 1s ease-out forwards;
            `;
            this.style.position = 'relative';
            this.appendChild(sparkle);
            
            setTimeout(() => sparkle.remove(), 1000);
        });
    });

    // Sparkle animation
    const sparkleStyle = document.createElement('style');
    sparkleStyle.textContent = `
        @keyframes sparkle-fly {
            0% {
                transform: translate(0, 0) scale(0);
                opacity: 1;
            }
            100% {
                transform: translate(${Math.random() * 40 - 20}px, -40px) scale(1);
                opacity: 0;
            }
        }
    `;
    document.head.appendChild(sparkleStyle);

    // Console message
    console.log('%c💕 Welcome to my website! 💕', 'font-size: 20px; color: #ff6b9d; font-weight: bold;');
    console.log('%c✨ Made with love and code! ✨', 'font-size: 14px; color: #e8b4f9;');

});


