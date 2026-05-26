<script>
    import { productService } from "../services/products.svelte.js";

    let { onCancel } = $props();

    let nombre = $state(productService.current?.nombre || "");
    let precio = $state(productService.current?.precio || 0);
    let activo = $state(productService.current?.activo ?? true);

    async function handleSubmit(e) {
        e.preventDefault();
        await productService.save({
            id: productService.current?.id,
            nombre,
            precio,
            activo,
        });
        onCancel();
    }
</script>

<div class="modal">
    <form class="product-form" onsubmit={handleSubmit}>
        <h3>{productService.current ? "Editar" : "Nuevo"} Producto</h3>
        <label>
            Nombre
            <input bind:value={nombre} placeholder="Nombre" required />
        </label>
        <label>
            Precio
            <input type="number" bind:value={precio} step="0.01" min="0" required />
        </label>
        <label class="checkbox-row"><input type="checkbox" bind:checked={activo} /> Activo</label>
        <div class="form-actions">
            <button type="button" class="btn-secondary" onclick={onCancel}>Cancelar</button>
            <button type="submit" class="btn-primary">Guardar</button>
        </div>
    </form>
</div>

<style>
    .product-form {
        width: min(420px, calc(100vw - 32px));
        background: #ffffff;
        border: 1px solid #e2e8f0;
        border-radius: 8px;
        box-shadow: 0 24px 60px rgba(15, 23, 42, 0.22);
        padding: 22px;
        display: grid;
        gap: 16px;
    }

    h3 {
        margin: 0;
        color: #172554;
        font-size: 1.1rem;
    }

    label {
        display: grid;
        gap: 7px;
        color: #334155;
        font-size: 0.88rem;
        font-weight: 700;
    }

    input {
        width: 100%;
        box-sizing: border-box;
        border: 1px solid #cbd5e1;
        border-radius: 6px;
        padding: 11px 12px;
        font: inherit;
    }

    input:focus {
        outline: none;
        border-color: #2563eb;
        box-shadow: 0 0 0 3px rgba(37, 99, 235, 0.14);
    }

    .checkbox-row {
        display: flex;
        align-items: center;
        gap: 8px;
    }

    .checkbox-row input {
        width: auto;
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

    .btn-secondary {
        background: #e2e8f0;
        color: #334155;
    }
</style>
