<!--
  StoreStash — ThemePicker
  Preset themes + custom theme with 5 color choices.
-->
<script lang="ts">
	import { colorTheme, THEMES, CUSTOM_COLORS } from '$stores/themes';

	let showCustom = false;
	let selectedCustomColor = '';

	$: isCustom = $colorTheme.id.startsWith('custom-');
	$: if (isCustom) {
		selectedCustomColor = $colorTheme.id.replace('custom-', '');
		showCustom = true;
	}
</script>

<!-- Preset themes -->
<div class="grid grid-cols-3 gap-2 mb-3">
	{#each THEMES as theme (theme.id)}
		{@const isActive = $colorTheme.id === theme.id}
		<button
			on:click={() => { colorTheme.select(theme.id); showCustom = false; }}
			class="relative rounded-2xl p-3 text-center transition-all duration-150 active:scale-95
			       {isActive
				? 'ring-2 ring-brand-600 dark:ring-brand-400 bg-surface-100 dark:bg-surface-800'
				: 'bg-surface-50 dark:bg-surface-900 hover:bg-surface-100 dark:hover:bg-surface-800'}"
		>
			<div class="flex justify-center gap-1 mb-1.5">
				<div class="w-4 h-4 rounded-full" style="background-color: {theme.brand['600']}"></div>
				<div class="w-4 h-4 rounded-full" style="background-color: {theme.surface['900']}"></div>
				<div class="w-4 h-4 rounded-full" style="background-color: {theme.surface['200']}"></div>
			</div>
			<span class="text-[11px] font-medium">{theme.emoji} {theme.name}</span>
			{#if isActive}
				<div class="absolute top-1 right-1 w-3.5 h-3.5 rounded-full bg-brand-600 flex items-center justify-center">
					<svg xmlns="http://www.w3.org/2000/svg" width="8" height="8" viewBox="0 0 24 24" fill="none" stroke="white" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M20 6 9 17l-5-5"/></svg>
				</div>
			{/if}
		</button>
	{/each}

	<!-- Custom theme button -->
	<button
		on:click={() => (showCustom = !showCustom)}
		class="relative rounded-2xl p-3 text-center transition-all duration-150 active:scale-95
		       {isCustom
			? 'ring-2 ring-brand-600 dark:ring-brand-400 bg-surface-100 dark:bg-surface-800'
			: 'bg-surface-50 dark:bg-surface-900 hover:bg-surface-100 dark:hover:bg-surface-800'}"
	>
		<div class="flex justify-center gap-0.5 mb-1.5">
			{#each CUSTOM_COLORS as color}
				<div class="w-3 h-3 rounded-full" style="background-color: {color.hex}"></div>
			{/each}
		</div>
		<span class="text-[11px] font-medium">🎨 Custom</span>
		{#if isCustom}
			<div class="absolute top-1 right-1 w-3.5 h-3.5 rounded-full bg-brand-600 flex items-center justify-center">
				<svg xmlns="http://www.w3.org/2000/svg" width="8" height="8" viewBox="0 0 24 24" fill="none" stroke="white" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M20 6 9 17l-5-5"/></svg>
			</div>
		{/if}
	</button>
</div>

<!-- Custom color picker (expandable) -->
{#if showCustom}
	<div class="animate-slide-down">
		<p class="text-xs text-surface-500 mb-2 px-1">Wähle deine Primärfarbe:</p>
		<div class="flex gap-2 justify-center">
			{#each CUSTOM_COLORS as color (color.id)}
				{@const isActive = selectedCustomColor === color.id}
				<button
					on:click={() => { colorTheme.selectCustom(color.id); selectedCustomColor = color.id; }}
					class="flex flex-col items-center gap-1.5 p-2 rounded-xl transition-all duration-150 active:scale-95
					       {isActive ? 'ring-2 ring-offset-2 ring-offset-surface-50 dark:ring-offset-surface-900' : ''}"
					style={isActive ? `ring-color: ${color.hex}` : ''}
				>
					<div
						class="w-10 h-10 rounded-xl transition-transform {isActive ? 'scale-110' : ''}"
						style="background-color: {color.hex}"
					></div>
					<span class="text-[10px] font-medium text-surface-500">{color.name}</span>
				</button>
			{/each}
		</div>
	</div>
{/if}
