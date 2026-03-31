<!--
  StoreStash — StockRow
  Single stock entry with expiration indicator and quick actions.
-->
<script lang="ts">
	import type { StockEntry } from '$types';
	import { createEventDispatcher } from 'svelte';

	export let entry: StockEntry;

	const dispatch = createEventDispatcher<{
		consume: { entry: StockEntry };
		transfer: { entry: StockEntry };
	}>();

	$: expiryStatus = getExpiryStatus(entry.best_before_date);

	function getExpiryStatus(dateStr: string | null | undefined) {
		if (!dateStr) return { label: '', class: '' };
		const date = new Date(dateStr);
		const now = new Date();
		const diff = Math.ceil((date.getTime() - now.getTime()) / (1000 * 60 * 60 * 24));

		if (diff < 0) return { label: `${Math.abs(diff)}d abgelaufen`, class: 'badge-danger' };
		if (diff <= 3) return { label: `${diff}d übrig`, class: 'badge-danger' };
		if (diff <= 7) return { label: `${diff}d übrig`, class: 'badge-warning' };
		return { label: formatDate(dateStr), class: 'badge-fresh' };
	}

	function formatDate(dateStr: string) {
		return new Date(dateStr).toLocaleDateString('de-DE', {
			day: '2-digit',
			month: '2-digit',
			year: '2-digit',
		});
	}
</script>

<div class="card px-4 py-3 animate-fade-in">
	<div class="flex items-start gap-3">
		<!-- Main info -->
		<div class="flex-1 min-w-0">
			<p class="font-medium text-sm">
				{entry.product?.name ?? 'Produkt'}
			</p>
			<div class="flex items-center gap-2 mt-1 flex-wrap">
				{#if entry.location}
					<span class="text-xs text-surface-500">
						📍 {entry.location.name}
					</span>
				{/if}
				{#if expiryStatus.label}
					<span class={expiryStatus.class}>{expiryStatus.label}</span>
				{/if}
				{#if entry.opened}
					<span class="badge bg-surface-100 dark:bg-surface-800 text-surface-500">geöffnet</span>
				{/if}
			</div>
		</div>

		<!-- Amount -->
		<div class="text-right">
			<p class="font-display font-semibold text-lg tabular-nums">
				{entry.amount}
			</p>
		</div>
	</div>

	<!-- Quick actions -->
	<div class="flex gap-2 mt-3 pt-3 border-t border-surface-100 dark:border-surface-800">
		<button
			on:click={() => dispatch('consume', { entry })}
			class="btn-secondary btn-sm flex-1 text-xs"
		>
			<svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
				<path d="M5 12h14"/></svg>
			Verbrauchen
		</button>
		<button
			on:click={() => dispatch('transfer', { entry })}
			class="btn-secondary btn-sm flex-1 text-xs"
		>
			<svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
				<path d="M18 8L22 12L18 16"/><path d="M2 12H22"/>
			</svg>
			Umlagern
		</button>
	</div>
</div>
