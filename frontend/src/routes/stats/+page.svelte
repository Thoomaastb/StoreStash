<!--
  StoreStash — Nerd Stats 📊
  Charts: SVG donut, waste gauge, activity sparkline, bar charts.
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

	interface ActivityDay {
		date: string;
		add: number;
		consume: number;
		spoiled: number;
	}

	let overview: Overview | null = null;
	let categoryStats: CategoryStat[] = [];
	let locationStats: LocationStat[] = [];
	let topProducts: TopProduct[] = [];
	let wasteRatio: WasteRatio | null = null;
	let activity: ActivityDay[] = [];
	let loading = true;
	let error = '';

	async function loadStats() {
		try {
			const [ov, cat, loc, top, waste, act] = await Promise.all([
				fetch('/api/v1/stats/overview').then(r => r.json()),
				fetch('/api/v1/stats/by-category').then(r => r.json()),
				fetch('/api/v1/stats/by-location').then(r => r.json()),
				fetch('/api/v1/stats/top-consumed?limit=10').then(r => r.json()),
				fetch('/api/v1/stats/waste-ratio').then(r => r.json()),
				fetch('/api/v1/stats/activity?days=30').then(r => r.json()),
			]);
			overview = ov;
			categoryStats = cat;
			locationStats = loc;
			topProducts = top;
			wasteRatio = waste;
			activity = act;
		} catch {
			error = 'Statistiken konnten nicht geladen werden';
		} finally {
			loading = false;
		}
	}

	onMount(loadStats);

	function fmt(v: number): string {
		return new Intl.NumberFormat('de-DE', { maximumFractionDigits: 1 }).format(v);
	}
	function eur(v: number): string {
		return new Intl.NumberFormat('de-DE', { style: 'currency', currency: 'EUR' }).format(v);
	}

	// Donut chart helpers
	function donutSegments(cats: CategoryStat[]) {
		const filtered = cats.filter(c => c.product_count > 0);
		const total = filtered.reduce((s, c) => s + c.product_count, 0);
		if (total === 0) return [];
		let offset = 0;
		return filtered.map(c => {
			const pct = (c.product_count / total) * 100;
			const seg = { ...c, pct, offset, color: c.color || '#a67652' };
			offset += pct;
			return seg;
		});
	}

	// Waste gauge angle (0-180)
	function gaugeAngle(pct: number): number {
		return Math.min(pct, 100) * 1.8;
	}

	// Sparkline path
	function sparklinePath(data: ActivityDay[], key: 'add' | 'consume'): string {
		if (data.length < 2) return '';
		const vals = data.map(d => d[key] || 0);
		const max = Math.max(...vals, 1);
		const w = 300, h = 60;
		const step = w / (vals.length - 1);
		return vals.map((v, i) => `${i === 0 ? 'M' : 'L'}${i * step},${h - (v / max) * h}`).join(' ');
	}

	$: segments = donutSegments(categoryStats);
	$: maxLocationEntries = Math.max(...locationStats.map(l => l.entry_count), 1);
	$: maxConsumed = Math.max(...topProducts.map(p => p.total_consumed), 1);
</script>

<svelte:head>
	<title>Nerd Stats — StoreStash</title>
</svelte:head>

<Header title="Nerd Stats" showBack />

<main class="pb-24 px-4 max-w-5xl mx-auto">
	<p class="text-sm text-surface-500 mb-6 px-1">📊 Zahlen, Daten, Fakten zu deinem Inventar</p>

	{#if loading}
		<div class="flex flex-col gap-4">
			{#each Array(4) as _}<div class="card h-24 animate-pulse bg-surface-200 dark:bg-surface-800"></div>{/each}
		</div>
	{:else if error}
		<div class="card p-6 text-center text-accent-danger">{error}</div>
	{:else if overview}

		<!-- Overview Cards -->
		<section class="grid grid-cols-2 md:grid-cols-4 gap-3 mb-8">
			<div class="card p-4">
				<p class="text-xs text-surface-500 mb-1">Inventarwert</p>
				<p class="font-display text-2xl font-bold text-brand-600 dark:text-brand-400">{eur(overview.total_value)}</p>
			</div>
			<div class="card p-4">
				<p class="text-xs text-surface-500 mb-1">Gesamtmenge</p>
				<p class="font-display text-2xl font-bold">{fmt(overview.total_quantity)}</p>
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

		<!-- Expiry -->
		{#if overview.expiring_count > 0 || overview.expired_count > 0}
			<section class="grid grid-cols-2 gap-3 mb-8">
				{#if overview.expiring_count > 0}
					<div class="card p-4 border-l-4 border-accent-warning">
						<p class="text-xs text-surface-500 mb-1">Bald ablaufend</p>
						<p class="font-display text-2xl font-bold text-accent-warning">{overview.expiring_count}</p>
						<p class="text-[10px] text-surface-400 mt-1">innerhalb 7 Tage</p>
					</div>
				{/if}
				{#if overview.expired_count > 0}
					<div class="card p-4 border-l-4 border-accent-danger">
						<p class="text-xs text-surface-500 mb-1">Abgelaufen</p>
						<p class="font-display text-2xl font-bold text-accent-danger">{overview.expired_count}</p>
						<p class="text-[10px] text-surface-400 mt-1">MHD überschritten</p>
					</div>
				{/if}
			</section>
		{/if}

		<!-- Two-column: Donut + Waste Gauge -->
		<section class="grid grid-cols-1 md:grid-cols-2 gap-4 mb-8">

			<!-- Category Donut -->
			{#if segments.length > 0}
				<div class="card p-5">
					<h3 class="font-display font-semibold text-sm text-surface-500 uppercase tracking-wider mb-4">📦 Kategorien</h3>
					<div class="flex items-center gap-6">
						<svg viewBox="0 0 42 42" class="w-32 h-32 shrink-0">
							<circle cx="21" cy="21" r="15.9" fill="none" stroke="var(--color-surface-800, #292524)" stroke-width="5" />
							{#each segments as seg, i}
								<circle
									cx="21" cy="21" r="15.9"
									fill="none"
									stroke={seg.color}
									stroke-width="5"
									stroke-dasharray="{seg.pct} {100 - seg.pct}"
									stroke-dashoffset="{-seg.offset + 25}"
									class="transition-all duration-500"
									style="opacity: 0.85"
								/>
							{/each}
							<text x="21" y="22" text-anchor="middle" dominant-baseline="central"
								class="fill-current text-[5px] font-bold">{segments.reduce((s,c) => s + c.product_count, 0)}</text>
						</svg>
						<div class="flex flex-col gap-1.5 min-w-0 flex-1">
							{#each segments.slice(0, 6) as seg}
								<div class="flex items-center gap-2 text-xs">
									<span class="w-2.5 h-2.5 rounded-full shrink-0" style="background:{seg.color}"></span>
									<span class="truncate">{seg.icon || ''} {seg.name}</span>
									<span class="text-surface-500 ml-auto tabular-nums">{seg.product_count}</span>
								</div>
							{/each}
							{#if segments.length > 6}
								<p class="text-[10px] text-surface-500">+{segments.length - 6} weitere</p>
							{/if}
						</div>
					</div>
				</div>
			{/if}

			<!-- Waste Gauge -->
			{#if wasteRatio && (wasteRatio.consumed > 0 || wasteRatio.spoiled > 0)}
				{@const pct = wasteRatio.waste_percentage}
				{@const angle = gaugeAngle(100 - pct)}
				{@const rad = (angle * Math.PI) / 180}
				{@const endX = 60 - 50 * Math.cos(rad)}
				{@const endY = 65 - 50 * Math.sin(rad)}
				{@const gaugeColor = pct < 10 ? 'var(--color-accent-fresh, #22c55e)' : pct < 25 ? 'var(--color-accent-warning, #f59e0b)' : 'var(--color-accent-danger, #ef4444)'}
				<div class="card p-5">
					<h3 class="font-display font-semibold text-sm text-surface-500 uppercase tracking-wider mb-4">🦸 Verschwendung</h3>
					<div class="flex flex-col items-center">
						<svg viewBox="0 0 120 70" class="w-40 h-24 mb-2">
							<!-- Background arc -->
							<path d="M10,65 A50,50 0 0,1 110,65" fill="none" stroke="var(--color-surface-800, #292524)" stroke-width="8" stroke-linecap="round" />
							<!-- Value arc -->
							<path d="M10,65 A50,50 0 {angle > 90 ? 1 : 0},1 {endX},{endY}"
								fill="none"
								stroke={gaugeColor}
								stroke-width="8" stroke-linecap="round"
								class="transition-all duration-700"
							/>
							<text x="60" y="58" text-anchor="middle" class="fill-current text-lg font-bold">{pct}%</text>
						</svg>
						<div class="flex gap-6 text-xs text-surface-400">
							<span>✅ Verbraucht: <strong class="text-surface-200">{fmt(wasteRatio.consumed)}</strong></span>
							<span>🗑️ Entsorgt: <strong class="text-accent-danger">{fmt(wasteRatio.spoiled)}</strong></span>
						</div>
					</div>
				</div>
			{/if}
		</section>

		<!-- Activity Sparkline -->
		{#if activity.length > 1}
			<section class="card p-5 mb-8">
				<h3 class="font-display font-semibold text-sm text-surface-500 uppercase tracking-wider mb-4">📈 Aktivität (30 Tage)</h3>
				<svg viewBox="0 0 300 70" class="w-full h-20" preserveAspectRatio="none">
					<!-- Consume line -->
					<path d={sparklinePath(activity, 'consume')} fill="none" stroke="var(--color-brand-500, #a67652)" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" />
					<!-- Add line -->
					<path d={sparklinePath(activity, 'add')} fill="none" stroke="var(--color-accent-fresh, #22c55e)" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" opacity="0.6" />
				</svg>
				<div class="flex gap-4 mt-2 text-xs text-surface-500">
					<span class="flex items-center gap-1.5"><span class="w-3 h-0.5 bg-brand-500 rounded"></span> Verbraucht</span>
					<span class="flex items-center gap-1.5"><span class="w-3 h-0.5 bg-accent-fresh rounded opacity-60"></span> Hinzugefügt</span>
				</div>
			</section>
		{/if}

		<!-- Location Utilization -->
		{#if locationStats.length > 0}
			<section class="mb-8">
				<h3 class="font-display font-semibold text-sm text-surface-500 uppercase tracking-wider mb-3 px-1">🗄️ Lagerort-Auslastung</h3>
				<div class="card p-5 flex flex-col gap-3">
					{#each locationStats.filter(l => l.entry_count > 0) as loc (loc.id)}
						<div>
							<div class="flex items-center justify-between mb-1">
								<div class="flex items-center gap-2">
									<span class="text-base">{loc.icon || '🗄️'}</span>
									<span class="text-sm font-medium">{loc.name}</span>
									{#if loc.is_freezer}<span class="text-[10px] text-brand-400">❄️</span>{/if}
								</div>
								<span class="text-xs text-surface-500 tabular-nums">{loc.entry_count}</span>
							</div>
							<div class="h-2 bg-surface-200 dark:bg-surface-800 rounded-full overflow-hidden">
								<div class="h-full bg-brand-500 rounded-full transition-all duration-500" style="width:{(loc.entry_count / maxLocationEntries) * 100}%"></div>
							</div>
						</div>
					{/each}
				</div>
			</section>
		{/if}

		<!-- Top Consumed -->
		{#if topProducts.length > 0}
			<section class="mb-8">
				<h3 class="font-display font-semibold text-sm text-surface-500 uppercase tracking-wider mb-3 px-1">🔥 Top 10 Verbrauch</h3>
				<div class="card p-5 flex flex-col gap-2.5">
					{#each topProducts as product, i (product.id)}
						<div class="flex items-center gap-3">
							<span class="text-xs font-mono text-surface-400 w-5 text-right tabular-nums">{i + 1}.</span>
							<div class="flex-1 min-w-0">
								<div class="flex items-baseline justify-between gap-2 mb-1">
									<span class="text-sm font-medium truncate">{product.name}</span>
									<span class="text-xs text-surface-500 tabular-nums shrink-0">{fmt(product.total_consumed)}×</span>
								</div>
								<div class="h-1.5 bg-surface-200 dark:bg-surface-800 rounded-full overflow-hidden">
									<div class="h-full bg-gradient-to-r from-brand-500 to-brand-600 rounded-full transition-all duration-500" style="width:{(product.total_consumed / maxConsumed) * 100}%"></div>
								</div>
							</div>
						</div>
					{/each}
				</div>
			</section>
		{/if}

		<div class="text-center text-xs text-surface-400 font-mono mt-12 mb-4">
			{overview.category_count} Kategorien · {overview.location_count} Lagerorte
		</div>
	{/if}
</main>
