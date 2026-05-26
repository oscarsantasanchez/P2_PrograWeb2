import { authService } from './auth.svelte.js';

let users = $state([]);
let selected = $state(null);

async function parseError(response) {
    try {
        const body = await response.json();
        return body.message || body.detail || 'No se pudo completar la operación';
    } catch {
        return 'No se pudo completar la operación';
    }
}

export const userService = {
    get list() { return users; },
    get current() { return selected; },
    set current(val) { selected = val; },

    get stats() {
        return {
            total: users.length,
            admins: users.filter(u => u.role === 'admin').length,
            users: users.filter(u => u.role === 'user').length
        };
    },

    async fetchAll() {
        const res = await fetch('http://localhost:3000/usuarios', {
            headers: { 'Authorization': `Bearer ${authService.data.token}` }
        });

        if (!res.ok) throw new Error(await parseError(res));
        users = await res.json();
    },

    async save(userData) {
        const isEdit = !!userData.id;
        const method = isEdit ? 'PUT' : 'POST';
        const url = isEdit
            ? `http://localhost:3000/usuarios/${userData.id}`
            : 'http://localhost:3000/usuarios';

        const payload = { ...userData };
        if (!payload.password) delete payload.password;
        delete payload.id;

        const res = await fetch(url, {
            method,
            headers: {
                'Content-Type': 'application/json',
                'Authorization': `Bearer ${authService.data.token}`
            },
            body: JSON.stringify(payload)
        });

        if (!res.ok) throw new Error(await parseError(res));
        await this.fetchAll();
        selected = null;
    },

    async remove(id) {
        const res = await fetch(`http://localhost:3000/usuarios/${id}`, {
            method: 'DELETE',
            headers: { 'Authorization': `Bearer ${authService.data.token}` }
        });

        if (!res.ok) throw new Error(await parseError(res));
        await this.fetchAll();
    }
};
