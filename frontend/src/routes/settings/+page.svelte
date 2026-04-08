<!--
  StoreStash — Settings Page
  Theme selection, language, and management links.
-->
<script lang="ts">
	import Header from '$components/layout/Header.svelte';
	import ThemePicker from '$components/ui/ThemePicker.svelte';
	import Flag from '$components/ui/Flag.svelte';
	import { locale, LOCALES } from '$lib/i18n';
	import { t } from '$lib/i18n';
	import { deviceSession } from '$stores/device';

	function setLocale(id: string) {
		locale.set(id as 'de' | 'en');
		deviceSession.patch({ locale: id });
	}

	async function logout() {
		try {
			await fetch('/api/v1/auth/logout', { method: 'POST' });
		} catch { /* ignore */ }
		window.location.href = '/login';
	}
</script>

<svelte:head>
	<title>{$t('settings.title')} — StoreStash</title>
</svelte:head>

<Header title={$t('settings.title')} showBack={true} />

<main class="page">
	<!-- Theme -->
	<section class="mb-8">
		<h3 class="font-display font-semibold text-sm text-surface-500 uppercase tracking-wider mb-3 px-1">
			{$t('settings.theme')}
		</h3>
		<ThemePicker />
	</section>

	<!-- Language -->
	<section class="mb-8">
		<h3 class="font-display font-semibold text-sm text-surface-500 uppercase tracking-wider mb-3 px-1">
			{$t('settings.language')}
		</h3>
		<div class="flex gap-3">
			{#each LOCALES as loc (loc.id)}
				<button
					on:click={() => setLocale(loc.id)}
					class="card px-5 py-4 flex-1 flex flex-col items-center gap-3 active:scale-[0.97] transition-all
					       {$locale === loc.id ? 'ring-2 ring-brand-600 dark:ring-brand-400' : ''}"
				>
					<Flag locale={loc.id} size={48} />
					<span class="text-xs text-surface-400 font-light">{loc.name}</span>
				</button>
			{/each}
		</div>
	</section>

	<!-- Quantities -->
	<section class="mb-8">
		<h3 class="font-display font-semibold text-sm text-surface-500 uppercase tracking-wider mb-3 px-1">
			Mengen
		</h3>
		<div class="card px-4 py-3.5 flex items-center justify-between">
			<div>
				<p class="font-medium text-sm">Teilmengen erlauben</p>
				<p class="text-xs text-surface-500">0.1, 0.5, ... statt nur ganze Zahlen</p>
			</div>
			<button
				on:click={() => {
					const newVal = !$deviceSession.allowFractions;
					deviceSession.patch({ allowFractions: newVal });
				}}
				class="relative w-12 h-7 rounded-full transition-colors duration-200
				       {$deviceSession.allowFractions ? 'bg-brand-600' : 'bg-surface-600'}"
				role="switch"
				aria-checked={$deviceSession.allowFractions}
			>
				<span
					class="absolute top-0.5 left-0.5 w-6 h-6 bg-white rounded-full shadow transition-transform duration-200
					       {$deviceSession.allowFractions ? 'translate-x-5' : ''}"
				></span>
			</button>
		</div>
	</section>

	<!-- Management links -->
	<section class="mb-8">
		<h3 class="font-display font-semibold text-sm text-surface-500 uppercase tracking-wider mb-3 px-1">
			{$t('settings.manage')}
		</h3>
		<div class="flex flex-col gap-2">
			<a href="/categories" class="card px-4 py-3 flex items-center gap-3 active:scale-[0.98] transition-transform">
				<div class="w-9 h-9 rounded-xl bg-surface-100 dark:bg-surface-800 flex items-center justify-center shrink-0">
					<svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" class="text-surface-500">
						<rect width="7" height="7" x="3" y="3" rx="1"/><rect width="7" height="7" x="14" y="3" rx="1"/><rect width="7" height="7" x="14" y="14" rx="1"/><rect width="7" height="7" x="3" y="14" rx="1"/>
					</svg>
				</div>
				<div class="flex-1"><p class="font-medium text-sm">{$t('about.categories')}</p></div>
				<svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="text-surface-400"><path d="m9 18 6-6-6-6"/></svg>
			</a>

			<a href="/log" class="card px-4 py-3 flex items-center gap-3 active:scale-[0.98] transition-transform">
				<div class="w-9 h-9 rounded-xl bg-surface-100 dark:bg-surface-800 flex items-center justify-center shrink-0">
					<svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" class="text-surface-500">
						<path d="M12 8v4l3 3"/><circle cx="12" cy="12" r="10"/>
					</svg>
				</div>
				<div class="flex-1"><p class="font-medium text-sm">{$t('about.stockLog')}</p></div>
				<svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="text-surface-400"><path d="m9 18 6-6-6-6"/></svg>
			</a>

			<a href="/about" class="card px-4 py-3 flex items-center gap-3 active:scale-[0.98] transition-transform">
				<div class="w-9 h-9 rounded-xl bg-surface-100 dark:bg-surface-800 flex items-center justify-center shrink-0">
					<svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" class="text-surface-500">
						<circle cx="12" cy="12" r="10"/><path d="M12 16v-4"/><path d="M12 8h.01"/>
					</svg>
				</div>
				<div class="flex-1"><p class="font-medium text-sm">{$t('settings.about')}</p></div>
				<svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="text-surface-400"><path d="m9 18 6-6-6-6"/></svg>
			</a>

			<a href="https://github.com/Thoomaastb/StoreStash/issues/new?template=feature_request.md" target="_blank" rel="noopener noreferrer"
				class="card px-4 py-3 flex items-center gap-3 active:scale-[0.98] transition-transform">
				<div class="w-9 h-9 rounded-xl bg-accent-warning/10 flex items-center justify-center shrink-0">
					<svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" class="text-accent-warning">
						<path d="M12 2v4"/><path d="m15.5 7.5 2.8-2.8"/><path d="M20 12h4"/><path d="m15.5 16.5 2.8 2.8"/><path d="M12 20v4"/><path d="m4.9 19.1 2.8-2.8"/><path d="M4 12H0"/><path d="m4.9 4.9 2.8 2.8"/>
					</svg>
				</div>
				<div class="flex-1"><p class="font-medium text-sm">{$t('about.featureRequest')}</p></div>
				<svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="text-surface-400"><path d="m9 18 6-6-6-6"/></svg>
			</a>
		</div>
	</section>

	<!-- Logout -->
	<section class="mb-8">
		<button
			on:click={logout}
			class="w-full card px-4 py-3.5 flex items-center gap-3 text-accent-danger active:scale-[0.98] transition-transform"
		>
			<div class="w-9 h-9 rounded-xl bg-accent-danger/10 flex items-center justify-center shrink-0">
				<svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" class="text-accent-danger">
					<path d="M9 21H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h4"/><polyline points="16 17 21 12 16 7"/><line x1="21" x2="9" y1="12" y2="12"/>
				</svg>
			</div>
			<p class="font-medium text-sm">Abmelden</p>
		</button>
	</section>
</main>
