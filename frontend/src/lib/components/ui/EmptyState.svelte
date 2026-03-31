<!--
  StoreStash — EmptyState
  Shown when a list has no items.
-->
<script lang="ts">
	export let icon: string = 'package';
	export let title: string = 'Noch nichts hier';
	export let description: string = '';
	export let actionLabel: string = '';
	export let actionHref: string = '';

	const icons: Record<string, string> = {
		package: '<path d="m7.5 4.27 9 5.15"/><path d="M21 8a2 2 0 0 0-1-1.73l-7-4a2 2 0 0 0-2 0l-7 4A2 2 0 0 0 3 8v8a2 2 0 0 0 1 1.73l7 4a2 2 0 0 0 2 0l7-4A2 2 0 0 0 21 16Z"/><path d="m3.3 7 8.7 5 8.7-5"/><path d="M12 22V12"/>',
		layers: '<path d="m12.83 2.18a2 2 0 0 0-1.66 0L2.6 6.08a1 1 0 0 0 0 1.83l8.58 3.91a2 2 0 0 0 1.66 0l8.58-3.9a1 1 0 0 0 0-1.83Z"/><path d="m22.54 12.43-1.96-.89-8.58 3.9a2 2 0 0 1-1.65 0l-8.58-3.89-1.96.87a1 1 0 0 0 0 1.83l8.58 3.9a2 2 0 0 0 1.66 0l8.58-3.9a1 1 0 0 0 0-1.83Z"/>',
		'map-pin': '<path d="M20 10c0 4.993-5.539 10.193-7.399 11.799a1 1 0 0 1-1.202 0C9.539 20.193 4 14.993 4 10a8 8 0 0 1 16 0"/><circle cx="12" cy="10" r="3"/>',
		search: '<circle cx="11" cy="11" r="8"/><path d="m21 21-4.3-4.3"/>',
	};
</script>

<div class="flex flex-col items-center justify-center py-16 px-4 text-center animate-fade-in">
	<div class="w-16 h-16 rounded-3xl bg-surface-100 dark:bg-surface-800 flex items-center justify-center mb-4">
		<svg
			xmlns="http://www.w3.org/2000/svg"
			width="28"
			height="28"
			viewBox="0 0 24 24"
			fill="none"
			stroke="currentColor"
			stroke-width="1.5"
			stroke-linecap="round"
			stroke-linejoin="round"
			class="text-surface-400"
		>
			{@html icons[icon] ?? icons.package}
		</svg>
	</div>

	<p class="font-display font-semibold text-surface-700 dark:text-surface-300">{title}</p>

	{#if description}
		<p class="text-sm text-surface-500 mt-1 max-w-xs">{description}</p>
	{/if}

	{#if actionLabel && actionHref}
		<a href={actionHref} class="btn-primary btn-sm mt-4">
			{actionLabel}
		</a>
	{/if}
</div>
