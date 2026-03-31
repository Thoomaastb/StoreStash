<!--
  StoreStash — Stock Page
  View all stock entries with filter options.
-->
<script lang="ts">
	import Header from '$components/layout/Header.svelte';
	import StockRow from '$components/inventory/StockRow.svelte';
	import EmptyState from '$components/ui/EmptyState.svelte';
	import { api } from '$api/client';
	import { locations, showToast } from '$stores';
	import { onMount } from 'svelte';
	import type { StockEntry, Location } from '$types';

	let entries: StockEntry[] = [];
	let loading = true;
	let filterLocation: string | null = null;
	let showConsumeDialog = false;
	let consumeTarget: StockEntry | null = null;
	let consumeAmount = 1;

	onMount(async () => {
		try {
			const [stockRes, locs] = await Promise.all([
				api.stock.list(),
				api.locations.list(),
			]);
			entries = stockRes;
			$locations = locs;
		} catch {
			showToast('Fehler beim Laden', 'error');
		} finally {
			loading = false;
		}
	});

	$: filtered = filterLocation
		? entries.filter((e) => e.location_id === filterLocation)
		: entries;

	function handleConsume(e: CustomEvent<{ entry: StockEntry }>) {
		consumeTarget = e.detail.entry;
		consumeAmount = 1;
		showConsumeDialog = true;
	}

	async function doConsume() {
		if (!consumeTarget) return;
		try {
			await api.stock.consume({
				stock_entry_id: consumeTarget.id,
				amount: consumeAmount,
			});
			entries = await api.stock.list();
			showToast('Verbraucht', 'success');
		} catch {
			showToast('Fehler', 'error');
		}
		showConsumeDialog = false;
		consumeTarget = null;
	}

	function handleTransfer(_e: CustomEvent<{ entry: StockEntry }>) {
		showToast('Transfer-Dialog kommt in der nächsten Version', 'info');
	}

	async function reload() {
		loading = true;
		try {
			entries = await api.stock.list();
		} catch {
			showToast('Fehler beim Laden', 'error');
		} finally {
			loading = false;
		}
	}
</script>

<svelte:head>
	<title>Bestand — StoreStash</title>
</svelte:head>

<Header title="Bestand" />

<main class="page">
	<!-- Location filter -->
	{#if $locations.length > 0}
		<div class="flex gap-2 overflow-x-auto pb-3 mb-4 -mx-4 px-4 scrollbar-none">
			<button
				on:click={() => (filterLocation = null)}
				class="badge shrink-0 {!filterLocation
					? 'bg-brand-600 text-white'
					: 'bg-surface-100 dark:bg-surface-800 text-surface-600 dark:text-surface-400'}"
			>
				Alle Orte
			</button>
			{#each $locations as loc (loc.id)}
				<button
					on:click={() => (filterLocation = filterLocation === loc.id ? null : loc.id)}
					class="badge shrink-0 {filterLocation === loc.id
						? 'bg-brand-600 text-white'
						: 'bg-surface-100 dark:bg-surface-800 text-surface-600 dark:text-surface-400'}"
				>
					{loc.icon ?? '📍'} {loc.name}
				</button>
			{/each}
		</div>
	{/if}

	{#if loading}
		<div class="flex items-center justify-center py-20">
			<div class="w-8 h-8 border-2 border-brand-500 border-t-transparent rounded-full animate-spin"></div>
		</div>
	{:else if filtered.length === 0}
		<EmptyState
			icon="layers"
			title="Kein Bestand"
			description="Füge Bestand über die Produktseite hinzu."
		/>
	{:else}
		<div class="flex flex-col gap-2">
			{#each filtered as entry (entry.id)}
				<StockRow
					{entry}
					on:consume={handleConsume}
					on:transfer={handleTransfer}
				/>
			{/each}
		</div>
	{/if}
</main>

<!-- Consume bottom sheet -->
{#if showConsumeDialog && consumeTarget}
	<div class="overlay" on:click={() => (showConsumeDialog = false)} on:keydown={() => {}}></div>
	<div class="fixed bottom-0 left-0 right-0 z-50 animate-slide-up">
		<div class="bg-white dark:bg-surface-900 rounded-t-3xl shadow-elevated p-6 pb-safe max-w-2xl mx-auto">
			<div class="w-10 h-1 bg-surface-200 dark:bg-surface-700 rounded-full mx-auto mb-5"></div>
			<h2 class="font-display font-semibold text-lg mb-1">Verbrauchen</h2>
			<p class="text-sm text-surface-500 mb-4">
				{consumeTarget.product?.name ?? 'Produkt'} — Bestand: {consumeTarget.amount}
			</p>

			<div class="flex items-center gap-4 mb-4">
				<button
					on:click={() => (consumeAmount = Math.max(1, consumeAmount - 1))}
					class="btn-secondary btn-icon"
				>–</button>
				<input
					bind:value={consumeAmount}
					type="number"
					min="1"
					max={consumeTarget.amount}
					class="input text-center text-xl font-display font-bold w-24"
				/>
				<button
					on:click={() => (consumeAmount = Math.min(consumeTarget?.amount ?? 1, consumeAmount + 1))}
					class="btn-secondary btn-icon"
				>+</button>
			</div>

			<div class="flex gap-3">
				<button on:click={() => (showConsumeDialog = false)} class="btn-secondary flex-1">
					Abbrechen
				</button>
				<button on:click={doConsume} class="btn-primary flex-1">
					Verbrauchen
				</button>
			</div>
		</div>
	</div>
{/if}
