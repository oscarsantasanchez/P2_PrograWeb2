<script>
    import { authService } from "../services/auth.svelte.js";
</script>

<nav>
    <div class="menu">
        <button
            class:active={authService.data.currentPage === "productos"}
            onclick={() => authService.navigate("productos")}
        >
            Productos
        </button>

        {#if authService.data.user?.role === "admin"}
            <button
                class:active={authService.data.currentPage === "usuarios"}
                onclick={() => authService.navigate("usuarios")}
            >
                Usuarios
            </button>
        {/if}

        <button
            class:active={authService.data.currentPage === "perfil"}
            onclick={() => authService.navigate("perfil")}
        >
            Mi Perfil
        </button>
    </div>

    <div class="user-info">
        <span>{authService.data.user?.username} ({authService.data.user?.role})</span>
        <button onclick={() => authService.logout()} class="logout-btn">Salir</button>
    </div>
</nav>

<style>
    nav {
        display: flex;
        justify-content: space-between;
        align-items: center;
        background: #ffffff;
        padding: 0.8rem 2rem;
        box-shadow: 0 2px 4px rgba(15, 23, 42, 0.08);
        position: sticky;
        top: 0;
        z-index: 100;
    }

    .menu,
    .user-info {
        display: flex;
        align-items: center;
        gap: 0.75rem;
    }

    button {
        border: 0;
        background: transparent;
        color: #334155;
        cursor: pointer;
        font-weight: 700;
        padding: 8px 12px;
        border-radius: 6px;
        transition: all 0.2s;
    }

    .active {
        background: #dbeafe;
        color: #1d4ed8;
    }

    .logout-btn {
        background: #fee2e2;
        color: #b91c1c;
    }

    @media (max-width: 600px) {
        nav {
            padding: 0.5rem;
            flex-direction: column;
            gap: 10px;
        }

        .menu,
        .user-info {
            width: 100%;
            justify-content: center;
            flex-wrap: wrap;
        }

        .user-info {
            font-size: 0.8rem;
        }
    }
</style>
