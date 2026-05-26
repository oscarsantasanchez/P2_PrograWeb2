<script>
    import UserForm from "../components/UserForm.svelte";
    import { authService } from "../services/auth.svelte.js";
    import { userService } from "../services/users.svelte.js";

    let showForm = $state(false);
    let loading = $state(false);
    let error = $state("");

    $effect(() => {
        if (authService.data.user?.role !== "admin") return;

        loading = true;
        error = "";
        userService.fetchAll()
            .catch((err) => {
                error = err.message;
            })
            .finally(() => {
                loading = false;
            });
    });

    function openCreate() {
        userService.current = null;
        showForm = true;
    }

    function openEdit(user) {
        userService.current = user;
        showForm = true;
    }

    async function confirmDelete(id) {
        if (!confirm("¿Eliminar este usuario?")) return;

        try {
            await userService.remove(id);
        } catch (err) {
            error = err.message;
        }
    }
</script>

{#if authService.data.user?.role !== "admin"}
    <section class="empty-state">
        <h2>Acceso restringido</h2>
        <p>Solo el rol admin puede gestionar usuarios.</p>
    </section>
{:else}
    <section class="users-page">
        <header class="page-header">
            <div>
                <h2>Gestión de usuarios</h2>
                <p>
                    {userService.stats.total} usuarios:
                    {userService.stats.admins} admin y {userService.stats.users} user
                </p>
            </div>
            <button class="btn-add" onclick={openCreate}>Nuevo usuario</button>
        </header>

        {#if error}
            <div class="error-banner">{error}</div>
        {/if}

        {#if showForm}
            <div class="modal-overlay">
                <UserForm
                    onCancel={() => (showForm = false)}
                    onSaved={() => (showForm = false)}
                />
            </div>
        {/if}

        {#if loading}
            <div class="loading-state">Cargando usuarios...</div>
        {:else}
            <div class="table-responsive">
                <table>
                    <thead>
                        <tr>
                            <th>ID</th>
                            <th>Usuario</th>
                            <th>Rol</th>
                            <th>Acciones</th>
                        </tr>
                    </thead>
                    <tbody>
                        {#each userService.list as user}
                            <tr>
                                <td>{user.id}</td>
                                <td><strong>{user.username}</strong></td>
                                <td>
                                    <span class="role-badge {user.role}">
                                        {user.role}
                                    </span>
                                </td>
                                <td class="actions">
                                    <button class="btn-edit" onclick={() => openEdit(user)}>Editar</button>
                                    <button
                                        class="btn-delete"
                                        onclick={() => confirmDelete(user.id)}
                                        disabled={user.id === authService.data.user?.id}
                                    >
                                        Borrar
                                    </button>
                                </td>
                            </tr>
                        {/each}
                    </tbody>
                </table>
            </div>
        {/if}
    </section>
{/if}

<style>
    .users-page {
        padding: 20px 0;
    }

    .page-header {
        display: flex;
        justify-content: space-between;
        align-items: center;
        gap: 16px;
        margin-bottom: 20px;
    }

    h2 {
        margin: 0 0 6px;
        color: #172554;
    }

    p {
        margin: 0;
        color: #64748b;
    }

    .btn-add {
        border: 0;
        border-radius: 6px;
        background: #2563eb;
        color: #ffffff;
        padding: 10px 15px;
        cursor: pointer;
        font-weight: 800;
        white-space: nowrap;
    }

    .error-banner {
        margin-bottom: 16px;
        padding: 12px 14px;
        border-radius: 6px;
        background: #fef2f2;
        color: #b91c1c;
        font-weight: 700;
    }

    .loading-state,
    .empty-state {
        background: #ffffff;
        border: 1px solid #e2e8f0;
        border-radius: 8px;
        padding: 24px;
    }

    .table-responsive {
        width: 100%;
        overflow-x: auto;
        background: #ffffff;
        border: 1px solid #e2e8f0;
        border-radius: 8px;
        box-shadow: 0 10px 25px rgba(15, 23, 42, 0.06);
    }

    table {
        width: 100%;
        border-collapse: collapse;
        min-width: 620px;
    }

    th {
        background: #f8fafc;
        color: #475569;
        padding: 14px 16px;
        text-align: left;
        font-size: 0.75rem;
        text-transform: uppercase;
    }

    td {
        padding: 15px 16px;
        border-top: 1px solid #e2e8f0;
        color: #0f172a;
    }

    .role-badge {
        display: inline-flex;
        align-items: center;
        min-width: 64px;
        justify-content: center;
        border-radius: 999px;
        padding: 4px 9px;
        font-size: 0.8rem;
        font-weight: 800;
    }

    .role-badge.admin {
        background: #dbeafe;
        color: #1d4ed8;
    }

    .role-badge.user {
        background: #dcfce7;
        color: #15803d;
    }

    .actions {
        display: flex;
        gap: 8px;
    }

    .btn-edit,
    .btn-delete {
        border: 0;
        border-radius: 6px;
        padding: 7px 11px;
        cursor: pointer;
        font-weight: 700;
    }

    .btn-edit {
        background: #e0f2fe;
        color: #0369a1;
    }

    .btn-delete {
        background: #fee2e2;
        color: #b91c1c;
    }

    .btn-delete:disabled {
        opacity: 0.45;
        cursor: not-allowed;
    }

    .modal-overlay {
        position: fixed;
        inset: 0;
        background: rgba(15, 23, 42, 0.56);
        display: flex;
        justify-content: center;
        align-items: center;
        z-index: 1000;
        padding: 16px;
        box-sizing: border-box;
    }

    @media (max-width: 640px) {
        .page-header {
            align-items: stretch;
            flex-direction: column;
        }

        .btn-add {
            width: 100%;
        }
    }
</style>
