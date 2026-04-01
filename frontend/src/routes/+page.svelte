<!--
  StoreStash — Dashboard (Home)
  Overview with quick stats, low stock warnings, and expiring items.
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

	onMount(loadData);
</script>

<svelte:head>
	<title>StoreStash</title>
</svelte:head>

<Header title="StoreStash" showVersion={true} />

<ConnectionBanner {error} onRetry={loadData} />

<main class="page">
	{#if loading}
		<!-- Skeleton stats -->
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
