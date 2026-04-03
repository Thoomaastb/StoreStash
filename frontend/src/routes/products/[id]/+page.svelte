<!--
  StoreStash — Product Detail Page
  Shows product info, stock entries, and allows adding/consuming stock.
-->
<script lang="ts">
	import { page } from '$app/stores';
	import { onMount } from 'svelte';
	import Header from '$components/layout/Header.svelte';
	import StockRow from '$components/inventory/StockRow.svelte';
	import Skeleton from '$components/ui/Skeleton.svelte';
	import ConnectionBanner from '$components/ui/ConnectionBanner.svelte';
	import EmptyState from '$components/ui/EmptyState.svelte';
	import { api } from '$api/client';
	import { locations, showToast } from '$stores';
	import { deviceSession } from '$stores/device';
	import type { Product, StockEntry, StockEntryCreate, Location } from '$types';

	let product: Product | null = null;
	let stockEntries: StockEntry[] = [];
	let loading = true;
	let error = '';
	let avgPrice: number | null = null;

	// Add stock state
	let showAddStock = false;
	let addStockData: StockEntryCreate = {
		product_id: '',
		location_id: '',
		amount: 1,
	};
	let savingStock = false;

	// Consume state
	let showConsumeDialog = false;
	let consumeTarget: StockEntry | null = null;
	let consumeAmount = 1;

	// Edit state
	let showEditForm = false;
	let editData = { name: '', description: '', min_stock_amount: 0, default_quantity_unit: 'Stück' };
	let savingEdit = false;

	$: productId = $page.params.id;

	async function loadData() {
		loading = true;
		error = '';
		try {
			const [prod, stock, locs] = await Promise.all([
				api.products.get(productId),
				api.stock.list({ product_id: productId }),
				api.locations.list(),
			]);
			product = prod;
			stockEntries = stock;
			$locations = locs;
			addStockData.product_id = productId;
			if (locs.length > 0 && !addStockData.location_id) {
				addStockData.location_id = prod.default_location_id ?? locs[0].id;
			}
			// Load avg price (non-blocking)
			try {
				const res = await api.stock.avgPrice(productId);
				avgPrice = res.avg_price;
			} catch { avgPrice = null; }
		} catch (err) {
			error = 'Produkt konnte nicht geladen werden';
		} finally {
			loading = false;
		}
	}

	onMount(loadData);

	$: totalStock = stockEntries.reduce((sum, e) => sum + e.amount, 0);
	$: isLowStock = product && product.min_stock_amount > 0 && totalStock <= product.min_stock_amount;

	async function addStock() {
		if (!addStockData.location_id || addStockData.amount <= 0) return;
		savingStock = true;
		try {
			await api.stock.add(addStockData);
			stockEntries = await api.stock.list({ product_id: productId });
			showToast('Bestand hinzugefügt', 'success');
			showAddStock = false;
			addStockData.amount = 1;
			addStockData.best_before_date = undefined;
			addStockData.price = undefined;
			addStockData.note = undefined;
		} catch {
			showToast('Fehler beim Hinzufügen', 'error');
		} finally {
			savingStock = false;
		}
	}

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
			stockEntries = await api.stock.list({ product_id: productId });
			showToast('Verbraucht', 'success');
		} catch {
			showToast('Fehler', 'error');
		}
		showConsumeDialog = false;
		consumeTarget = null;
	}

	function handleTransfer(_e: CustomEvent<{ entry: StockEntry }>) {
		showToast('Transfer wird in einer zukünftigen Version verfügbar', 'info');
	}

	function openEdit() {
		if (!product) return;
		editData = {
			name: product.name,
			description: product.description ?? '',
			min_stock_amount: product.min_stock_amount,
			default_quantity_unit: product.default_quantity_unit,
		};
		showEditForm = true;
	}

	async function saveEdit() {
		if (!product || !editData.name.trim()) return;
		savingEdit = true;
		try {
			product = await api.products.update(product.id, editData);
			showToast('Gespeichert', 'success');
			showEditForm = false;
		} catch {
			showToast('Fehler beim Speichern', 'error');
		} finally {
			savingEdit = false;
		}
	}

	async function deleteProduct() {
		if (!product) return;
		if (!confirm(`"${product.name}" wirklich löschen? Alle Bestände gehen verloren.`)) return;
		try {
			await api.products.delete(product.id);
			showToast('Produkt gelöscht', 'success');
			window.location.href = '/products';
		} catch {
			showToast('Fehler beim Löschen', 'error');
		}
	}

	function formatDate(dateStr: string) {
		return new Date(dateStr).toLocaleDateString('de-DE', {
			day: '2-digit', month: '2-digit', year: '2-digit'
		});
	}
</script>

<svelte:head>
	<title>{product?.name ?? 'Produkt'} — StoreStash</title>
</svelte:head>

<Header title={product?.name ?? 'Produkt'} showBack={true} />

<ConnectionBanner {error} onRetry={loadData} />

<main class="page">
	{#if loading}
		<Skeleton variant="card" lines={4} />
		<div class="mt-4">
			<Skeleton variant="list" lines={3} />
		</div>
	{:else if product}
		<!-- Product info card -->
		<div class="card p-5 mb-4">
			<div class="flex items-start justify-between mb-4">
				<div class="flex-1 min-w-0">
					<div class="flex items-center gap-2 mb-1">
						{#if product.category}
							<span class="badge bg-surface-100 dark:bg-surface-800 text-surface-600 dark:text-surface-400 text-xs">
								{product.category.icon ?? ''} {product.category.name}
							</span>
						{/if}
						{#if product.barcode}
							<span class="text-xs text-surface-400 font-mono">{product.barcode}</span>
						{/if}
					</div>
					{#if product.description}
						<p class="text-sm text-surface-500 mt-1">{product.description}</p>
					{/if}
				</div>
				<button on:click={openEdit} class="btn-icon btn-ghost shrink-0" aria-label="Bearbeiten">
					<svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none"
						stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
						<path d="M12 20h9"/><path d="M16.5 3.5a2.12 2.12 0 0 1 3 3L7 19l-4 1 1-4Z"/>
					</svg>
				</button>
			</div>

			<!-- Stock summary -->
			<div class="grid grid-cols-3 gap-3">
				<div class="text-center p-3 rounded-2xl bg-surface-50 dark:bg-surface-800/50">
					<p class="font-display text-2xl font-bold {isLowStock ? 'text-accent-danger' : 'text-accent-fresh dark:text-green-400'}">
						{totalStock}
					</p>
					<p class="text-[10px] text-surface-500 uppercase tracking-wider mt-0.5">
						{product.default_quantity_unit}
					</p>
				</div>
				<div class="text-center p-3 rounded-2xl bg-surface-50 dark:bg-surface-800/50">
					<p class="font-display text-2xl font-bold text-surface-600 dark:text-surface-300">
						{stockEntries.length}
					</p>
					<p class="text-[10px] text-surface-500 uppercase tracking-wider mt-0.5">Einträge</p>
				</div>
				<div class="text-center p-3 rounded-2xl bg-surface-50 dark:bg-surface-800/50">
					<p class="font-display text-2xl font-bold text-surface-600 dark:text-surface-300">
						{product.min_stock_amount}
					</p>
					<p class="text-[10px] text-surface-500 uppercase tracking-wider mt-0.5">Minimum</p>
				</div>
			</div>
		</div>

		<!-- Stock entries -->
		<div class="flex items-center justify-between mb-3 px-1">
			<h2 class="font-display font-semibold text-sm text-surface-500 uppercase tracking-wider">
				Bestand
			</h2>
			<span class="text-xs text-surface-400">{stockEntries.length} Einträge</span>
		</div>

		{#if stockEntries.length === 0}
			<EmptyState
				icon="layers"
				title="Kein Bestand"
				description="Füge den ersten Bestand hinzu."
			/>
		{:else}
			<div class="flex flex-col gap-2 mb-4">
				{#each stockEntries as entry (entry.id)}
					<StockRow
						{entry}
						on:consume={handleConsume}
						on:transfer={handleTransfer}
					/>
				{/each}
			</div>
		{/if}

		<!-- Danger zone -->
		<div class="mt-8 pt-4 border-t border-surface-200 dark:border-surface-800">
			<button on:click={deleteProduct} class="btn-danger btn-sm w-full">
				<svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none"
					stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
					<path d="M3 6h18"/><path d="M19 6v14c0 1-1 2-2 2H7c-1 0-2-1-2-2V6"/><path d="M8 6V4c0-1 1-2 2-2h4c1 0 2 1 2 2v2"/>
				</svg>
				Produkt löschen
			</button>
		</div>

	{:else}
		<EmptyState icon="package" title="Produkt nicht gefunden" />
	{/if}

	<!-- Add stock FAB -->
	{#if product}
		<button
			on:click={() => (showAddStock = !showAddStock)}
			class="fixed bottom-20 right-4 w-14 h-14 rounded-full bg-accent-fresh text-green-950
			       shadow-elevated flex items-center justify-center
			       active:scale-95 transition-all duration-150 z-40"
			aria-label="Bestand hinzufügen"
		>
			<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24"
				fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"
				class="transition-transform duration-200 {showAddStock ? 'rotate-45' : ''}">
				<path d="M5 12h14"/><path d="M12 5v14"/>
			</svg>
		</button>
	{/if}
</main>

<!-- Add stock bottom sheet -->
{#if showAddStock}
	<div class="overlay" on:click={() => (showAddStock = false)} on:keydown={() => {}}></div>
	<div class="fixed bottom-0 left-0 right-0 z-50 animate-slide-up">
		<div class="bottom-sheet">
			<div class="w-10 h-1 bg-surface-200 dark:bg-surface-700 rounded-full mx-auto mb-5"></div>
			<h2 class="font-display font-semibold text-lg mb-4">Bestand hinzufügen</h2>

			<div class="flex flex-col gap-3">
				<select bind:value={addStockData.location_id} class="input">
					<option value="" disabled>Lagerort wählen *</option>
					{#each $locations as loc (loc.id)}
						<option value={loc.id}>{loc.icon ?? '📍'} {loc.name}</option>
					{/each}
				</select>

				<div class="grid grid-cols-2 gap-3">
					<div>
						<label class="text-xs text-surface-500 mb-1 block px-1">Menge *</label>
						<input
							bind:value={addStockData.amount}
							type="number"
							min={$deviceSession.allowFractions ? '0.1' : '1'}
							step={$deviceSession.allowFractions ? '0.1' : '1'}
							class="input"
						/>
					</div>
					<div>
						<label class="text-xs text-surface-500 mb-1 block px-1">
							Preis{#if avgPrice !== null} — <span class="text-brand-600 dark:text-brand-400">⌀ {avgPrice.toFixed(2)} €</span>{/if}
						</label>
						<div class="flex gap-1.5">
							<input
								bind:value={addStockData.price}
								type="number"
								min="0"
								step="0.01"
								placeholder={avgPrice !== null ? avgPrice.toFixed(2) : '0.00'}
								class="input flex-1"
							/>
							{#if avgPrice !== null}
								<button
									on:click={() => (addStockData.price = avgPrice)}
									class="btn-secondary btn-sm text-xs shrink-0 px-2"
									title="Durchschnittspreis übernehmen"
								>⌀</button>
							{/if}
						</div>
					</div>
				</div>

				<div>
					<label class="text-xs text-surface-500 mb-1 block px-1">MHD (optional)</label>
					<input bind:value={addStockData.best_before_date} type="date" class="input" />
				</div>

				<input bind:value={addStockData.note} placeholder="Notiz (optional)" class="input" />

				<button
					on:click={addStock}
					disabled={!addStockData.location_id || addStockData.amount <= 0 || savingStock}
					class="btn-primary mt-2"
				>
					{savingStock ? 'Wird hinzugefügt…' : 'Bestand hinzufügen'}
				</button>
			</div>
		</div>
	</div>
{/if}

<!-- Consume bottom sheet -->
{#if showConsumeDialog && consumeTarget}
	<div class="overlay" on:click={() => (showConsumeDialog = false)} on:keydown={() => {}}></div>
	<div class="fixed bottom-0 left-0 right-0 z-50 animate-slide-up">
		<div class="bottom-sheet">
			<div class="w-10 h-1 bg-surface-200 dark:bg-surface-700 rounded-full mx-auto mb-5"></div>
			<h2 class="font-display font-semibold text-lg mb-1">Verbrauchen</h2>
			<p class="text-sm text-surface-500 mb-4">
				{consumeTarget.location?.name ?? ''} — Bestand: {consumeTarget.amount}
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

<!-- Edit product bottom sheet -->
{#if showEditForm}
	<div class="overlay" on:click={() => (showEditForm = false)} on:keydown={() => {}}></div>
	<div class="fixed bottom-0 left-0 right-0 z-50 animate-slide-up">
		<div class="bottom-sheet">
			<div class="w-10 h-1 bg-surface-200 dark:bg-surface-700 rounded-full mx-auto mb-5"></div>
			<h2 class="font-display font-semibold text-lg mb-4">Produkt bearbeiten</h2>

			<div class="flex flex-col gap-3">
				<input bind:value={editData.name} placeholder="Produktname *" class="input" />
				<input bind:value={editData.description} placeholder="Beschreibung (optional)" class="input" />
				<div class="grid grid-cols-2 gap-3">
					<input bind:value={editData.default_quantity_unit} placeholder="Einheit" class="input" />
					<input bind:value={editData.min_stock_amount} type="number" min="0" placeholder="Mindestbestand" class="input" />
				</div>
				<button
					on:click={saveEdit}
					disabled={!editData.name.trim() || savingEdit}
					class="btn-primary mt-2"
				>
					{savingEdit ? 'Wird gespeichert…' : 'Speichern'}
				</button>
			</div>
		</div>
	</div>
{/if}
