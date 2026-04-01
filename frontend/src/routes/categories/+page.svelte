<!--
  StoreStash — Categories Page
  Full CRUD for product categories.
-->
<script lang="ts">
	import Header from '$components/layout/Header.svelte';
	import EmptyState from '$components/ui/EmptyState.svelte';
	import Skeleton from '$components/ui/Skeleton.svelte';
	import ConnectionBanner from '$components/ui/ConnectionBanner.svelte';
	import { api } from '$api/client';
	import { categories, showToast } from '$stores';
	import { onMount } from 'svelte';
	import type { CategoryCreate } from '$types';

	let loading = true;
	let error = '';
	let showAddForm = false;
	let saving = false;
	let newCategory: CategoryCreate = { name: '', icon: '📦', color: '#a67652' };

	let editId: string | null = null;
	let editData: CategoryCreate = { name: '', icon: '', color: '' };
	let savingEdit = false;

	const defaultIcons = ['🥬', '🧀', '🥩', '🍞', '🥤', '🥫', '🧊', '🌶️', '🍿', '🧹', '🍫', '🧴', '📦'];
	const defaultColors = ['#4ade80', '#fbbf24', '#f87171', '#d4a574', '#60a5fa', '#fb923c', '#93c5fd', '#a78bfa', '#fcd34d', '#a8a29e'];

	async function loadData() {
		loading = true;
		error = '';
		try {
			$categories = await api.categories.list();
		} catch {
			error = 'Kategorien konnten nicht geladen werden';
		} finally {
			loading = false;
		}
	}

	onMount(loadData);

	async function addCategory() {
		if (!newCategory.name.trim()) return;
		saving = true;
		try {
			await api.categories.create(newCategory);
			$categories = await api.categories.list();
			showToast('Kategorie erstellt', 'success');
			showAddForm = false;
			newCategory = { name: '', icon: '📦', color: '#a67652' };
		} catch {
			showToast('Fehler beim Erstellen', 'error');
		} finally {
			saving = false;
		}
	}

	function startEdit(cat: any) {
		editId = cat.id;
		editData = { name: cat.name, icon: cat.icon ?? '', color: cat.color ?? '#a67652' };
	}

	async function saveEdit() {
		if (!editId || !editData.name.trim()) return;
		savingEdit = true;
		try {
			await api.categories.update(editId, editData);
			$categories = await api.categories.list();
			showToast('Gespeichert', 'success');
			editId = null;
		} catch {
			showToast('Fehler beim Speichern', 'error');
		} finally {
			savingEdit = false;
		}
	}

	async function deleteCategory(id: string) {
		if (!confirm('Kategorie wirklich löschen?')) return;
		try {
			await api.categories.delete(id);
			$categories = await api.categories.list();
			showToast('Gelöscht', 'success');
		} catch {
			showToast('Kategorie wird noch verwendet', 'error');
		}
	}
</script>

<svelte:head>
	<title>Kategorien — StoreStash</title>
</svelte:head>

<Header title="Kategorien" showBack={true} />

<ConnectionBanner {error} onRetry={loadData} />

<main class="page">
	{#if loading}
		<Skeleton variant="list" lines={5} />
	{:else if $categories.length === 0 && !showAddForm}
		<EmptyState
			icon="package"
			title="Keine Kategorien"
			description="Erstelle Kategorien, um Produkte zu organisieren."
		/>
	{:else}
		<div class="flex flex-col gap-2">
			{#each $categories as cat (cat.id)}
				{#if editId === cat.id}
					<!-- Inline edit -->
					<div class="card p-4 animate-scale-in">
						<div class="flex flex-wrap gap-1.5 mb-3">
							{#each defaultIcons as icon}
								<button
									on:click={() => (editData.icon = icon)}
									class="w-8 h-8 rounded-lg text-sm flex items-center justify-center transition-all
									       {editData.icon === icon ? 'bg-brand-100 dark:bg-brand-900/30 ring-2 ring-brand-500 scale-110' : 'bg-surface-100 dark:bg-surface-800'}"
								>{icon}</button>
							{/each}
						</div>
						<input bind:value={editData.name} placeholder="Name *" class="input mb-2" />
						<div class="flex gap-1.5 mb-3">
							{#each defaultColors as color}
								<button
									on:click={() => (editData.color = color)}
									class="w-7 h-7 rounded-full transition-transform {editData.color === color ? 'scale-125 ring-2 ring-offset-2 ring-surface-400' : ''}"
									style="background-color: {color}"
								></button>
							{/each}
						</div>
						<div class="flex gap-2">
							<button on:click={() => (editId = null)} class="btn-secondary btn-sm flex-1">Abbrechen</button>
							<button on:click={saveEdit} disabled={!editData.name.trim() || savingEdit} class="btn-primary btn-sm flex-1">
								{savingEdit ? 'Speichern…' : 'Speichern'}
							</button>
						</div>
					</div>
				{:else}
					<!-- Display mode -->
					<div class="card px-4 py-3.5 flex items-center gap-3.5">
						<div
							class="w-10 h-10 rounded-2xl flex items-center justify-center text-lg shrink-0"
							style="background-color: {cat.color ?? '#a67652'}22"
						>
							{cat.icon ?? '📦'}
						</div>
						<div class="flex-1 min-w-0">
							<p class="font-medium text-sm">{cat.name}</p>
							{#if cat.description}
								<p class="text-xs text-surface-500 truncate">{cat.description}</p>
							{/if}
						</div>
						<button on:click={() => startEdit(cat)} class="btn-icon btn-ghost" aria-label="Bearbeiten">
							<svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
								<path d="M12 20h9"/><path d="M16.5 3.5a2.12 2.12 0 0 1 3 3L7 19l-4 1 1-4Z"/>
							</svg>
						</button>
						<button on:click={() => deleteCategory(cat.id)} class="btn-icon btn-ghost text-surface-400 hover:text-accent-danger" aria-label="Löschen">
							<svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
								<path d="M3 6h18"/><path d="M19 6v14c0 1-1 2-2 2H7c-1 0-2-1-2-2V6"/><path d="M8 6V4c0-1 1-2 2-2h4c1 0 2 1 2 2v2"/>
							</svg>
						</button>
					</div>
				{/if}
			{/each}
		</div>
	{/if}

	<!-- FAB -->
	<button
		on:click={() => (showAddForm = !showAddForm)}
		class="fixed bottom-20 right-4 w-14 h-14 rounded-full bg-brand-600 text-white shadow-elevated flex items-center justify-center active:scale-95 transition-all z-40"
		aria-label="Kategorie hinzufügen"
	>
		<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"
			class="transition-transform duration-200 {showAddForm ? 'rotate-45' : ''}">
			<path d="M5 12h14"/><path d="M12 5v14"/>
		</svg>
	</button>

	<!-- Add category sheet -->
	{#if showAddForm}
		<div class="overlay" on:click={() => (showAddForm = false)} on:keydown={() => {}}></div>
		<div class="fixed bottom-0 left-0 right-0 z-50 animate-slide-up">
			<div class="bottom-sheet">
				<div class="w-10 h-1 bg-surface-200 dark:bg-surface-700 rounded-full mx-auto mb-5"></div>
				<h2 class="font-display font-semibold text-lg mb-4">Neue Kategorie</h2>
				<div class="flex flex-col gap-3">
					<div class="flex flex-wrap gap-1.5">
						{#each defaultIcons as icon}
							<button
								on:click={() => (newCategory.icon = icon)}
								class="w-9 h-9 rounded-xl text-base flex items-center justify-center transition-all
								       {newCategory.icon === icon ? 'bg-brand-100 dark:bg-brand-900/30 ring-2 ring-brand-500 scale-110' : 'bg-surface-100 dark:bg-surface-800'}"
							>{icon}</button>
						{/each}
					</div>
					<input bind:value={newCategory.name} placeholder="Kategoriename *" class="input" autofocus />
					<div class="flex gap-2 items-center">
						<span class="text-xs text-surface-500">Farbe:</span>
						{#each defaultColors as color}
							<button
								on:click={() => (newCategory.color = color)}
								class="w-7 h-7 rounded-full transition-transform {newCategory.color === color ? 'scale-125 ring-2 ring-offset-2 ring-surface-400' : ''}"
								style="background-color: {color}"
							></button>
						{/each}
					</div>
					<button on:click={addCategory} disabled={!newCategory.name.trim() || saving} class="btn-primary mt-2">
						{saving ? 'Wird erstellt…' : 'Kategorie erstellen'}
					</button>
				</div>
			</div>
		</div>
	{/if}
</main>
