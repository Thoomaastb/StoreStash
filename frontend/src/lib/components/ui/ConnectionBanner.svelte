<!--
  StoreStash — ConnectionBanner
  Shows offline status or API errors with retry button.
-->
<script lang="ts">
	import { onMount, onDestroy } from 'svelte';

	export let error: string = '';
	export let onRetry: (() => void) | null = null;

	let online = true;
	let showBanner = false;

	function updateStatus() {
		online = navigator.onLine;
		showBanner = !online || !!error;
	}

	onMount(() => {
		updateStatus();
		window.addEventListener('online', updateStatus);
		window.addEventListener('offline', updateStatus);
	});

	onDestroy(() => {
		if (typeof window !== 'undefined') {
			window.removeEventListener('online', updateStatus);
			window.removeEventListener('offline', updateStatus);
		}
	});

	$: showBanner = !online || !!error;
</script>

{#if showBanner}
	<div class="mx-auto max-w-2xl px-4 mb-4 animate-slide-down">
		<div class="rounded-2xl px-4 py-3 flex items-center gap-3
		            {online
				? 'bg-accent-danger/10 text-red-700 dark:text-red-400'
				: 'bg-surface-200 dark:bg-surface-800 text-surface-600 dark:text-surface-400'}">
			<svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none"
				stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="shrink-0">
				{#if !online}
					<path d="M2 12 7 4"/><path d="m7 4 5 8"/><path d="m12 12 5-8"/><path d="m17 4 5 8"/>
					<line x1="1" y1="1" x2="23" y2="23"/>
				{:else}
					<circle cx="12" cy="12" r="10"/><path d="M12 8v4"/><path d="M12 16h.01"/>
				{/if}
			</svg>
			<p class="flex-1 text-sm font-medium">
				{#if !online}
					Keine Internetverbindung
				{:else}
					{error}
				{/if}
			</p>
			{#if onRetry && online}
				<button on:click={onRetry} class="btn-sm btn-secondary text-xs">
					Erneut versuchen
				</button>
			{/if}
		</div>
	</div>
{/if}
