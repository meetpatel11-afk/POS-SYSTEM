(function () {
    const STORAGE_KEY = 'pos-theme';
    const root = document.documentElement;
    const body = document.body;

    function applyTheme(theme) {
        root.setAttribute('data-bs-theme', theme);
        [root, body].forEach(function (element) {
            if (!element) return;
            element.classList.remove('theme-light', 'theme-dark');
            element.classList.add('theme-' + theme);
        });
        updateIcon(theme);
    }

    function updateIcon(theme) {
        const toggle = document.getElementById('themeToggle');
        if (!toggle) return;
        const icon = toggle.querySelector('i');
        if (!icon) return;
        if (theme === 'dark') {
            icon.className = 'bi bi-sun';
            toggle.setAttribute('title', 'Switch to Light Mode');
        } else {
            icon.className = 'bi bi-moon-stars';
            toggle.setAttribute('title', 'Switch to Dark Mode');
        }
    }

    function getStoredTheme() {
        const stored = localStorage.getItem(STORAGE_KEY);
        return stored === 'dark' || stored === 'light' ? stored : 'light';
    }

    applyTheme(getStoredTheme());

    document.addEventListener('DOMContentLoaded', function () {
        var toggle = document.getElementById('themeToggle');
        if (!toggle) return;

        toggle.addEventListener('click', function () {
            var current = root.classList.contains('theme-dark') ? 'dark' : 'light';
            var next = current === 'dark' ? 'light' : 'dark';
            localStorage.setItem(STORAGE_KEY, next);
            applyTheme(next);
        });
    });
})();
