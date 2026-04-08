<!--
  StoreStash — Nerd Stats 📊
  Aggregated statistics dashboard for data enthusiasts.
-->
<script lang="ts">
	import { onMount } from 'svelte';
	import Header from '$components/layout/Header.svelte';

	interface Overview {
		total_value: number;
		total_quantity: number;
		product_count: number;
		stock_count: number;
		location_count: number;
		category_count: number;
		expiring_count: number;
		expired_count: number;
	}

	interface CategoryStat {
		id: string;
		name: string;
		icon: string | null;
		color: string | null;
		product_count: number;
		total_amount: number;
		total_value: number;
	}

	interface LocationStat {
		id: string;
		name: string;
		icon: string | null;
		is_freezer: boolean;
		entry_count: number;
		total_amount: number;
		total_value: number;
	}

	interface TopProduct {
		id: string;
		name: string;
		consume_count: number;
		total_consumed: number;
	}

	interface WasteRatio {
		consumed: number;
		spoiled: number;
		waste_percentage: number;
	}

	let overview: Overview | null = null;
	let categoryStats: CategoryStat[] = [];
	let locationStats: LocationStat[] = [];
	let topProducts: TopProduct[] = [];
	let wasteRatio: WasteRatio | null = null;
	let loading = true;
	let error = '';

	async function loadStats() {
		try {
			const [ov, cat, loc, top, waste] = await Promise.all([
				fetch('/api/v1/stats/overview').then(r => r.json()),
				fetch('/api/v1/stats/by-category').then(r => r.json()),
				fetch('/api/v1/stats/by-location').then(r => r.json()),
				fetch('/api/v1/stats/top-consumed?limit=10').then(r => r.json()),
				fetch('/api/v1/stats/waste-ratio').then(r => r.json()),
			]);
			overview = ov;
			categoryStats = cat;
			locationStats = loc;
			topProducts = top;
			wasteRatio = waste;
		} catch (e) {
			error = 'Statistiken konnten nicht geladen werden';
		} finally {
			loading = false;
		}
	}

	onMount(loadStats);

	function formatCurrency(value: number): string {
		return new Intl.NumberFormat('de-DE', { style: 'currency', currency: 'EUR' }).format(value);
	}

	function formatNumber(value: number): string {
		return new Intl.NumberFormat('de-DE', { maximumFractionDigits: 1 }).format(value);
	}

	$: maxCategoryCount = Math.max(...categoryStats.map(c => c.product_count), 1);
	$: maxLocationEntries = Math.max(...locationStats.map(l => l.entry_count), 1);
	$: maxConsumed = Math.max(...topProducts.map(p => p.total_consumed), 1);
</script>

<svelte:head>
	<title>Nerd Stats — StoreStash</title>
</svelte:head>

<Header title="Nerd Stats" showBack />

<main class="pb-24 px-4 max-w-2xl mx-auto">
	<p class="text-sm text-surface-500 mb-6 px-1">
		📊 Zahlen, Daten, Fakten zu deinem Inventar
	</p>

	{#if loading}
		<div class="flex flex-col gap-4">
			{#each Array(4) as _}
				<div class="card h-24 animate-pulse bg-surface-200 dark:bg-surface-800"></div>
			{/each}
		</div>
	{:else if error}
		<div class="card p-6 text-center text-accent-danger">{error}</div>
	{:else if overview}
		<!-- Overview Cards -->
		<section class="grid grid-cols-2 gap-3 mb-8">
			<div class="card p-4">
				<p class="text-xs text-surface-500 mb-1">Inventarwert</p>
				<p class="font-display text-2xl font-bold text-brand-600 dark:text-brand-400">
					{formatCurrency(overview.total_value)}
				</p>
			</div>
			<div class="card p-4">
				<p class="text-xs text-surface-500 mb-1">Gesamtmenge</p>
				<p class="font-display text-2xl font-bold">
					{formatNumber(overview.total_quantity)}
				</p>
			</div>
			<div class="card p-4">
				<p class="text-xs text-surface-500 mb-1">Produkte</p>
				<p class="font-display text-2xl font-bold">{overview.product_count}</p>
			</div>
			<div class="card p-4">
				<p class="text-xs text-surface-500 mb-1">Einträge</p>
				<p class="font-display text-2xl font-bold">{overview.stock_count}</p>
			</div>
		</section>

		<!-- Expiry status -->
		{#if overview.expiring_count > 0 || overview.expired_count > 0}
			<section class="grid grid-cols-2 gap-3 mb-8">
				{#if overview.expiring_count > 0}
					<div class="card p-4 border-l-4 border-accent-warning">
						<p class="text-xs text-surface-500 mb-1">Bald ablaufend</p>
						<p class="font-display text-2xl font-bold text-accent-warning">
							{overview.expiring_count}
						</p>
						<p class="text-[10px] text-surface-400 mt-1">innerhalb 7 Tage</p>
					</div>
				{/if}
				{#if overview.expired_count > 0}
					<div class="card p-4 border-l-4 border-accent-danger">
						<p class="text-xs text-surface-500 mb-1">Abgelaufen</p>
						<p class="font-display text-2xl font-bold text-accent-danger">
							{overview.expired_count}
						</p>
						<p class="text-[10px] text-surface-400 mt-1">MHD überschritten</p>
					</div>
				{/if}
			</section>
		{/if}

		<!-- Waste Ratio -->
		{#if wasteRatio && (wasteRatio.consumed > 0 || wasteRatio.spoiled > 0)}
			<section class="mb-8">
				<h3 class="font-display font-semibold text-sm text-surface-500 uppercase tracking-wider mb-3 px-1">
					🦸 Verschwendung
				</h3>
				<div class="card p-5">
					<div class="flex items-end justify-between mb-2">
						<div>
							<p class="text-xs text-surface-500">Verschwendungsquote</p>
							<p class="font-display text-3xl font-bold {wasteRatio.waste_percentage < 10 ? 'text-accent-fresh' : wasteRatio.waste_percentage < 25 ? 'text-accent-warning' : 'text-accent-danger'}">
								{wasteRatio.waste_percentage}%
							</p>
						</div>
						<div class="text-right">
							<p class="text-xs text-surface-500">Verbraucht</p>
							<p class="text-sm font-medium">{formatNumber(wasteRatio.consumed)}</p>
							<p class="text-xs text-surface-500 mt-1">Entsorgt</p>
							<p class="text-sm font-medium text-accent-danger">{formatNumber(wasteRatio.spoiled)}</p>
						</div>
					</div>
					<div class="h-2 bg-surface-200 dark:bg-surface-800 rounded-full overflow-hidden mt-3">
						<div
							class="h-full bg-accent-fresh transition-all duration-500"
							style="width: {100 - wasteRatio.waste_percentage}%"
						></div>
					</div>
				</div>
			</section>
		{/if}

		<!-- By Category -->
		{#if categoryStats.length > 0}
			<section class="mb-8">
				<h3 class="font-display font-semibold text-sm text-surface-500 uppercase tracking-wider mb-3 px-1">
					📦 Nach Kategorie
				</h3>
				<div class="card p-5 flex flex-col gap-3">
					{#each categoryStats.filter(c => c.product_count > 0) as cat (cat.id)}
						<div>
							<div class="flex items-center justify-between mb-1">
								<div class="flex items-center gap-2">
									<span class="text-base">{cat.icon || '📦'}</span>
									<span class="text-sm font-medium">{cat.name}</span>
								</div>
								<span class="text-xs text-surface-500 tabular-nums">
									{cat.product_count} {cat.product_count === 1 ? 'Produkt' : 'Produkte'}
								</span>
							</div>
							<div class="h-2 bg-surface-200 dark:bg-surface-800 rounded-full overflow-hidden">
								<div
									class="h-full rounded-full transition-all duration-500"
									style="width: {(cat.product_count / maxCategoryCount) * 100}%; background-color: {cat.color || '#a67652'}"
								></div>
							</div>
						</div>
					{/each}
				</div>
			</section>
		{/if}

		<!-- By Location -->
		{#if locationStats.length > 0}
			<section class="mb-8">
				<h3 class="font-display font-semibold text-sm text-surface-500 uppercase tracking-wider mb-3 px-1">
					🗄️ Lagerort-Auslastung
				</h3>
				<div class="card p-5 flex flex-col gap-3">
					{#each locationStats.filter(l => l.entry_count > 0) as loc (loc.id)}
						<div>
							<div class="flex items-center justify-between mb-1">
								<div class="flex items-center gap-2">
									<span class="text-base">{loc.icon || '🗄️'}</span>
									<span class="text-sm font-medium">{loc.name}</span>
									{#if loc.is_freezer}
										<span class="text-[10px] text-brand-400">❄️</span>
									{/if}
								</div>
								<span class="text-xs text-surface-500 tabular-nums">
									{loc.entry_count} {loc.entry_count === 1 ? 'Eintrag' : 'Einträge'}
								</span>
							</div>
							<div class="h-2 bg-surface-200 dark:bg-surface-800 rounded-full overflow-hidden">
								<div
									class="h-full bg-brand-500 rounded-full transition-all duration-500"
									style="width: {(loc.entry_count / maxLocationEntries) * 100}%"
								></div>
							</div>
						</div>
					{/each}
				</div>
			</section>
		{/if}

		<!-- Top Consumed -->
		{#if topProducts.length > 0}
			<section class="mb-8">
				<h3 class="font-display font-semibold text-sm text-surface-500 uppercase tracking-wider mb-3 px-1">
					🔥 Top 10 Verbrauch
				</h3>
				<div class="card p-5 flex flex-col gap-2.5">
					{#each topProducts as product, i (product.id)}
						<div class="flex items-center gap-3">
							<span class="text-xs font-mono text-surface-400 w-5 text-right tabular-nums">
								{i + 1}.
							</span>
							<div class="flex-1 min-w-0">
								<div class="flex items-baseline justify-between gap-2 mb-1">
									<span class="text-sm font-medium truncate">{product.name}</span>
									<span class="text-xs text-surface-500 tabular-nums shrink-0">
										{formatNumber(product.total_consumed)}×
									</span>
								</div>
								<div class="h-1.5 bg-surface-200 dark:bg-surface-800 rounded-full overflow-hidden">
									<div
										class="h-full bg-gradient-to-r from-brand-500 to-brand-600 rounded-full transition-all duration-500"
										style="width: {(product.total_consumed / maxConsumed) * 100}%"
									></div>
								</div>
							</div>
						</div>
					{/each}
				</div>
			</section>
		{/if}

		<!-- Counts Footer -->
		<div class="text-center text-xs text-surface-400 font-mono mt-12 mb-4">
			{overview.category_count} Kategorien · {overview.location_count} Lagerorte
		</div>
	{/if}
</main>
