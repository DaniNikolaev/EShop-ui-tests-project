let users = JSON.parse(localStorage.getItem('registeredUsers')) || [
    { id: 1, email: 'aaa@aaa.com', password: 'password', name: 'Пол' }
];

// Сохранение пользователей в localStorage
function saveUsers() {
    localStorage.setItem('registeredUsers', JSON.stringify(users));
    console.log('Пользователи сохранены в localStorage:', users.length);
}

// Регистрация с сохранением
function register(email, password, name) {
    if (users.some(u => u.email === email)) {
        return { success: false, error: 'Пользователь с таким email уже существует' };
    }

    const newUser = {
        id: Date.now(),
        email,
        password, // В реальном приложении пароль нужно хэшировать!
        name
    };

    users.push(newUser);
    saveUsers(); // Сохраняем в localStorage

    const { password: _, ...userWithoutPassword } = newUser;

    // Автоматически логиним после регистрации
    localStorage.setItem('currentUser', JSON.stringify(userWithoutPassword));

    return { success: true, user: userWithoutPassword };
}

// Инициализация при загрузке страницы
function initAuth() {
    console.log('Загружено пользователей:', users.length);
    updateNavigation();
}

// Проверка авторизации
function isAuthenticated() {
    return localStorage.getItem('currentUser') !== null;
}

// Получение текущего пользователя
function getCurrentUser() {
    const userData = localStorage.getItem('currentUser');
    return userData ? JSON.parse(userData) : null;
}

// Вход
function login(email, password) {
    const user = users.find(u => u.email === email && u.password === password);
    if (user) {
        const { password: _, ...userWithoutPassword } = user; // Убираем пароль из сессии
        localStorage.setItem('currentUser', JSON.stringify(userWithoutPassword));
        return { success: true, user: userWithoutPassword };
    }
    return { success: false, error: 'Неверный email или пароль' };
}

// Регистрация
function register(email, password, name) {
    if (users.some(u => u.email === email)) {
        return { success: false, error: 'Пользователь с таким email уже существует' };
    }

    const newUser = {
        id: Date.now(),
        email,
        password,
        name
    };

    users.push(newUser);
    saveUsers();

    const { password: _, ...userWithoutPassword } = newUser;
    localStorage.setItem('currentUser', JSON.stringify(userWithoutPassword));

    return { success: true, user: userWithoutPassword };
}

// Выход
function logout() {
    localStorage.removeItem('currentUser');
    window.location.href = 'login.html';
}

// Проверка защиты страниц
function protectPage() {
    if (!isAuthenticated() && !window.location.pathname.includes('login.html') &&
        !window.location.pathname.includes('register.html')) {
        window.location.href = 'login.html';
    }
}

// Инициализация
document.addEventListener('DOMContentLoaded', function() {
    protectPage();

    // Обновляем навигацию
    updateNavigation();
    initAuth();
});

function updateNavigation() {
    const authLinks = document.getElementById('authLinks');
    const userInfo = document.getElementById('userInfo');

    if (isAuthenticated()) {
        const user = getCurrentUser();
        if (authLinks) authLinks.classList.add('hidden');
        if (userInfo) {
            userInfo.classList.remove('hidden');
            userInfo.innerHTML = `
                <span>Добро пожаловать, ${user.name}</span>
                <button onclick="logout()" class="btn">Выйти</button>
            `;
        }
    } else {
        if (authLinks) authLinks.classList.remove('hidden');
        if (userInfo) userInfo.classList.add('hidden');
    }
}