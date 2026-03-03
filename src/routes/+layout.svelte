<script lang="ts">
    import '../app.css';
    import { ParaglideJS } from '@inlang/paraglide-sveltekit';
    import { i18n } from '$lib/i18n';
    import LanguageSwitcher from '$lib/components/LanguageSwitcher.svelte';

    let { children } = $props();
</script>

<ParaglideJS {i18n}>
    <header class="border-b bg-card">
        <div class="max-w-4xl mx-auto py-4 px-8 flex justify-between items-center">
            <span class="font-bold text-xl tracking-tighter">StoreStash</span>
            <LanguageSwitcher />
        </div>
    </header>
    
    <main>
        {@render children?.()}
    </main>
</ParaglideJS>