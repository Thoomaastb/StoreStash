<!--
  StoreStash — Products Page
  Lists all products with search, category filter, and add button.
-->
<script lang="ts">
	import Header from '$components/layout/Header.svelte';
	import SearchBar from '$components/ui/SearchBar.svelte';
	import ProductCard from '$components/inventory/ProductCard.svelte';
	import EmptyState from '$components/ui/EmptyState.svelte';
	import { api } from '$api/client';
	import {
		products, categories, filteredProducts,
		searchQuery, selectedCategoryId, showToast
	} from '$stores';
	import { onMount } from 'svelte';
	import type { ProductCreate } from '$types';

	let loading = true;
	let showAddForm = false;
	let newProduct: ProductCreate = { name: '', default_quantity_unit: 'Stück' };
	let saving = false;

	onMount(async () => {
		try {
			const [prodRes, cats] = await Promise.all([
				api.products.list(),
				api.categories.list(),
			]);
			$products = prodRes.items;
			$categories = cats;
		} catch {
			showToast('Fehler beim Laden', 'error');
		} finally {
			loading = false;
		}
	});

	async function addProduct() {
		if (!newProduct.name.trim()) return;
		saving = true;
		try {
			await api.products.create(newProduct);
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
</script>

<svelte:head>
	<title>Produkte — StoreStash</title>
</svelte:head>

<Header title="Produkte" />

<main class="page">
	<!-- Search -->
	<div class="mb-4">
		<SearchBar />
	</div>

	<!-- Category filter chips -->
	{#if $categories.length > 0}
		<div class="flex gap-2 overflow-x-auto pb-3 mb-4 -mx-4 px-4 scrollbar-none">
			<button
				on:click={() => ($selectedCategoryId = null)}
				class="badge shrink-0 {!$selectedCategoryId
					? 'bg-brand-600 text-white'
					: 'bg-surface-100 dark:bg-surface-800 text-surface-600 dark:text-surface-400'}"
			>
				Alle
			</button>
			{#each $categories as cat (cat.id)}
				<button
					on:click={() => ($selectedCategoryId = $selectedCategoryId === cat.id ? null : cat.id)}
					class="badge shrink-0 {$selectedCategoryId === cat.id
						? 'bg-brand-600 text-white'
						: 'bg-surface-100 dark:bg-surface-800 text-surface-600 dark:text-surface-400'}"
				>
					{cat.icon ?? ''} {cat.name}
				</button>
			{/each}
		</div>
	{/if}

	<!-- Product list -->
	{#if loading}
		<div class="flex items-center justify-center py-20">
			<div class="w-8 h-8 border-2 border-brand-500 border-t-transparent rounded-full animate-spin"></div>
		</div>
	{:else if $filteredProducts.length === 0}
		{#if $searchQuery}
			<EmptyState
				icon="search"
				title="Keine Treffer"
				description="Versuche einen anderen Suchbegriff."
			/>
		{:else}
			<EmptyState
				icon="package"
				title="Keine Produkte"
				description="Erstelle dein erstes Produkt."
			/>
		{/if}
	{:else}
		<div class="flex flex-col gap-2">
			{#each $filteredProducts as product (product.id)}
				<ProductCard {product} />
			{/each}
		</div>
	{/if}

	<!-- Add product FAB -->
	<button
		on:click={() => (showAddForm = !showAddForm)}
		class="fixed bottom-20 right-4 w-14 h-14 rounded-full bg-brand-600 text-white 
		       shadow-elevated flex items-center justify-center
		       active:scale-95 transition-all duration-150 z-40
		       hover:bg-brand-700 dark:bg-brand-500 dark:hover:bg-brand-600"
		aria-label="Produkt hinzufügen"
	>
		<svg
			xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24"
			fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"
			class="transition-transform duration-200 {showAddForm ? 'rotate-45' : ''}"
		>
			<path d="M5 12h14"/><path d="M12 5v14"/>
		</svg>
	</button>

	<!-- Add product bottom sheet -->
	{#if showAddForm}
		<div class="overlay" on:click={() => (showAddForm = false)} on:keydown={() => {}}></div>
		<div class="fixed bottom-0 left-0 right-0 z-50 animate-slide-up">
			<div class="bg-white dark:bg-surface-900 rounded-t-3xl shadow-elevated p-6 pb-safe max-w-2xl mx-auto">
				<div class="w-10 h-1 bg-surface-200 dark:bg-surface-700 rounded-full mx-auto mb-5"></div>
				<h2 class="font-display font-semibold text-lg mb-4">Neues Produkt</h2>

				<div class="flex flex-col gap-3">
					<input
						bind:value={newProduct.name}
						placeholder="Produktname *"
						class="input"
						autofocus
					/>

					<select
						bind:value={newProduct.category_id}
						class="input"
					>
						<option value={undefined}>Kategorie (optional)</option>
						{#each $categories as cat (cat.id)}
							<option value={cat.id}>{cat.icon ?? ''} {cat.name}</option>
						{/each}
					</select>

					<div class="grid grid-cols-2 gap-3">
						<input
							bind:value={newProduct.default_quantity_unit}
							placeholder="Einheit"
							class="input"
						/>
						<input
							bind:value={newProduct.min_stock_amount}
							type="number"
							min="0"
							placeholder="Mindestbestand"
							class="input"
						/>
					</div>

					<button
						on:click={addProduct}
						disabled={!newProduct.name.trim() || saving}
						class="btn-primary mt-2"
					>
						{saving ? 'Wird erstellt…' : 'Produkt erstellen'}
					</button>
				</div>
			</div>
		</div>
	{/if}
</main>
