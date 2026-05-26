<script>
    import { authService } from "../services/auth.svelte.js";

    let username = $state("");
    let password = $state("");
    let error = $state("");

    async function handleLogin(e) {
        e.preventDefault();
        error = "";
        const result = await authService.login(username, password);
        if (!result.success) error = result.message;
    }
</script>

<section class="login-page">
    <form class="login-card" onsubmit={handleLogin}>
        <div class="brand-block">
            <span class="eyebrow">Inventario</span>
            <h1>Acceso al panel</h1>
            <p>Gestiona productos y usuarios según tu rol.</p>
        </div>

        <label>
            Usuario
            <input bind:value={username} placeholder="admin" required />
        </label>

        <label>
            Contraseña
            <input type="password" bind:value={password} placeholder="admin123" required />
        </label>

        {#if error}
            <p class="error">{error}</p>
        {/if}

        <button type="submit">Entrar</button>
    </form>
</section>

<style>
    .login-page {
        min-height: 100vh;
        display: grid;
        place-items: center;
        padding: 24px;
        box-sizing: border-box;
        background:
            linear-gradient(135deg, rgba(37, 99, 235, 0.14), rgba(16, 185, 129, 0.1)),
            #f8fafc;
    }

    .login-card {
        width: min(420px, 100%);
        background: #ffffff;
        border: 1px solid #e2e8f0;
        border-radius: 8px;
        box-shadow: 0 24px 70px rgba(15, 23, 42, 0.16);
        padding: 30px;
        display: grid;
        gap: 18px;
    }

    .brand-block {
        display: grid;
        gap: 6px;
    }

    .eyebrow {
        color: #2563eb;
        font-size: 0.78rem;
        font-weight: 900;
        text-transform: uppercase;
        letter-spacing: 0;
    }

    h1 {
        margin: 0;
        color: #0f172a;
        font-size: 1.8rem;
    }

    p {
        margin: 0;
        color: #64748b;
    }

    label {
        display: grid;
        gap: 7px;
        color: #334155;
        font-weight: 800;
        font-size: 0.9rem;
    }

    input {
        border: 1px solid #cbd5e1;
        border-radius: 6px;
        padding: 12px 13px;
        color: #0f172a;
        font: inherit;
    }

    input:focus {
        outline: none;
        border-color: #2563eb;
        box-shadow: 0 0 0 3px rgba(37, 99, 235, 0.14);
    }

    .error {
        padding: 10px 12px;
        border-radius: 6px;
        background: #fef2f2;
        color: #b91c1c;
        font-weight: 800;
        font-size: 0.9rem;
    }

    button {
        border: 0;
        border-radius: 6px;
        background: #2563eb;
        color: #ffffff;
        cursor: pointer;
        padding: 12px 14px;
        font: inherit;
        font-weight: 900;
    }

    button:hover {
        background: #1d4ed8;
    }
</style>
