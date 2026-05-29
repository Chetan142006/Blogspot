// User Authentication Module
const auth = (() => {
    const users = JSON.parse(localStorage.getItem('blogUsers')) || [];
    let currentUser = JSON.parse(localStorage.getItem('currentUser')) || null;

    const loginBtn = document.getElementById('login-btn');
    const signupBtn = document.getElementById('signup-btn');
    const loginModal = document.getElementById('login-modal');
    const signupModal = document.getElementById('signup-modal');
    const closeLogin = document.getElementById('close-login');
    const closeSignup = document.getElementById('close-signup');
    const switchToSignup = document.getElementById('switch-to-signup');
    const switchToLogin = document.getElementById('switch-to-login');
    const loginForm = document.getElementById('login-form');
    const signupForm = document.getElementById('signup-form');
    const authSection = document.getElementById('auth-section');
    const userProfile = document.getElementById('user-profile');
    const usernameDisplay = document.getElementById('username-display');
    const userAvatar = document.getElementById('user-avatar');
    const logoutLink = document.getElementById('logout-link');

    const init = () => {
        updateAuthUI();
        bindEvents();
    };

    const updateAuthUI = () => {
        if (currentUser) {
            authSection.style.display = 'none';
            userProfile.style.display = 'flex';
            usernameDisplay.textContent = currentUser.username;
            userAvatar.src = currentUser.avatar || 'assets/default-avatar.svg';
        } else {
            authSection.style.display = 'flex';
            userProfile.style.display = 'none';
        }
    };

    const bindEvents = () => {
        loginBtn.addEventListener('click', () => {
            loginModal.style.display = 'flex';
        });

        signupBtn.addEventListener('click', () => {
            signupModal.style.display = 'flex';
        });

        closeLogin.addEventListener('click', () => {
            loginModal.style.display = 'none';
            loginForm.reset();
            clearMessages(loginForm);
        });

        closeSignup.addEventListener('click', () => {
            signupModal.style.display = 'none';
            signupForm.reset();
            clearMessages(signupForm);
        });

        switchToSignup.addEventListener('click', (e) => {
            e.preventDefault();
            loginModal.style.display = 'none';
            signupModal.style.display = 'flex';
            clearMessages(loginForm);
        });

        switchToLogin.addEventListener('click', (e) => {
            e.preventDefault();
            signupModal.style.display = 'none';
            loginModal.style.display = 'flex';
            clearMessages(signupForm);
        });

        loginForm.addEventListener('submit', handleLogin);
        signupForm.addEventListener('submit', handleSignup);

        logoutLink.addEventListener('click', (e) => {
            e.preventDefault();
            logout();
        });

        window.addEventListener('click', (e) => {
            if (e.target === loginModal) {
                loginModal.style.display = 'none';
                clearMessages(loginForm);
            }
            if (e.target === signupModal) {
                signupModal.style.display = 'none';
                clearMessages(signupForm);
            }
        });
    };

    const clearMessages = (form) => {
        const msg = form.querySelector('.message');
        if (msg) msg.remove();
    };

    const handleLogin = (e) => {
        e.preventDefault();
        clearMessages(loginForm);

        const email = document.getElementById('login-email').value.trim();
        const password = document.getElementById('login-password').value.trim();

        if (!email || !password) {
            showMessage(loginForm, 'Please fill in all fields', 'error');
            return;
        }

        const user = users.find(u => u.email === email);

        if (!user || user.password !== password) {
            showMessage(loginForm, 'Invalid email or password', 'error');
            return;
        }

        currentUser = {
            id: user.id,
            username: user.username,
            email: user.email,
            avatar: user.avatar
        };

        localStorage.setItem('currentUser', JSON.stringify(currentUser));
        updateAuthUI();
        loginModal.style.display = 'none';
        loginForm.reset();

        if (window.showToast) window.showToast('Welcome back, ' + currentUser.username + '!', 'success');

        const event = new CustomEvent('userLoggedIn', { detail: currentUser });
        document.dispatchEvent(event);
    };

    const handleSignup = (e) => {
        e.preventDefault();
        clearMessages(signupForm);

        const username = document.getElementById('signup-username').value.trim();
        const email = document.getElementById('signup-email').value.trim();
        const password = document.getElementById('signup-password').value;
        const confirmPassword = document.getElementById('signup-confirm-password').value;

        if (!username || !email || !password || !confirmPassword) {
            showMessage(signupForm, 'Please fill in all fields', 'error');
            return;
        }

        if (username.length < 3) {
            showMessage(signupForm, 'Username must be at least 3 characters', 'error');
            return;
        }

        if (password.length < 6) {
            showMessage(signupForm, 'Password must be at least 6 characters', 'error');
            return;
        }

        if (password !== confirmPassword) {
            showMessage(signupForm, 'Passwords do not match', 'error');
            return;
        }

        if (users.some(u => u.email === email)) {
            showMessage(signupForm, 'Email already in use', 'error');
            return;
        }

        if (users.some(u => u.username.toLowerCase() === username.toLowerCase())) {
            showMessage(signupForm, 'Username already taken', 'error');
            return;
        }

        const newUser = {
            id: Date.now().toString(),
            username,
            email,
            password,
            avatar: null,
            createdAt: new Date().toISOString()
        };

        users.push(newUser);
        localStorage.setItem('blogUsers', JSON.stringify(users));

        currentUser = {
            id: newUser.id,
            username: newUser.username,
            email: newUser.email,
            avatar: newUser.avatar
        };

        localStorage.setItem('currentUser', JSON.stringify(currentUser));
        updateAuthUI();
        signupModal.style.display = 'none';
        signupForm.reset();

        if (window.showToast) window.showToast('Account created! Welcome, ' + currentUser.username + '!', 'success');

        const event = new CustomEvent('userSignedUp', { detail: currentUser });
        document.dispatchEvent(event);
    };

    const logout = () => {
        const username = currentUser ? currentUser.username : '';
        currentUser = null;
        localStorage.removeItem('currentUser');
        updateAuthUI();

        if (window.showToast) window.showToast('Goodbye, ' + username + '! You have been logged out.', 'info');

        const event = new CustomEvent('userLoggedOut');
        document.dispatchEvent(event);
    };

    const showMessage = (form, message, type) => {
        clearMessages(form);
        const messageElement = document.createElement('div');
        messageElement.className = 'message ' + type + '-message';
        messageElement.textContent = message;
        form.insertBefore(messageElement, form.firstChild);

        setTimeout(() => {
            if (messageElement.parentNode) messageElement.remove();
        }, 4000);
    };

    return {
        init,
        isLoggedIn: () => !!currentUser,
        getCurrentUser: () => currentUser,
        logout
    };
})();

document.addEventListener('DOMContentLoaded', () => {
    auth.init();
});
