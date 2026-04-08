<!--
  StoreStash — Flag Component
  SVG flags that work on all platforms (no emoji font dependency).
-->
<script lang="ts">
	export let locale: string;
	export let size: number = 48;
</script>

{#if locale === 'de'}
	<!-- German flag (black, red, gold) -->
	<svg width={size} height={size * 0.6} viewBox="0 0 5 3" xmlns="http://www.w3.org/2000/svg" class="rounded shadow-sm">
		<rect width="5" height="1" y="0" fill="#000000" />
		<rect width="5" height="1" y="1" fill="#DD0000" />
		<rect width="5" height="1" y="2" fill="#FFCE00" />
	</svg>
{:else if locale === 'en' || locale === 'gb'}
	<!-- UK flag (Union Jack) -->
	<svg width={size} height={size * 0.5} viewBox="0 0 60 30" xmlns="http://www.w3.org/2000/svg" class="rounded shadow-sm">
		<clipPath id="flag-uk">
			<path d="M0,0 v30 h60 v-30 z"/>
		</clipPath>
		<path d="M0,0 v30 h60 v-30 z" fill="#012169"/>
		<path d="M0,0 L60,30 M60,0 L0,30" stroke="#fff" stroke-width="6"/>
		<path d="M0,0 L60,30 M60,0 L0,30" clip-path="url(#flag-uk)" stroke="#C8102E" stroke-width="4"/>
		<path d="M30,0 v30 M0,15 h60" stroke="#fff" stroke-width="10"/>
		<path d="M30,0 v30 M0,15 h60" stroke="#C8102E" stroke-width="6"/>
	</svg>
{:else if locale === 'fr'}
	<!-- French flag (future-proof) -->
	<svg width={size} height={size * 0.67} viewBox="0 0 3 2" xmlns="http://www.w3.org/2000/svg" class="rounded shadow-sm">
		<rect width="1" height="2" x="0" fill="#0055A4"/>
		<rect width="1" height="2" x="1" fill="#FFFFFF"/>
		<rect width="1" height="2" x="2" fill="#EF4135"/>
	</svg>
{:else if locale === 'es'}
	<!-- Spanish flag (future-proof) -->
	<svg width={size} height={size * 0.67} viewBox="0 0 3 2" xmlns="http://www.w3.org/2000/svg" class="rounded shadow-sm">
		<rect width="3" height="2" fill="#AA151B"/>
		<rect width="3" height="1" y="0.5" fill="#F1BF00"/>
	</svg>
{:else if locale === 'it'}
	<!-- Italian flag (future-proof) -->
	<svg width={size} height={size * 0.67} viewBox="0 0 3 2" xmlns="http://www.w3.org/2000/svg" class="rounded shadow-sm">
		<rect width="1" height="2" x="0" fill="#009246"/>
		<rect width="1" height="2" x="1" fill="#FFFFFF"/>
		<rect width="1" height="2" x="2" fill="#CE2B37"/>
	</svg>
{:else}
	<!-- Fallback: generic globe icon -->
	<svg width={size} height={size} viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" class="text-surface-400">
		<circle cx="12" cy="12" r="10"/>
		<path d="M2 12h20M12 2a15 15 0 0 1 0 20M12 2a15 15 0 0 0 0 20"/>
	</svg>
{/if}
