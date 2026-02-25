const isProd = window.location.hostname !== 'localhost' && window.location.hostname !== '127.0.0.1';
const API_URL = isProd ? 'SUA_URL_DO_RENDER_AQUI' : 'http://localhost:8000';

const UI = {
    notify: (message, type = 'success') => {
        const notifyEl = document.getElementById('notificationArea');
        if (!notifyEl) return;

        const el = document.createElement('div');
        el.className = `notify ${type}`;
        el.innerText = message;
        notifyEl.appendChild(el);

        // Trigger reflow & animation
        setTimeout(() => el.classList.add('show'), 10);

        setTimeout(() => {
            el.classList.remove('show');
            setTimeout(() => el.remove(), 300);
        }, 3000);
    },
    formatCurrency: (value) => {
        return new Intl.NumberFormat('pt-BR', { style: 'currency', currency: 'BRL' }).format(value);
    },
    formatDate: (dateStr) => {
        if (!dateStr) return '';
        const [year, month, day] = dateStr.split('-');
        return `${day}/${month}/${year}`;
    }
};

const Auth = {
    getToken: () => localStorage.getItem('token'),
    setToken: (token) => localStorage.setItem('token', token),
    logout: () => {
        localStorage.removeItem('token');
        window.location.href = 'index.html';
    },
    isAuthenticated: () => !!localStorage.getItem('token'),
    login: async (email, password) => {
        try {
            const formData = new URLSearchParams();
            formData.append('username', email);
            formData.append('password', password);

            const req = await fetch(`${API_URL}/auth/login`, {
                method: 'POST',
                headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
                body: formData
            });

            if (!req.ok) {
                const data = await req.json();
                UI.notify(data.detail || 'Erro ao logar', 'error');
                return false;
            }

            const data = await req.json();
            Auth.setToken(data.access_token);
            return true;
        } catch (e) {
            UI.notify('Erro de conexão com servidor', 'error');
            return false;
        }
    }
};

const API = {
    request: async (endpoint, options = {}) => {
        const headers = { ...options.headers };
        const token = Auth.getToken();

        if (token) {
            headers['Authorization'] = `Bearer ${token}`;
        }

        if (options.body && !(options.body instanceof FormData) && typeof options.body === 'object') {
            options.body = JSON.stringify(options.body);
            headers['Content-Type'] = 'application/json';
        }

        try {
            const res = await fetch(`${API_URL}${endpoint}`, { ...options, headers });
            if (res.status === 401) {
                Auth.logout();
                return null;
            }
            if (!res.ok) {
                const errorData = await res.json().catch(() => ({}));
                UI.notify(errorData.detail || 'Erro na requisição', 'error');
                return null;
            }
            return await res.json();
        } catch (e) {
            UI.notify('Erro na rede. Verifique o servidor.', 'error');
            return null;
        }
    },
    get: (endpoint) => API.request(endpoint, { method: 'GET' }),
    post: (endpoint, body) => API.request(endpoint, { method: 'POST', body }),
    put: (endpoint, body) => API.request(endpoint, { method: 'PUT', body }),
    patch: (endpoint, body) => API.request(endpoint, { method: 'PATCH', body }),
    delete: (endpoint) => API.request(endpoint, { method: 'DELETE' })
};
