// Заглушка данных товаров (на случай если JSON не загрузится)
const fallbackProducts = [
    {
        "id": 1,
        "name": "Ноутбук игровой",
        "price": 89999,
        "category": "Электроника",
        "description": "Мощный игровой ноутбук с процессором Intel Core i7"
    },
    {
        "id": 2,
        "name": "Смартфон",
        "price": 34999,
        "category": "Электроника",
        "description": "Флагманский смартфон с отличной камерой"
    },
    {
        "id": 3,
        "name": "Наушники",
        "price": 7999,
        "category": "Аксессуары",
        "description": "Беспроводные наушники с шумоподавлением"
    },
    {
        "id": 4,
        "name": "Книга по программированию",
        "price": 2499,
        "category": "Книги",
        "description": "Современные методики программирования на Python"
    },
    {
        "id": 5,
        "name": "Кофемашина",
        "price": 45999,
        "category": "Бытовая техника",
        "description": "Автоматическая кофемашина для дома"
    },
    {
        "id": 6,
        "name": "Беспроводная мышь",
        "price": 2999,
        "category": "Аксессуары",
        "description": "Эргономичная беспроводная мышь"
    }
];

// Загрузка товаров
async function loadProducts() {
    try {
        console.log('Загрузка товаров...');
        const response = await fetch('data/products.json');
        if (!response.ok) {
            throw new Error('Файл products.json не найден');
        }
        const products = await response.json();
        console.log('Товары загружены:', products.length);
        displayProducts(products);
    } catch (error) {
        console.error('Ошибка загрузки товаров:', error);
        console.log('Используем fallback данные');
        displayProducts(fallbackProducts);
    }
}

// Отображение товаров
function displayProducts(products) {
    const container = document.getElementById('productsContainer');
    if (!container) {
        console.error('Контейнер товаров не найден');
        return;
    }

    if (products.length === 0) {
        container.innerHTML = `
            <div class="text-center" data-testid="no-products-message">
                <p>Товары временно отсутствуют</p>
            </div>
        `;
        return;
    }

    container.innerHTML = products.map(product => `
        <div class="product-card fade-in" data-category="${product.category}" data-testid="product-card-${product.id}">
            <div class="product-image" data-testid="product-image-${product.id}">
                ${product.name}
            </div>
            <h3 class="product-title" data-testid="product-title-${product.id}">${product.name}</h3>
            <div class="product-price" data-testid="product-price-${product.id}">${formatPrice(product.price)}</div>
            <span class="product-category" data-testid="product-category-${product.id}">${product.category}</span>
            <p class="product-description" data-testid="product-description-${product.id}">${product.description}</p>
            <button class="btn btn-primary" onclick="addToCart(${product.id})" data-testid="add-to-cart-${product.id}">
                🛒 В корзину
            </button>
        </div>
    `).join('');

    console.log('Товары отображены:', products.length);
}

// Форматирование цены
function formatPrice(price) {
    return new Intl.NumberFormat('ru-RU', {
        style: 'currency',
        currency: 'RUB'
    }).format(price);
}

// Заглушка получения товара
function getProductById(productId) {
    return fallbackProducts.find(p => p.id === productId);
}

// Добавление в корзину
function addToCart(productId) {
    if (!isAuthenticated()) {
        showNotification('Пожалуйста, войдите в систему чтобы добавлять товары в корзину', 'error');
        setTimeout(() => {
            window.location.href = 'login.html';
        }, 1500);
        return;
    }

    let cart = JSON.parse(localStorage.getItem('cart')) || [];
    const product = getProductById(productId);

    if (product) {
        const existingItem = cart.find(item => item.id === productId);

        if (existingItem) {
            existingItem.quantity = (existingItem.quantity || 1) + 1;
        } else {
            cart.push({...product, quantity: 1});
        }

        localStorage.setItem('cart', JSON.stringify(cart));
        showNotification('Товар добавлен в корзину! 🎉', 'success');

        // Анимация добавления
        const button = event.target;
        const originalText = button.innerHTML;
        button.innerHTML = '✅ Добавлено';
        button.disabled = true;

        setTimeout(() => {
            button.innerHTML = originalText;
            button.disabled = false;
        }, 2000);
    }
}

// Показ уведомлений
function showNotification(message, type = 'success') {
    const notification = document.createElement('div');
    notification.className = `alert alert-${type}`;
    notification.textContent = message;
    notification.style.position = 'fixed';
    notification.style.top = '20px';
    notification.style.right = '20px';
    notification.style.zIndex = '1000';
    notification.style.minWidth = '300px';

    document.body.appendChild(notification);

    setTimeout(() => {
        notification.remove();
    }, 3000);
}