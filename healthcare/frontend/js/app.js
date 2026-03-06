// Core App Logic
const App = {
    API_URL: 'http://127.0.0.1:8000',
    init() {
        this.setupTheme();
        this.setupNavigation();
        this.checkAuth();
        this.setupServiceWorker();
    },

    setupTheme() {
        const savedTheme = localStorage.getItem('theme') || 'light';
        document.documentElement.setAttribute('data-theme', savedTheme);

        // Expose toggle globally
        window.toggleTheme = () => {
            const current = document.documentElement.getAttribute('data-theme');
            const target = current === 'light' ? 'dark' : 'light';
            document.documentElement.setAttribute('data-theme', target);
            localStorage.setItem('theme', target);
        };
    },

    setupNavigation() {
        // Highlighting active nav item based on filename
        const filename = location.pathname.split('/').pop() || 'index.html';
        const navItems = document.querySelectorAll('.nav-item');
        navItems.forEach(item => {
            if (item.getAttribute('href') === filename) {
                item.classList.add('active');
            }
        });
    },

    checkAuth() {
        const token = localStorage.getItem('access_token');
        const rawData = localStorage.getItem('user_data');
        const loginPages = ['login.html', 'login-patient.html', 'login-doctor.html', 'login-chw.html', 'login-ngo.html', 'register.html'];
        const isLoginPage = loginPages.some(page => location.pathname.endsWith(page));

        // SECURITY: If this is a fresh reload/tab open, force navigation to the login selection page
        if (!sessionStorage.getItem('tab_session') && !isLoginPage) {
            sessionStorage.setItem('tab_session', 'active');
            location.href = 'login.html';
            return;
        }

        // If no token, always send to login selection
        if (!token && !isLoginPage) {
            location.href = 'login.html';
            return;
        }

        // If token but no user data, logout and re-login (data sync)
        if (token && !rawData && !isLoginPage) {
            this.logout();
            return;
        }
    },

    setupServiceWorker() {
        if ('serviceWorker' in navigator) {
            window.addEventListener('load', () => {
                navigator.serviceWorker.register('service-worker.js')
                    .then(reg => console.log('SW Registered', reg))
                    .catch(err => console.log('SW Failed', err));
            });
        }
    },

    // UI Helper for displaying localized text
    t(key) {
        return key;
    },

    logout() {
        localStorage.clear();
        sessionStorage.clear();
        location.href = 'login.html';
    },

    // UI Helper to show a stylized alert
    alert(title, msg, type = 'success') {
        const authErrors = ["Signature has expired", "Token has been revoked", "Subject must be a string", "Not enough segments"];
        if (typeof msg === 'string' && authErrors.some(err => msg.includes(err))) {
            this.logout();
            return;
        }

        const alertEl = document.createElement('div');
        alertEl.style.cssText = `
            position: fixed; top: 20px; left: 50%; transform: translateX(-50%);
            padding: 1rem 2rem; border-radius: 1rem; z-index: 2000; font-weight: 700;
            box-shadow: 0 10px 15px -3px rgb(0 0 0 / 0.1); color: white;
            background: ${type === 'danger' ? 'var(--danger)' : 'var(--success)'};
            animation: fadeIn 0.3s forwards, fadeOut 0.3s 2.7s forwards;
        `;
        alertEl.textContent = `${title}: ${msg}`;
        document.body.appendChild(alertEl);
        setTimeout(() => alertEl.remove(), 3000);
    }
};

document.addEventListener('DOMContentLoaded', () => App.init());

const style = document.createElement('style');
style.textContent = `
    @keyframes fadeOut { from { opacity: 1; } to { opacity: 0; } }
`;
document.head.appendChild(style);
