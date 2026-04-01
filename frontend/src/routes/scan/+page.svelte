<!--
  StoreStash — Barcode Scan Page
  Scan → Open Food Facts lookup → create product / add stock.
-->
<script lang="ts">
	import { goto } from '$app/navigation';
	import Header from '$components/layout/Header.svelte';
	import BarcodeScanner from '$components/ui/BarcodeScanner.svelte';
	import { api } from '$api/client';
	import { locations, categories, showToast } from '$stores';
	import { onMount } from 'svelte';
	import type { Product } from '$types';

	type ScanState = 'scanning' | 'loading' | 'found-new' | 'found-existing' | 'not-found' | 'error';

	let state: ScanState = 'scanning';
	let scannerActive = true;
	let barcode = '';
	let offData: any = null;
	let existingProduct: Product | null = null;

	// New product form
	let newName = '';
	let newCategoryId = '';
	let newUnit = 'Stück';

	// Add stock form
	let stockLocationId = '';
	let stockAmount = 1;

	let saving = false;

	onMount(async () => {
		try {
			const [locs, cats] = await Promise.all([
				api.locations.list(),
				api.categories.list(),
			]);
			$locations = locs;
			$categories = cats;
			if (locs.length > 0) stockLocationId = locs[0].id;
		} catch { /* ignore, non-critical */ }
	});

	async function handleScan(e: CustomEvent<string>) {
		barcode = e.detail;
		scannerActive = false;
		state = 'loading';

		// First: check if product with this barcode already exists
		try {
			const res = await api.products.list({ search: barcode });
			const match = res.items.find(p => p.barcode === barcode);
			if (match) {
				existingProduct = await api.products.get(match.id);
				state = 'found-existing';
				return;
			}
		} catch { /* continue to OFF lookup */ }

		// Second: look up in Open Food Facts
		try {
			offData = await api.barcode.lookup(barcode);
			newName = offData.name || '';
			state = 'found-new';
		} catch (err: any) {
			if (err.status === 404) {
				state = 'not-found';
				newName = '';
			} else {
				state = 'error';
			}
		}
	}

	function rescan() {
		state = 'scanning';
		scannerActive = true;
		barcode = '';
		offData = null;
		existingProduct = null;
		newName = '';
		saving = false;
	}

	// Manual barcode entry
	let manualCode = '';
	function submitManual() {
		if (manualCode.trim().length >= 8) {
			handleScan(new CustomEvent('scan', { detail: manualCode.trim() }) as any);
		}
	}

	async function createAndAdd() {
		if (!newName.trim() || !stockLocationId) return;
		saving = true;
		try {
			// Create product
			const payload: Record<string, any> = {
				name: newName.trim(),
				barcode: barcode,
				default_quantity_unit: newUnit || 'Stück',
			};
			if (newCategoryId) payload.category_id = newCategoryId;

			const product = await api.products.create(payload as any);

			// Add stock
			await api.stock.add({
				product_id: product.id,
				location_id: stockLocationId,
				amount: stockAmount,
			});

			showToast(`${product.name} erstellt + ${stockAmount}× eingelagert`, 'success');
			goto(`/products/${product.id}`);
		} catch {
			showToast('Fehler beim Erstellen', 'error');
		} finally {
			saving = false;
		}
	}

	async function addStockToExisting() {
		if (!existingProduct || !stockLocationId) return;
		saving = true;
		try {
			await api.stock.add({
				product_id: existingProduct.id,
				location_id: stockLocationId,
				amount: stockAmount,
			});
			showToast(`${stockAmount}× ${existingProduct.name} eingelagert`, 'success');
			goto(`/products/${existingProduct.id}`);
		} catch {
			showToast('Fehler beim Einlagern', 'error');
		} finally {
			saving = false;
		}
	}
</script>

<svelte:head>
	<title>Scannen — StoreStash</title>
</svelte:head>

<Header title="Barcode Scannen" showBack={true} />

<main class="page">
	<!-- Scanner -->
	{#if state === 'scanning'}
		<div class="mb-4 animate-fade-in">
			<BarcodeScanner active={scannerActive} on:scan={handleScan} />
		</div>

		<!-- Manual entry -->
		<div class="card p-4">
			<p class="text-xs text-surface-500 mb-2">Oder Barcode manuell eingeben:</p>
			<div class="flex gap-2">
				<input
					bind:value={manualCode}
					placeholder="EAN-13 eingeben…"
					class="input flex-1"
					type="text"
					inputmode="numeric"
					pattern="[0-9]*"
					on:keydown={(e) => e.key === 'Enter' && submitManual()}
				/>
				<button
					on:click={submitManual}
					disabled={manualCode.trim().length < 8}
					class="btn-primary btn-sm"
				>Suchen</button>
			</div>
		</div>
	{/if}

	<!-- Loading -->
	{#if state === 'loading'}
		<div class="flex flex-col items-center justify-center py-12 animate-fade-in">
			<div class="w-10 h-10 border-2 border-brand-600 border-t-transparent rounded-full animate-spin mb-4"></div>
			<p class="text-sm text-surface-500">Suche nach <span class="font-mono">{barcode}</span>…</p>
		</div>
	{/if}

	<!-- Found: existing product -->
	{#if state === 'found-existing' && existingProduct}
		<div class="animate-slide-up">
			<div class="card p-4 mb-4">
				<div class="flex items-center gap-2 mb-3">
					<span class="badge bg-accent-fresh/15 text-green-700 dark:text-green-400">Bereits vorhanden</span>
					<span class="text-xs text-surface-400 font-mono">{barcode}</span>
				</div>
				<h3 class="font-display font-semibold text-lg">{existingProduct.name}</h3>
				{#if existingProduct.category}
					<p class="text-sm text-surface-500">{existingProduct.category.icon ?? ''} {existingProduct.category.name}</p>
				{/if}
			</div>

			<!-- Quick add stock -->
			<div class="card p-4">
				<h4 class="font-medium text-sm mb-3">Bestand hinzufügen</h4>
				<div class="flex flex-col gap-3">
					<select bind:value={stockLocationId} class="input">
						{#each $locations as loc (loc.id)}
							<option value={loc.id}>{loc.icon ?? '📍'} {loc.name}</option>
						{/each}
					</select>
					<div class="flex gap-3 items-end">
						<div class="flex-1">
							<label class="text-xs text-surface-500 mb-1 block px-1">Menge</label>
							<input bind:value={stockAmount} type="number" min="1" step="1" class="input" />
						</div>
						<button
							on:click={addStockToExisting}
							disabled={saving}
							class="btn-primary flex-1"
						>
							{saving ? 'Einlagern…' : `${stockAmount}× einlagern`}
						</button>
					</div>
				</div>
			</div>

			<button on:click={rescan} class="btn-secondary w-full mt-3">Erneut scannen</button>
		</div>
	{/if}

	<!-- Found: new product from OFF -->
	{#if state === 'found-new'}
		<div class="animate-slide-up">
			<div class="card p-4 mb-4">
				<div class="flex items-center gap-2 mb-3">
					<span class="badge bg-accent-info/15 text-blue-700 dark:text-blue-400">Neues Produkt</span>
					<span class="text-xs text-surface-400 font-mono">{barcode}</span>
				</div>

				{#if offData?.image_url}
					<img
						src={offData.image_url}
						alt={offData.name}
						class="w-20 h-20 object-cover rounded-xl mb-3"
						on:error={(e) => { e.currentTarget.style.display = 'none'; }}
					/>
				{/if}

				{#if offData?.nutriscore}
					<span class="badge bg-surface-100 dark:bg-surface-800 text-xs mb-2">
						Nutri-Score: {offData.nutriscore.toUpperCase()}
					</span>
				{/if}
			</div>

			<div class="card p-4 mb-4">
				<h4 class="font-medium text-sm mb-3">Produkt erstellen & einlagern</h4>
				<div class="flex flex-col gap-3">
					<input bind:value={newName} placeholder="Produktname *" class="input" />

					<select bind:value={newCategoryId} class="input">
						<option value="">Kategorie (optional)</option>
						{#each $categories as cat (cat.id)}
							<option value={cat.id}>{cat.icon ?? ''} {cat.name}</option>
						{/each}
					</select>

					<div class="grid grid-cols-2 gap-3">
						<div>
							<label class="text-xs text-surface-500 mb-1 block px-1">Einheit</label>
							<input bind:value={newUnit} class="input" />
						</div>
						<div>
							<label class="text-xs text-surface-500 mb-1 block px-1">Menge</label>
							<input bind:value={stockAmount} type="number" min="1" step="1" class="input" />
						</div>
					</div>

					<select bind:value={stockLocationId} class="input">
						<option value="" disabled>Lagerort wählen *</option>
						{#each $locations as loc (loc.id)}
							<option value={loc.id}>{loc.icon ?? '📍'} {loc.name}</option>
						{/each}
					</select>

					<button
						on:click={createAndAdd}
						disabled={!newName.trim() || !stockLocationId || saving}
						class="btn-primary mt-1"
					>
						{saving ? 'Wird erstellt…' : 'Erstellen & einlagern'}
					</button>
				</div>
			</div>

			<button on:click={rescan} class="btn-secondary w-full">Erneut scannen</button>
		</div>
	{/if}

	<!-- Not found in OFF -->
	{#if state === 'not-found'}
		<div class="animate-slide-up">
			<div class="card p-4 mb-4 text-center">
				<span class="text-3xl mb-2 block">🔍</span>
				<p class="font-medium text-sm mb-1">Nicht in Open Food Facts gefunden</p>
				<p class="text-xs text-surface-500 font-mono">{barcode}</p>
			</div>

			<div class="card p-4 mb-4">
				<h4 class="font-medium text-sm mb-3">Manuell erstellen</h4>
				<div class="flex flex-col gap-3">
					<input bind:value={newName} placeholder="Produktname *" class="input" autofocus />

					<select bind:value={newCategoryId} class="input">
						<option value="">Kategorie (optional)</option>
						{#each $categories as cat (cat.id)}
							<option value={cat.id}>{cat.icon ?? ''} {cat.name}</option>
						{/each}
					</select>

					<div class="grid grid-cols-2 gap-3">
						<input bind:value={newUnit} placeholder="Einheit" class="input" />
						<input bind:value={stockAmount} type="number" min="1" step="1" placeholder="Menge" class="input" />
					</div>

					<select bind:value={stockLocationId} class="input">
						<option value="" disabled>Lagerort wählen *</option>
						{#each $locations as loc (loc.id)}
							<option value={loc.id}>{loc.icon ?? '📍'} {loc.name}</option>
						{/each}
					</select>

					<button
						on:click={createAndAdd}
						disabled={!newName.trim() || !stockLocationId || saving}
						class="btn-primary mt-1"
					>
						{saving ? 'Wird erstellt…' : 'Erstellen & einlagern'}
					</button>
				</div>
			</div>

			<button on:click={rescan} class="btn-secondary w-full">Erneut scannen</button>
		</div>
	{/if}

	<!-- Error -->
	{#if state === 'error'}
		<div class="card p-4 text-center animate-fade-in">
			<span class="text-3xl mb-2 block">⚠️</span>
			<p class="font-medium text-sm mb-1">Verbindungsfehler</p>
			<p class="text-xs text-surface-500 mb-4">Open Food Facts konnte nicht erreicht werden.</p>
			<div class="flex gap-2">
				<button on:click={rescan} class="btn-secondary flex-1">Erneut scannen</button>
			</div>
		</div>
	{/if}
</main>
