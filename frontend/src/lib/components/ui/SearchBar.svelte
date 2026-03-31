<!--
  StoreStash — SearchBar
  Full-width search input with clear button.
-->
<script lang="ts">
	import { searchQuery } from '$stores';

	let inputEl: HTMLInputElement;

	function clear() {
		$searchQuery = '';
		inputEl?.focus();
	}
</script>

<div class="relative">
	<svg
		xmlns="http://www.w3.org/2000/svg"
		width="18"
		height="18"
		viewBox="0 0 24 24"
		fill="none"
		stroke="currentColor"
		stroke-width="2"
		stroke-linecap="round"
		stroke-linejoin="round"
		class="absolute left-3.5 top-1/2 -translate-y-1/2 text-surface-400 pointer-events-none"
	>
		<circle cx="11" cy="11" r="8"/><path d="m21 21-4.3-4.3"/>
	</svg>

	<input
		bind:this={inputEl}
		bind:value={$searchQuery}
		type="search"
		placeholder="Suchen…"
		class="input pl-10 pr-10"
		autocomplete="off"
	/>

	{#if $searchQuery}
		<button
			on:click={clear}
			class="absolute right-2 top-1/2 -translate-y-1/2 btn-icon btn-ghost w-8 min-h-[32px]"
			aria-label="Suche leeren"
		>
			<svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
				<path d="M18 6 6 18"/><path d="m6 6 12 12"/>
			</svg>
		</button>
	{/if}
</div>
