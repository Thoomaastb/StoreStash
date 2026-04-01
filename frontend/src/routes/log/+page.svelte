<!--
  StoreStash — Stock Log Page
  Audit trail of all stock changes.
-->
<script lang="ts">
	import Header from '$components/layout/Header.svelte';
	import Skeleton from '$components/ui/Skeleton.svelte';
	import EmptyState from '$components/ui/EmptyState.svelte';
	import { api } from '$api/client';
	import { showToast } from '$stores';
	import { onMount } from 'svelte';
	import type { StockLog } from '$types';

	let logs: StockLog[] = [];
	let loading = true;

	const actionLabels: Record<string, { label: string; emoji: string; color: string }> = {
		add:      { label: 'Hinzugefügt', emoji: '➕', color: 'text-accent-fresh' },
		consume:  { label: 'Verbraucht',  emoji: '✅', color: 'text-accent-info' },
		spoiled:  { label: 'Entsorgt',    emoji: '🗑️', color: 'text-accent-danger' },
		transfer: { label: 'Umgelagert',  emoji: '🔄', color: 'text-accent-warning' },
		adjust:   { label: 'Korrigiert',  emoji: '✏️', color: 'text-surface-500' },
	};

	onMount(async () => {
		try {
			logs = await api.stock.log(undefined, 100);
		} catch {
			showToast('Fehler beim Laden', 'error');
		} finally {
			loading = false;
		}
	});

	function formatDate(dateStr: string) {
		const d = new Date(dateStr);
		const today = new Date();
		const yesterday = new Date(today);
		yesterday.setDate(today.getDate() - 1);

		if (d.toDateString() === today.toDateString()) return 'Heute';
		if (d.toDateString() === yesterday.toDateString()) return 'Gestern';
		return d.toLocaleDateString('de-DE', { day: '2-digit', month: '2-digit' });
	}

	function formatTime(dateStr: string) {
		return new Date(dateStr).toLocaleTimeString('de-DE', { hour: '2-digit', minute: '2-digit' });
	}

	// Group logs by date
	$: groupedLogs = logs.reduce<Record<string, StockLog[]>>((acc, log) => {
		const key = formatDate(log.created_at);
		if (!acc[key]) acc[key] = [];
		acc[key].push(log);
		return acc;
	}, {});
</script>

<svelte:head>
	<title>Bestandsverlauf — StoreStash</title>
</svelte:head>

<Header title="Verlauf" showBack={true} />

<main class="page">
	{#if loading}
		<Skeleton variant="list" lines={8} />
	{:else if logs.length === 0}
		<EmptyState
			icon="layers"
			title="Keine Einträge"
			description="Hier erscheint der Verlauf aller Bestandsänderungen."
		/>
	{:else}
		{#each Object.entries(groupedLogs) as [date, entries] (date)}
			<div class="mb-4">
				<h3 class="font-display font-semibold text-xs text-surface-400 uppercase tracking-wider mb-2 px-1">
					{date}
				</h3>
				<div class="flex flex-col gap-1.5">
					{#each entries as log (log.id)}
						{@const action = actionLabels[log.action] ?? actionLabels.adjust}
						<div class="card px-4 py-2.5 flex items-center gap-3">
							<span class="text-lg shrink-0">{action.emoji}</span>
							<div class="flex-1 min-w-0">
								<p class="text-sm font-medium {action.color}">{action.label}</p>
								{#if log.note}
									<p class="text-xs text-surface-500 truncate">{log.note}</p>
								{/if}
							</div>
							<div class="text-right shrink-0">
								<p class="font-display font-semibold text-sm tabular-nums">
									{log.action === 'consume' || log.action === 'spoiled' ? '−' : '+'}{log.amount}
								</p>
								<p class="text-[10px] text-surface-400">{formatTime(log.created_at)}</p>
							</div>
						</div>
					{/each}
				</div>
			</div>
		{/each}
	{/if}
</main>
