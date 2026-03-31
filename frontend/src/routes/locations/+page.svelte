<!--
  StoreStash — Locations Page
  Manage storage locations.
-->
<script lang="ts">
	import Header from '$components/layout/Header.svelte';
	import EmptyState from '$components/ui/EmptyState.svelte';
	import { api } from '$api/client';
	import { locations, showToast } from '$stores';
	import { onMount } from 'svelte';
	import type { LocationCreate } from '$types';

	let loading = true;
	let showAddForm = false;
	let newLocation: LocationCreate = { name: '', is_freezer: false };
	let saving = false;

	const defaultIcons = ['🏠', '❄️', '🧊', '🗄️', '📦', '🍷', '🏪', '🚗'];

	onMount(async () => {
		try {
			$locations = await api.locations.list();
		} catch {
			showToast('Fehler beim Laden', 'error');
		} finally {
			loading = false;
		}
	});

	async function addLocation() {
		if (!newLocation.name.trim()) return;
		saving = true;
		try {
			await api.locations.create(newLocation);
			$locations = await api.locations.list();
			showToast('Lagerort erstellt', 'success');
			showAddForm = false;
			newLocation = { name: '', is_freezer: false };
		} catch {
			showToast('Fehler beim Erstellen', 'error');
		} finally {
			saving = false;
		}
	}

	async function deleteLocation(id: string) {
		try {
			await api.locations.delete(id);
			$locations = await api.locations.list();
			showToast('Lagerort gelöscht', 'success');
		} catch {
			showToast('Lagerort wird noch verwendet', 'error');
		}
	}
</script>

<svelte:head>
	<title>Lagerorte — StoreStash</title>
</svelte:head>

<Header title="Lagerorte" />

<main class="page">
	{#if loading}
		<div class="flex items-center justify-center py-20">
			<div class="w-8 h-8 border-2 border-brand-500 border-t-transparent rounded-full animate-spin"></div>
		</div>
	{:else if $locations.length === 0 && !showAddForm}
		<EmptyState
			icon="map-pin"
			title="Keine Lagerorte"
			description="Erstelle Lagerorte wie Kühlschrank, Speisekammer oder Keller."
		/>
	{:else}
		<div class="flex flex-col gap-2">
			{#each $locations as loc (loc.id)}
				<div class="card px-4 py-3.5 flex items-center gap-3.5">
					<div class="w-10 h-10 rounded-2xl bg-surface-100 dark:bg-surface-800 flex items-center justify-center text-lg shrink-0">
						{loc.icon ?? '📍'}
					</div>
					<div class="flex-1 min-w-0">
						<p class="font-medium text-sm">{loc.name}</p>
						{#if loc.description}
							<p class="text-xs text-surface-500 truncate">{loc.description}</p>
						{/if}
						{#if loc.is_freezer}
							<span class="badge bg-blue-100 dark:bg-blue-900/30 text-blue-600 dark:text-blue-400 mt-1">
								Tiefkühlung
							</span>
						{/if}
					</div>
					<button
						on:click={() => deleteLocation(loc.id)}
						class="btn-icon btn-ghost text-surface-400 hover:text-accent-danger"
						aria-label="Löschen"
					>
						<svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
							<path d="M3 6h18"/><path d="M19 6v14c0 1-1 2-2 2H7c-1 0-2-1-2-2V6"/><path d="M8 6V4c0-1 1-2 2-2h4c1 0 2 1 2 2v2"/>
						</svg>
					</button>
				</div>
			{/each}
		</div>
	{/if}

	<!-- FAB -->
	<button
		on:click={() => (showAddForm = !showAddForm)}
		class="fixed bottom-20 right-4 w-14 h-14 rounded-full bg-brand-600 text-white 
		       shadow-elevated flex items-center justify-center
		       active:scale-95 transition-all duration-150 z-40
		       hover:bg-brand-700 dark:bg-brand-500 dark:hover:bg-brand-600"
		aria-label="Lagerort hinzufügen"
	>
		<svg
			xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24"
			fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"
			class="transition-transform duration-200 {showAddForm ? 'rotate-45' : ''}"
		>
			<path d="M5 12h14"/><path d="M12 5v14"/>
		</svg>
	</button>

	<!-- Add location sheet -->
	{#if showAddForm}
		<div class="overlay" on:click={() => (showAddForm = false)} on:keydown={() => {}}></div>
		<div class="fixed bottom-0 left-0 right-0 z-50 animate-slide-up">
			<div class="bg-white dark:bg-surface-900 rounded-t-3xl shadow-elevated p-6 pb-safe max-w-2xl mx-auto">
				<div class="w-10 h-1 bg-surface-200 dark:bg-surface-700 rounded-full mx-auto mb-5"></div>
				<h2 class="font-display font-semibold text-lg mb-4">Neuer Lagerort</h2>

				<div class="flex flex-col gap-3">
					<!-- Icon picker -->
					<div class="flex gap-2 flex-wrap">
						{#each defaultIcons as icon}
							<button
								on:click={() => (newLocation.icon = icon)}
								class="w-10 h-10 rounded-xl text-lg flex items-center justify-center transition-all
								       {newLocation.icon === icon
									? 'bg-brand-100 dark:bg-brand-900/30 ring-2 ring-brand-500 scale-110'
									: 'bg-surface-100 dark:bg-surface-800 hover:bg-surface-200'}"
							>
								{icon}
							</button>
						{/each}
					</div>

					<input bind:value={newLocation.name} placeholder="Name *" class="input" autofocus />
					<input bind:value={newLocation.description} placeholder="Beschreibung (optional)" class="input" />

					<label class="flex items-center gap-3 px-1">
						<input bind:checked={newLocation.is_freezer} type="checkbox" class="w-5 h-5 rounded accent-brand-600" />
						<span class="text-sm">Ist Tiefkühlung</span>
					</label>

					<button
						on:click={addLocation}
						disabled={!newLocation.name.trim() || saving}
						class="btn-primary mt-2"
					>
						{saving ? 'Wird erstellt…' : 'Lagerort erstellen'}
					</button>
				</div>
			</div>
		</div>
	{/if}
</main>
