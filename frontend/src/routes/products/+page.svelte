<!--
  StoreStash — Products Page
  Lists products with search, category filter, sort, stock filter, and bulk actions.
-->
<script lang="ts">
	import Header from '$components/layout/Header.svelte';
	import SearchBar from '$components/ui/SearchBar.svelte';
	import ProductCard from '$components/inventory/ProductCard.svelte';
	import EmptyState from '$components/ui/EmptyState.svelte';
	import Skeleton from '$components/ui/Skeleton.svelte';
	import ConnectionBanner from '$components/ui/ConnectionBanner.svelte';
	import { api } from '$api/client';
	import {
		products, categories, filteredProducts,
		searchQuery, selectedCategoryId, sortBy, stockFilter,
		bulkMode, selectedProductIds, showToast
	} from '$stores';
	import { onMount } from 'svelte';
	import type { ProductCreate } from '$types';

	let loading = true;
	let error = '';
	let showAddForm = false;
	let showSortFilter = false;
	let newProduct: ProductCreate = { name: '', default_quantity_unit: 'Stück' };
	let saving = false;
	let nameError = '';
	let bulkConsuming = false;

	async function loadData() {
		loading = true;
		error = '';
		try {
			const [prodRes, cats] = await Promise.all([
				api.products.list(),
				api.categories.list(),
			]);
			$products = prodRes.items;
			$categories = cats;
		} catch {
			error = 'Produkte konnten nicht geladen werden';
		} finally {
			loading = false;
		}
	}

	onMount(loadData);

	function validateName(name: string): string {
		if (!name.trim()) return 'Name ist erforderlich';
		if (name.trim().length < 2) return 'Mindestens 2 Zeichen';
		if (name.trim().length > 200) return 'Maximal 200 Zeichen';
		return '';
	}

	$: nameError = newProduct.name ? validateName(newProduct.name) : '';
	$: canSave = newProduct.name.trim().length >= 2 && !saving;
	$: selectedCount = $selectedProductIds.size;

	async function addProduct() {
		const err = validateName(newProduct.name);
		if (err) { nameError = err; return; }
		saving = true;
		try {
			const payload: Record<string, any> = {
				name: newProduct.name.trim(),
				default_quantity_unit: newProduct.default_quantity_unit || 'Stück',
				min_stock_amount: Number(newProduct.min_stock_amount) || 0,
			};
			if (newProduct.category_id) payload.category_id = newProduct.category_id;
			if (newProduct.description) payload.description = newProduct.description;
			if (newProduct.barcode) payload.barcode = newProduct.barcode;

			await api.products.create(payload as any);
			const res = await api.products.list();
			$products = res.items;
			showToast('Produkt erstellt', 'success');
			showAddForm = false;
			newProduct = { name: '', default_quantity_unit: 'Stück' };
		} catch {
			showToast('Fehler beim Erstellen', 'error');
		} finally {
			saving = false;
		}
	}

	function toggleBulk() {
		$bulkMode = !$bulkMode;
		if (!$bulkMode) $selectedProductIds = new Set();
	}

	function toggleSelect(id: string) {
		const s = new Set($selectedProductIds);
		if (s.has(id)) s.delete(id); else s.add(id);
		$selectedProductIds = s;
	}

	function selectAll() {
		$selectedProductIds = new Set($filteredProducts.map(p => p.id));
	}

	async function bulkConsume() {
		if (selectedCount === 0) return;
		bulkConsuming = true;
		let success = 0;
		let failed = 0;

		for (const productId of $selectedProductIds) {
			try {
				const entries = await api.stock.list({ product_id: productId });
				if (entries.length > 0) {
					// Consume 1 from the first (oldest) entry
					await api.stock.consume({
						stock_entry_id: entries[0].id,
						amount: 1,
					});
					success++;
				}
			} catch {
				failed++;
			}
		}

		const res = await api.products.list();
		$products = res.items;
		$bulkMode = false;
		$selectedProductIds = new Set();
		bulkConsuming = false;

		if (failed > 0) {
			showToast(`${success} verbraucht, ${failed} fehlgeschlagen`, 'error');
		} else {
			showToast(`${success} Produkte: je 1 verbraucht`, 'success');
		}
	}

	const sortOptions = [
		{ value: 'name', label: 'Name A–Z' },
		{ value: 'stock-asc', label: 'Bestand aufsteigend' },
		{ value: 'stock-desc', label: 'Bestand absteigend' },
		{ value: 'category', label: 'Kategorie' },
	] as const;

	const stockFilterOptions = [
		{ value: 'all', label: 'Alle', emoji: '📦' },
		{ value: 'ok', label: 'Ausreichend', emoji: '✅' },
		{ value: 'low', label: 'Knapp', emoji: '⚠️' },
		{ value: 'out', label: 'Leer', emoji: '❌' },
	] as const;
</script>

<svelte:head>
	<title>Produkte — StoreStash</title>
</svelte:head>

<Header title="Produkte" />

<ConnectionBanner {error} onRetry={loadData} />

<main class="page">
	<!-- Search + Sort/Filter toggle -->
	<div class="flex gap-2 mb-4">
		<div class="flex-1"><SearchBar /></div>
		<button
			on:click={() => (showSortFilter = !showSortFilter)}
			class="btn-icon btn-secondary shrink-0 {showSortFilter ? 'ring-2 ring-brand-500' : ''}"
			aria-label="Sortieren & Filtern"
		>
			<svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
				<path d="m3 16 4 4 4-4"/><path d="M7 20V4"/><path d="m21 8-4-4-4 4"/><path d="M17 4v16"/>
			</svg>
		</button>
		<button
			on:click={toggleBulk}
			class="btn-icon btn-secondary shrink-0 {$bulkMode ? 'ring-2 ring-brand-500' : ''}"
			aria-label="Mehrfachauswahl"
		>
			<svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
				<rect width="18" height="18" x="3" y="3" rx="2"/><path d="m9 12 2 2 4-4"/>
			</svg>
		</button>
	</div>

	<!-- Sort & Filter panel (collapsible) -->
	{#if showSortFilter}
		<div class="card p-4 mb-4 animate-slide-down">
			<div class="mb-3">
				<p class="text-xs text-surface-500 font-medium mb-2">Sortierung</p>
				<div class="flex flex-wrap gap-1.5">
					{#each sortOptions as opt}
						<button
							on:click={() => ($sortBy = opt.value)}
							class="badge shrink-0 {$sortBy === opt.value
								? 'bg-brand-600 text-white'
								: 'bg-surface-100 dark:bg-surface-800 text-surface-600 dark:text-surface-400'}"
						>{opt.label}</button>
					{/each}
				</div>
			</div>
			<div>
				<p class="text-xs text-surface-500 font-medium mb-2">Bestandsstatus</p>
				<div class="flex flex-wrap gap-1.5">
					{#each stockFilterOptions as opt}
						<button
							on:click={() => ($stockFilter = opt.value)}
							class="badge shrink-0 {$stockFilter === opt.value
								? 'bg-brand-600 text-white'
								: 'bg-surface-100 dark:bg-surface-800 text-surface-600 dark:text-surface-400'}"
						>{opt.emoji} {opt.label}</button>
					{/each}
				</div>
			</div>
		</div>
	{/if}

	<!-- Category filter chips -->
	{#if $categories.length > 0}
		<div class="flex gap-2 overflow-x-auto pb-3 mb-4 -mx-4 px-4 scrollbar-none">
			<button
				on:click={() => ($selectedCategoryId = null)}
				class="badge shrink-0 {!$selectedCategoryId
					? 'bg-brand-600 text-white'
					: 'bg-surface-100 dark:bg-surface-800 text-surface-600 dark:text-surface-400'}"
			>Alle</button>
			{#each $categories as cat (cat.id)}
				<button
					on:click={() => ($selectedCategoryId = $selectedCategoryId === cat.id ? null : cat.id)}
					class="badge shrink-0 {$selectedCategoryId === cat.id
						? 'bg-brand-600 text-white'
						: 'bg-surface-100 dark:bg-surface-800 text-surface-600 dark:text-surface-400'}"
				>{cat.icon ?? ''} {cat.name}</button>
			{/each}
		</div>
	{/if}

	<!-- Bulk mode header -->
	{#if $bulkMode}
		<div class="flex items-center justify-between mb-3 px-1 animate-fade-in">
			<span class="text-sm font-medium text-brand-600 dark:text-brand-400">
				{selectedCount} ausgewählt
			</span>
			<div class="flex gap-2">
				<button on:click={selectAll} class="btn-sm btn-secondary text-xs">Alle</button>
				<button
					on:click={bulkConsume}
					disabled={selectedCount === 0 || bulkConsuming}
					class="btn-sm btn-primary text-xs"
				>
					{bulkConsuming ? 'Verarbeite…' : `${selectedCount}× verbrauchen`}
				</button>
			</div>
		</div>
	{/if}

	<!-- Result count -->
	{#if !loading && $filteredProducts.length > 0}
		<p class="text-xs text-surface-400 mb-2 px-1">{$filteredProducts.length} Produkte</p>
	{/if}

	<!-- Product list -->
	{#if loading}
		<div class="flex flex-col gap-2">
			<Skeleton variant="list" lines={6} />
		</div>
	{:else if $filteredProducts.length === 0}
		{#if $searchQuery || $stockFilter !== 'all'}
			<EmptyState icon="search" title="Keine Treffer" description="Versuche andere Filter oder Suchbegriffe." />
		{:else if !error}
			<EmptyState icon="package" title="Keine Produkte" description="Erstelle dein erstes Produkt." />
		{/if}
	{:else}
		<div class="flex flex-col gap-2">
			{#each $filteredProducts as product (product.id)}
				{#if $bulkMode}
					<button
						on:click={() => toggleSelect(product.id)}
						class="card px-4 py-3.5 flex items-center gap-3.5 text-left w-full transition-all duration-100
						       {$selectedProductIds.has(product.id) ? 'ring-2 ring-brand-500' : ''}"
					>
						<div class="w-6 h-6 rounded-lg border-2 flex items-center justify-center shrink-0 transition-colors
						            {$selectedProductIds.has(product.id)
							? 'bg-brand-600 border-brand-600 text-white'
							: 'border-surface-300 dark:border-surface-600'}">
							{#if $selectedProductIds.has(product.id)}
								<svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M20 6 9 17l-5-5"/></svg>
							{/if}
						</div>
						<div
							class="w-10 h-10 rounded-2xl flex items-center justify-center shrink-0"
							style={product.category?.color ? `background-color: ${product.category.color}22` : ''}
						>
							<span class="text-lg">{product.category?.icon ?? '📦'}</span>
						</div>
						<div class="flex-1 min-w-0">
							<p class="font-medium text-sm truncate">{product.name}</p>
							{#if product.category}
								<p class="text-xs text-surface-500 truncate">{product.category.name}</p>
							{/if}
						</div>
						<div class="text-right shrink-0">
							<p class="font-display font-semibold tabular-nums
							          {product.min_stock_amount > 0 && product.total_stock <= product.min_stock_amount
								? 'text-accent-danger'
								: product.total_stock > 0 ? 'text-accent-fresh dark:text-green-400' : 'text-surface-400'}">
								{product.total_stock}
							</p>
						</div>
					</button>
				{:else}
					<ProductCard {product} />
				{/if}
			{/each}
		</div>
	{/if}

	<!-- Add product FAB -->
	{#if !$bulkMode}
		<button
			on:click={() => (showAddForm = !showAddForm)}
			class="fixed bottom-20 right-4 w-14 h-14 rounded-full bg-brand-600 text-white
			       shadow-elevated flex items-center justify-center
			       active:scale-95 transition-all duration-150 z-40
			       hover:bg-brand-700 dark:bg-brand-500 dark:hover:bg-brand-600"
			aria-label="Produkt hinzufügen"
		>
			<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24"
				fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"
				class="transition-transform duration-200 {showAddForm ? 'rotate-45' : ''}">
				<path d="M5 12h14"/><path d="M12 5v14"/>
			</svg>
		</button>
	{/if}

	<!-- Add product bottom sheet -->
	{#if showAddForm}
		<div class="overlay" on:click={() => (showAddForm = false)} on:keydown={() => {}}></div>
		<div class="fixed bottom-0 left-0 right-0 z-50 animate-slide-up">
			<div class="bottom-sheet">
				<div class="w-10 h-1 bg-surface-200 dark:bg-surface-700 rounded-full mx-auto mb-5"></div>
				<h2 class="font-display font-semibold text-lg mb-4">Neues Produkt</h2>

				<div class="flex flex-col gap-3">
					<div>
						<input
							bind:value={newProduct.name}
							placeholder="Produktname *"
							class="input {nameError && newProduct.name ? 'border-accent-danger focus:border-accent-danger focus:ring-accent-danger/20' : ''}"
							autofocus
						/>
						{#if nameError && newProduct.name}
							<p class="text-xs text-accent-danger mt-1 px-1">{nameError}</p>
						{/if}
					</div>

					<select bind:value={newProduct.category_id} class="input">
						<option value={undefined}>Kategorie (optional)</option>
						{#each $categories as cat (cat.id)}
							<option value={cat.id}>{cat.icon ?? ''} {cat.name}</option>
						{/each}
					</select>

					<div class="grid grid-cols-2 gap-3">
						<input bind:value={newProduct.default_quantity_unit} placeholder="Einheit" class="input" />
						<input bind:value={newProduct.min_stock_amount} type="number" min="0" placeholder="Mindestbestand" class="input" />
					</div>

					<button on:click={addProduct} disabled={!canSave} class="btn-primary mt-2">
						{saving ? 'Wird erstellt…' : 'Produkt erstellen'}
					</button>
				</div>
			</div>
		</div>
	{/if}
</main>
