<!--
  StoreStash — Dashboard (Home)
  Overview with quick stats, quick consume, low stock warnings, and expiring items.
-->
<script lang="ts">
	import Header from '$components/layout/Header.svelte';
	import ProductCard from '$components/inventory/ProductCard.svelte';
	import EmptyState from '$components/ui/EmptyState.svelte';
	import Skeleton from '$components/ui/Skeleton.svelte';
	import ConnectionBanner from '$components/ui/ConnectionBanner.svelte';
	import { api } from '$api/client';
	import { products, lowStockProducts, showToast } from '$stores';
	import { onMount } from 'svelte';
	import type { ProductListItem, StockEntry } from '$types';

	let expiringItems: StockEntry[] = [];
	let totalProducts = 0;
	let loading = true;
	let error = '';

	// Quick consume: products with stock > 0, sorted by total_stock desc (most stocked = most used)
	$: quickConsumeProducts = $products
		.filter(p => p.total_stock > 0)
		.sort((a, b) => {
			if (a.is_favorite !== b.is_favorite) return a.is_favorite ? -1 : 1;
			return b.total_stock - a.total_stock;
		})
		.slice(0, 10);

	let consumingId: string | null = null;

	async function toggleFavorite(product: ProductListItem) {
		try {
			const res = await fetch(`/api/v1/products/${product.id}/favorite`, { method: 'PATCH' });
			if (res.ok) {
				const data = await res.json();
				product.is_favorite = data.is_favorite;
				$products = [...$products];
			}
		} catch {}
	}

	async function loadData() {
		loading = true;
		error = '';
		try {
			const [prodRes, expiring] = await Promise.all([
				api.products.list(),
				api.stock.expiring(7),
			]);
			$products = prodRes.items;
			totalProducts = prodRes.total;
			expiringItems = expiring;
		} catch (err) {
			error = 'Daten konnten nicht geladen werden';
		} finally {
			loading = false;
		}
	}

	async function quickConsume(product: ProductListItem) {
		consumingId = product.id;
		try {
			// Get stock entries for this product, consume 1 from the oldest
			const entries = await api.stock.list({ product_id: product.id });
			if (entries.length === 0) {
				showToast('Kein Bestand vorhanden', 'error');
				return;
			}
			await api.stock.consume({
				stock_entry_id: entries[0].id,
				amount: 1,
			});
			// Reload products to update counts
			const res = await api.products.list();
			$products = res.items;
			showToast(`${product.name}: 1× verbraucht`, 'success');
		} catch {
			showToast('Fehler', 'error');
		} finally {
			consumingId = null;
		}
	}

	onMount(loadData);
</script>

<svelte:head>
	<title>StoreStash</title>
</svelte:head>

<Header title="StoreStash" showVersion={true} />

<ConnectionBanner {error} onRetry={loadData} />

<main class="page">
	{#if loading}
		<div class="grid grid-cols-3 gap-3 mb-6">
			<Skeleton variant="stat" />
			<Skeleton variant="stat" />
			<Skeleton variant="stat" />
		</div>
		<Skeleton variant="list" lines={4} />
	{:else}
		<!-- Quick stats -->
		<div class="grid grid-cols-3 gap-3 mb-6">
			<a href="/products" class="card p-4 text-center active:scale-[0.97] transition-transform">
				<p class="font-display text-2xl font-bold text-brand-600 dark:text-brand-400">{totalProducts}</p>
				<p class="text-xs text-surface-500 mt-0.5">Produkte</p>
			</a>
			<div class="card p-4 text-center">
				<p class="font-display text-2xl font-bold text-accent-warning">{$lowStockProducts.length}</p>
				<p class="text-xs text-surface-500 mt-0.5">Knapper Bestand</p>
			</div>
			<div class="card p-4 text-center">
				<p class="font-display text-2xl font-bold text-accent-danger">{expiringItems.length}</p>
				<p class="text-xs text-surface-500 mt-0.5">Läuft ab</p>
			</div>
		</div>

		<!-- Quick scan action -->
		<a
			href="/scan"
			class="card px-4 py-3.5 mb-6 flex items-center gap-3.5 active:scale-[0.98] transition-transform"
		>
			<div class="w-10 h-10 rounded-2xl bg-brand-600/10 dark:bg-brand-400/10 flex items-center justify-center shrink-0">
				<svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" class="text-brand-600 dark:text-brand-400">
					<path d="M3 7V5a2 2 0 0 1 2-2h2"/><path d="M17 3h2a2 2 0 0 1 2 2v2"/><path d="M21 17v2a2 2 0 0 1-2 2h-2"/><path d="M7 21H5a2 2 0 0 1-2-2v-2"/>
					<path d="M7 12h10"/><path d="M7 8h10"/><path d="M7 16h10"/>
				</svg>
			</div>
			<div class="flex-1">
				<p class="font-medium text-sm">Barcode scannen</p>
				<p class="text-xs text-surface-500">Produkt per Kamera erfassen</p>
			</div>
			<svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="text-surface-400"><path d="m9 18 6-6-6-6"/></svg>
		</a>

		<!-- Quick Consume section -->
		{#if quickConsumeProducts.length > 0}
			<section class="mb-6">
				<h2 class="font-display font-semibold text-sm text-surface-500 uppercase tracking-wider mb-3 px-1">
					Quick Consume
				</h2>
				<div class="grid grid-cols-2 gap-2">
					{#each quickConsumeProducts as product (product.id)}
						{@const isConsuming = consumingId === product.id}
						{@const isFav = product.is_favorite}
						<div class="card px-3 py-3 flex items-center gap-2.5 {isConsuming ? 'opacity-50' : ''}">
							<button
								on:click|stopPropagation={() => toggleFavorite(product)}
								class="w-5 h-5 flex items-center justify-center shrink-0 transition-transform active:scale-125"
								aria-label={isFav ? 'Favorit entfernen' : 'Als Favorit markieren'}
							>
								{#if isFav}
									<svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" viewBox="0 0 24 24" fill="currentColor" class="text-amber-400"><path d="m12 2 3.09 6.26L22 9.27l-5 4.87 1.18 6.88L12 17.77l-6.18 3.25L7 14.14 2 9.27l6.91-1.01L12 2z"/></svg>
								{:else}
									<svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" class="text-surface-600"><path d="m12 2 3.09 6.26L22 9.27l-5 4.87 1.18 6.88L12 17.77l-6.18 3.25L7 14.14 2 9.27l6.91-1.01L12 2z"/></svg>
								{/if}
							</button>
							<button
								on:click={() => quickConsume(product)}
								disabled={isConsuming}
								class="flex-1 flex items-center gap-2 text-left active:scale-[0.96] transition-all duration-100 min-w-0"
							>
								<div
									class="w-8 h-8 rounded-xl flex items-center justify-center shrink-0 text-sm"
									style={product.category?.color ? `background-color: ${product.category.color}22` : ''}
								>
									{product.category?.icon ?? '📦'}
								</div>
								<div class="flex-1 min-w-0">
									<p class="text-xs font-medium truncate">{product.name}</p>
									<p class="text-[10px] text-surface-400">{product.total_stock}× vorhanden</p>
								</div>
								<div class="w-7 h-7 rounded-lg bg-accent-danger/10 flex items-center justify-center shrink-0">
									{#if isConsuming}
										<div class="w-3 h-3 border border-accent-danger border-t-transparent rounded-full animate-spin"></div>
									{:else}
										<svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" class="text-accent-danger">
											<path d="M5 12h14"/>
										</svg>
									{/if}
								</div>
							</button>
						</div>
					{/each}
				</div>
			</section>
		{/if}

		<!-- Low stock section -->
		{#if $lowStockProducts.length > 0}
			<section class="mb-6">
				<h2 class="font-display font-semibold text-sm text-surface-500 uppercase tracking-wider mb-3 px-1">
					Knapper Bestand
				</h2>
				<div class="flex flex-col gap-2">
					{#each $lowStockProducts.slice(0, 5) as product (product.id)}
						<ProductCard {product} />
					{/each}
				</div>
			</section>
		{/if}

		<!-- Expiring section -->
		{#if expiringItems.length > 0}
			<section class="mb-6">
				<h2 class="font-display font-semibold text-sm text-surface-500 uppercase tracking-wider mb-3 px-1">
					Bald ablaufend
				</h2>
				<div class="flex flex-col gap-2">
					{#each expiringItems.slice(0, 5) as entry (entry.id)}
						<a href="/products/{entry.product_id}" class="card px-4 py-3 flex items-center gap-3 active:scale-[0.98] transition-transform">
							<div class="flex-1 min-w-0">
								<p class="font-medium text-sm truncate">{entry.product?.name ?? '–'}</p>
								<p class="text-xs text-surface-500">{entry.location?.name ?? '–'}</p>
							</div>
							<div class="text-right">
								{#if entry.best_before_date}
									<p class="text-xs font-medium text-accent-danger">
										{new Date(entry.best_before_date).toLocaleDateString('de-DE')}
									</p>
								{/if}
								<p class="text-xs text-surface-400">{entry.amount}×</p>
							</div>
						</a>
					{/each}
				</div>
			</section>
		{/if}

		<!-- Empty state -->
		{#if totalProducts === 0 && !error}
			<EmptyState
				icon="package"
				title="Willkommen bei StoreStash"
				description="Erstelle dein erstes Produkt, um loszulegen."
				actionLabel="Produkt erstellen"
				actionHref="/products"
			/>
		{/if}
	{/if}
</main>
