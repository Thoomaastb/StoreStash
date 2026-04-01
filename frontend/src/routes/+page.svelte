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
