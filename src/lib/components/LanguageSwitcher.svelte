<script lang="ts">
    import { i18n } from '$lib/i18n';
    import { page } from '$app/state';
    import { Button } from "$lib/components/ui/button";
</script>

<div class="flex gap-2">
    {#each i18n.allLocales as locale}
        <Button 
            variant={i18n.getLocale() === locale ? "default" : "outline"}
            size="sm"
            href={i18n.resolveRoute(page.url.pathname, locale)}
        >
            {locale.toUpperCase()}
        </Button>
    {/each}
</div>