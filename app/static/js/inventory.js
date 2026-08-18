document.addEventListener('DOMContentLoaded', () => {
    const cards = document.querySelectorAll('.inventory-card');
    cards.forEach((card, index) => {
        card.style.animationDelay = `${index * 80}ms`;
        card.classList.add('animate-in');
    });
});
