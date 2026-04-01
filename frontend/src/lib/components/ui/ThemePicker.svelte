<!--
  StoreStash — ThemePicker
  Grid of theme swatches for color scheme selection.
-->
<script lang="ts">
	import { colorTheme, THEMES } from '$stores/themes';
</script>

<div class="grid grid-cols-3 gap-2">
	{#each THEMES as theme (theme.id)}
		{@const isActive = $colorTheme.id === theme.id}
		<button
			on:click={() => colorTheme.select(theme.id)}
			class="relative rounded-2xl p-3 text-center transition-all duration-150 active:scale-95
			       {isActive
				? 'ring-2 ring-brand-600 dark:ring-brand-400 bg-surface-100 dark:bg-surface-800'
				: 'bg-surface-50 dark:bg-surface-900 hover:bg-surface-100 dark:hover:bg-surface-800'}"
		>
			<!-- Color preview dots -->
			<div class="flex justify-center gap-1 mb-2">
				<div class="w-5 h-5 rounded-full border border-white/20" style="background-color: {theme.colors.brand600}"></div>
				<div class="w-5 h-5 rounded-full border border-white/20" style="background-color: {theme.colors.surface900}"></div>
				<div class="w-5 h-5 rounded-full border border-white/20" style="background-color: {theme.colors.surface200}"></div>
			</div>

			<span class="text-xs font-medium">{theme.emoji} {theme.name}</span>

			{#if isActive}
				<div class="absolute top-1.5 right-1.5 w-4 h-4 rounded-full bg-brand-600 dark:bg-brand-400 flex items-center justify-center">
					<svg xmlns="http://www.w3.org/2000/svg" width="10" height="10" viewBox="0 0 24 24" fill="none" stroke="white" stroke-width="3" stroke-linecap="round" stroke-linejoin="round">
						<path d="M20 6 9 17l-5-5"/>
					</svg>
				</div>
			{/if}
		</button>
	{/each}
</div>
