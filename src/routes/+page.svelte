<script lang="ts">
    import * as m from '$lib/paraglide/messages.js';
    import { Button } from "$lib/components/ui/button";
    import { enhance } from '$app/forms';
    
    let { data, form } = $props();
</script>

<main class="p-8 max-w-4xl mx-auto min-h-screen bg-background text-foreground">
    <h1 class="text-4xl font-extrabold tracking-tight mb-8">{m.welcome_title()}</h1>

    <div class="rounded-xl border bg-card p-6 shadow mb-8">
        <h2 class="text-lg font-semibold mb-4 text-gray-700">Neues Produkt anlegen</h2>
        
        <form method="POST" use:enhance class="grid gap-4 md:flex md:items-end">
            <div class="grid gap-1.5 flex-1">
                <label for="name" class="text-sm font-medium">Produktname</label>
                <input 
                    name="name" 
                    id="name"
                    type="text" 
                    placeholder="z.B. Schrauben M8"
                    class="flex h-10 w-full rounded-md border border-input bg-background px-3 py-2 text-sm ring-offset-background file:border-0 file:bg-transparent file:text-sm file:font-medium placeholder:text-muted-foreground focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-ring focus-visible:ring-offset-2 disabled:cursor-not-allowed disabled:opacity-50"
                />
            </div>
            
            <div class="grid gap-1.5 w-32">
                <label for="minStock" class="text-sm font-medium">Min. Bestand</label>
                <input 
                    name="minStock" 
                    id="minStock"
                    type="number" 
                    value="0"
                    class="flex h-10 w-full rounded-md border border-input bg-background px-3 py-2 text-sm ring-offset-background file:border-0 file:bg-transparent file:text-sm file:font-medium placeholder:text-muted-foreground focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-ring focus-visible:ring-offset-2 disabled:cursor-not-allowed disabled:opacity-50"
                />
            </div>

            <Button type="submit" variant="default">
                {m.add_product_button()}
            </Button>
        </form>

        {#if form?.missing}
            <p class="text-destructive text-sm mt-2 font-medium">Bitte gib einen gültigen Namen ein.</p>
        {/if}
    </div>

    <div class="rounded-xl border bg-card p-6 shadow">
        <h2 class="text-2xl font-semibold leading-none tracking-tight mb-4 text-muted-foreground">
            Aktuelles Inventar
        </h2>
        
        {#if data.products.length === 0}
            <p class="text-sm text-muted-foreground italic">Datenbank ist leer.</p>
        {:else}
            <ul class="grid gap-2">
                {#each data.products as product}
                    <li class="flex items-center p-4 rounded-lg border bg-accent/50">
                        <span class="font-medium">{product.name}</span>
                        <span class="ml-auto text-xs text-muted-foreground">Min: {product.minStock}</span>
                    </li>
                {/each}
            </ul>
        {/if}
    </div>
</main>