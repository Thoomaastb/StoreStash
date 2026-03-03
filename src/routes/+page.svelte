<script lang="ts">
    let { data } = $props();
</script>

<main class="p-8 max-w-4xl mx-auto bg-gray-50 min-h-screen">
    <h1 class="text-3xl font-bold mb-6 text-gray-900">StoreStash</h1>

    <div class="bg-white shadow rounded-lg p-6 border border-gray-100">
        <h2 class="text-xl font-semibold mb-4 text-gray-700">Aktuelles Inventar</h2>
        
        {#if data.products.length === 0}
            <p class="text-gray-500 italic">Die Datenbank ist leer. Bisher keine Produkte angelegt.</p>
        {:else}
            <ul class="space-y-2">
                {#each data.products as product}
                    <li class="p-3 bg-gray-50 rounded border border-gray-200 text-gray-800">
                        {product.name} 
                        <span class="text-sm text-gray-400 ml-2">(Mindestbestand: {product.minStock})</span>
                    </li>
                {/each}
            </ul>
        {/if}
    </div>
</main>