<script>
    import { userService } from "../services/users.svelte.js";

    let { onCancel, onSaved } = $props();

    let username = $state(userService.current?.username || "");
    let password = $state("");
    let role = $state(userService.current?.role || "user");
    let error = $state("");
    let saving = $state(false);

    async function handleSubmit(e) {
        e.preventDefault();
        error = "";
        saving = true;

        try {
            await userService.save({
                id: userService.current?.id,
                username,
                password,
                role,
            });
            onSaved();
        } catch (err) {
            error = err.message;
        } finally {
            saving = false;
        }
    }
</script>

<form class="user-form" onsubmit={handleSubmit}>
    <header>
        <span>{userService.current ? "Editar usuario" : "Nuevo usuario"}</span>
        <button type="button" class="icon-btn" onclick={onCancel} aria-label="Cerrar">x</button>
    </header>

    <label>
        Usuario
        <input bind:value={username} placeholder="nombre de usuario" required />
    </label>

    <label>
        Contraseña
        <input
            type="password"
            bind:value={password}
            placeholder={userService.current ? "dejar en blanco para mantener" : "mínimo 6 caracteres"}
            required={!userService.current}
            minlength="6"
        />
    </label>

    <label>
        Rol
        <select bind:value={role}>
            <option value="user">user</option>
            <option value="admin">admin</option>
        </select>
    </label>

    {#if error}
        <p class="error">{error}</p>
    {/if}

    <div class="form-actions">
        <button type="button" class="btn-secondary" onclick={onCancel}>Cancelar</button>
        <button type="submit" class="btn-primary" disabled={saving}>
            {saving ? "Guardando..." : "Guardar usuario"}
        </button>
    </div>
</form>

<style>
    .user-form {
        width: min(440px, calc(100vw - 32px));
        background: #ffffff;
        border: 1px solid #e2e8f0;
        border-radius: 8px;
        box-shadow: 0 24px 60px rgba(15, 23, 42, 0.22);
        padding: 22px;
        display: grid;
        gap: 16px;
    }

    header {
        display: flex;
        justify-content: space-between;
        align-items: center;
        color: #172554;
        font-size: 1.1rem;
        font-weight: 800;
    }

    label {
        display: grid;
        gap: 7px;
        color: #334155;
        font-size: 0.88rem;
        font-weight: 700;
    }

    input,
    select {
        width: 100%;
        box-sizing: border-box;
        border: 1px solid #cbd5e1;
        border-radius: 6px;
        padding: 11px 12px;
        font: inherit;
        color: #0f172a;
        background: #ffffff;
    }

    input:focus,
    select:focus {
        outline: none;
        border-color: #2563eb;
        box-shadow: 0 0 0 3px rgba(37, 99, 235, 0.14);
    }

    .icon-btn {
        width: 34px;
        height: 34px;
        border: 0;
        border-radius: 6px;
        background: #f1f5f9;
        color: #334155;
        cursor: pointer;
        font-weight: 800;
    }

    .error {
        margin: 0;
        padding: 10px 12px;
        border-radius: 6px;
        background: #fef2f2;
        color: #b91c1c;
        font-weight: 700;
        font-size: 0.9rem;
    }

    .form-actions {
        display: flex;
        justify-content: flex-end;
        gap: 10px;
    }

    .btn-primary,
    .btn-secondary {
        border: 0;
        border-radius: 6px;
        padding: 10px 14px;
        font-weight: 800;
        cursor: pointer;
    }

    .btn-primary {
        background: #2563eb;
        color: #ffffff;
    }

    .btn-primary:disabled {
        opacity: 0.65;
        cursor: wait;
    }

    .btn-secondary {
        background: #e2e8f0;
        color: #334155;
    }
</style>
