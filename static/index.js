// Handle query parameters for direct access
window.addEventListener('load', () => {
    const urlParams = new URLSearchParams(window.location.search);
    const username = urlParams.get('username');
    const profilePic = urlParams.get('profilePic');
    
    if (username && profilePic) {
        window.location.href = `/join-chat?username=${encodeURIComponent(username)}&profilePic=${encodeURIComponent(profilePic)}`;
    }
});

// Add glitch effect to features on hover
document.querySelectorAll('.feature-card').forEach((card, index) => {
    card.addEventListener('mouseenter', () => {
        card.style.animation = 'glitch 0.3s infinite';
    });
    card.addEventListener('mouseleave', () => {
        card.style.animation = 'none';
    });
    
    // Staggered entrance
    setTimeout(() => {
        card.style.opacity = '0';
        card.style.transform = 'translateY(30px)';
        requestAnimationFrame(() => {
            card.style.transition = 'all 0.8s ease';
            card.style.opacity = '1';
            card.style.transform = 'translateY(0)';
        });
    }, index * 300);
});