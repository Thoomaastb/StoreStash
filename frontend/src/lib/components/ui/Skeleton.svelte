<!--
  StoreStash — Skeleton
  Animated loading placeholder for cards and lists.
-->
<script lang="ts">
	export let lines: number = 3;
	export let variant: 'card' | 'stat' | 'list' = 'card';
</script>

{#if variant === 'stat'}
	<div class="card p-4 text-center animate-pulse">
		<div class="h-8 w-12 bg-surface-200 dark:bg-surface-700 rounded-lg mx-auto mb-2"></div>
		<div class="h-3 w-16 bg-surface-200 dark:bg-surface-700 rounded mx-auto"></div>
	</div>
{:else if variant === 'list'}
	{#each Array(lines) as _, i}
		<div class="card px-4 py-3.5 flex items-center gap-3.5 animate-pulse" style="animation-delay: {i * 80}ms">
			<div class="w-10 h-10 rounded-2xl bg-surface-200 dark:bg-surface-700 shrink-0"></div>
			<div class="flex-1 space-y-2">
				<div class="h-4 bg-surface-200 dark:bg-surface-700 rounded w-3/4"></div>
				<div class="h-3 bg-surface-200 dark:bg-surface-700 rounded w-1/2"></div>
			</div>
			<div class="h-6 w-8 bg-surface-200 dark:bg-surface-700 rounded shrink-0"></div>
		</div>
	{/each}
{:else}
	<div class="card p-4 animate-pulse">
		{#each Array(lines) as _, i}
			<div
				class="h-4 bg-surface-200 dark:bg-surface-700 rounded mb-3 last:mb-0"
				style="width: {90 - i * 15}%; animation-delay: {i * 60}ms"
			></div>
		{/each}
	</div>
{/if}
