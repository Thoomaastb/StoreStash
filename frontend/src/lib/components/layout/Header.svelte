<!--
  StoreStash — Header
  App header with title, version badge, settings gear, and theme toggle.
-->
<script lang="ts">
	import { theme } from '$stores';

	export let title: string = 'StoreStash';
	export let showBack: boolean = false;
	export let showVersion: boolean = false;

	const version = '0.12.0';
</script>

<header class="sticky top-0 z-30 bg-surface-50/80 dark:bg-surface-950/80 backdrop-blur-xl pt-safe">
	<div class="max-w-5xl mx-auto px-4 py-3 flex items-center gap-3">
		{#if showBack}
			<a
				href="/"
				class="btn-icon btn-ghost -ml-2"
				aria-label="Zurück"
			>
				<svg xmlns="http://www.w3.org/2000/svg" width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
					<path d="m15 18-6-6 6-6"/>
				</svg>
			</a>
		{/if}

		{#if !showBack}
			<!-- Logo uses transparent version for all themes -->
			<img src="/assets/logo-transparent.png" alt="StoreStash" class="w-8 h-8 rounded-lg" />
		{/if}

		<div class="flex-1 min-w-0">
			<h1 class="font-display font-semibold text-xl tracking-tight leading-none">
				{title}
			</h1>
			{#if showVersion}
				<span class="text-[10px] text-surface-400 font-mono leading-none">v{version}</span>
			{/if}
		</div>

		<a
			href="/stats"
			class="btn-icon btn-ghost"
			aria-label="Nerd Stats"
		>
			<svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
				<line x1="18" x2="18" y1="20" y2="10"/>
				<line x1="12" x2="12" y1="20" y2="4"/>
				<line x1="6" x2="6" y1="20" y2="14"/>
			</svg>
		</a>

		<a
			href="/settings"
			class="btn-icon btn-ghost"
			aria-label="Einstellungen"
		>
			<svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
				<path d="M12.22 2h-.44a2 2 0 0 0-2 2v.18a2 2 0 0 1-1 1.73l-.43.25a2 2 0 0 1-2 0l-.15-.08a2 2 0 0 0-2.73.73l-.22.38a2 2 0 0 0 .73 2.73l.15.1a2 2 0 0 1 1 1.72v.51a2 2 0 0 1-1 1.74l-.15.09a2 2 0 0 0-.73 2.73l.22.38a2 2 0 0 0 2.73.73l.15-.08a2 2 0 0 1 2 0l.43.25a2 2 0 0 1 1 1.73V20a2 2 0 0 0 2 2h.44a2 2 0 0 0 2-2v-.18a2 2 0 0 1 1-1.73l.43-.25a2 2 0 0 1 2 0l.15.08a2 2 0 0 0 2.73-.73l.22-.39a2 2 0 0 0-.73-2.73l-.15-.08a2 2 0 0 1-1-1.74v-.5a2 2 0 0 1 1-1.74l.15-.09a2 2 0 0 0 .73-2.73l-.22-.38a2 2 0 0 0-2.73-.73l-.15.08a2 2 0 0 1-2 0l-.43-.25a2 2 0 0 1-1-1.73V4a2 2 0 0 0-2-2z"/>
				<circle cx="12" cy="12" r="3"/>
			</svg>
		</a>

		<button
			on:click={theme.toggle}
			class="btn-icon btn-ghost"
			aria-label="Theme wechseln"
		>
			{#if $theme === 'dark'}
				<svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
					<circle cx="12" cy="12" r="4"/><path d="M12 2v2"/><path d="M12 20v2"/><path d="m4.93 4.93 1.41 1.41"/><path d="m17.66 17.66 1.41 1.41"/><path d="M2 12h2"/><path d="M20 12h2"/><path d="m6.34 17.66-1.41 1.41"/><path d="m19.07 4.93-1.41 1.41"/>
				</svg>
			{:else}
				<svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
					<path d="M12 3a6 6 0 0 0 9 9 9 9 0 1 1-9-9Z"/>
				</svg>
			{/if}
		</button>
	</div>
</header>
