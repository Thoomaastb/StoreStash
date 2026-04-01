<!--
  StoreStash — About Page
  Version info, inline changelog, theme picker, copyright, licenses.
-->
<script lang="ts">
	import Header from '$components/layout/Header.svelte';
	import ThemePicker from '$components/ui/ThemePicker.svelte';
	import ChangelogTimeline from '$components/ui/ChangelogTimeline.svelte';

	const version = '0.7.3-dev';
	const year = new Date().getFullYear();

	const techStack = [
		{ name: 'SvelteKit', url: 'https://kit.svelte.dev/', license: 'MIT' },
		{ name: 'FastAPI', url: 'https://fastapi.tiangolo.com/', license: 'MIT' },
		{ name: 'PostgreSQL', url: 'https://www.postgresql.org/', license: 'PostgreSQL' },
		{ name: 'Tailwind CSS', url: 'https://tailwindcss.com/', license: 'MIT' },
		{ name: 'SQLAlchemy', url: 'https://www.sqlalchemy.org/', license: 'MIT' },
		{ name: 'Lucide Icons', url: 'https://lucide.dev/', license: 'ISC' },
	];
</script>

<svelte:head>
	<title>Über StoreStash</title>
</svelte:head>

<Header title="Über" showBack={true} />

<main class="page">
	<!-- App Identity -->
	<div class="flex flex-col items-center text-center mb-8 pt-4 animate-fade-in">
		<img src="/assets/logo-white-bg.png" alt="StoreStash Logo" class="w-24 h-24 rounded-3xl shadow-soft mb-4 dark:hidden" />
		<img src="/assets/logo-black-bg.png" alt="StoreStash Logo" class="w-24 h-24 rounded-3xl shadow-soft mb-4 hidden dark:block" />
		<h2 class="font-display font-bold text-2xl tracking-tight">StoreStash</h2>
		<p class="text-sm text-surface-500 mt-1">
			Moderne Inventarverwaltung — selbst gehostet
		</p>
		<span class="badge bg-brand-100 dark:bg-brand-900/30 text-brand-700 dark:text-brand-300 mt-3 font-mono text-xs">
			v{version}
		</span>
	</div>

	<!-- Theme Picker -->
	<section class="mb-8">
		<h3 class="font-display font-semibold text-sm text-surface-500 uppercase tracking-wider mb-3 px-1">
			Farbthema
		</h3>
		<ThemePicker />
	</section>

	<!-- Changelog Timeline -->
	<section class="mb-8">
		<h3 class="font-display font-semibold text-sm text-surface-500 uppercase tracking-wider mb-3 px-1">
			Changelog
		</h3>
		<div class="card p-4 max-h-[400px] overflow-y-auto">
			<ChangelogTimeline />
		</div>
	</section>

	<!-- Quick Links -->
	<section class="mb-8">
		<h3 class="font-display font-semibold text-sm text-surface-500 uppercase tracking-wider mb-3 px-1">
			Links
		</h3>
		<div class="flex flex-col gap-2">
			<a href="https://github.com/Thoomaastb/StoreStash" target="_blank" rel="noopener noreferrer"
				class="card px-4 py-3 flex items-center gap-3 active:scale-[0.98] transition-transform">
				<div class="w-9 h-9 rounded-xl bg-surface-100 dark:bg-surface-800 flex items-center justify-center shrink-0">
					<svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="currentColor" class="text-surface-600 dark:text-surface-400">
						<path d="M12 0c-6.626 0-12 5.373-12 12 0 5.302 3.438 9.8 8.207 11.387.599.111.793-.261.793-.577v-2.234c-3.338.726-4.033-1.416-4.033-1.416-.546-1.387-1.333-1.756-1.333-1.756-1.089-.745.083-.729.083-.729 1.205.084 1.839 1.237 1.839 1.237 1.07 1.834 2.807 1.304 3.492.997.107-.775.418-1.305.762-1.604-2.665-.305-5.467-1.334-5.467-5.931 0-1.311.469-2.381 1.236-3.221-.124-.303-.535-1.524.117-3.176 0 0 1.008-.322 3.301 1.23.957-.266 1.983-.399 3.003-.404 1.02.005 2.047.138 3.006.404 2.291-1.552 3.297-1.23 3.297-1.23.653 1.653.242 2.874.118 3.176.77.84 1.235 1.911 1.235 3.221 0 4.609-2.807 5.624-5.479 5.921.43.372.823 1.102.823 2.222v3.293c0 .319.192.694.801.576 4.765-1.589 8.199-6.086 8.199-11.386 0-6.627-5.373-12-12-12z"/>
					</svg>
				</div>
				<div class="flex-1"><p class="font-medium text-sm">GitHub Repository</p></div>
				<svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="text-surface-400"><path d="m9 18 6-6-6-6"/></svg>
			</a>

			<a href="https://github.com/Thoomaastb/StoreStash/blob/main/docs/ROADMAP.md" target="_blank" rel="noopener noreferrer"
				class="card px-4 py-3 flex items-center gap-3 active:scale-[0.98] transition-transform">
				<div class="w-9 h-9 rounded-xl bg-accent-fresh/10 flex items-center justify-center shrink-0">
					<svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" class="text-accent-fresh">
						<path d="M22 11.08V12a10 10 0 1 1-5.93-9.14"/><path d="m9 11 3 3L22 4"/>
					</svg>
				</div>
				<div class="flex-1"><p class="font-medium text-sm">Roadmap</p></div>
				<svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="text-surface-400"><path d="m9 18 6-6-6-6"/></svg>
			</a>

			<a href="https://github.com/Thoomaastb/StoreStash/issues/new?template=feature_request.md" target="_blank" rel="noopener noreferrer"
				class="card px-4 py-3 flex items-center gap-3 active:scale-[0.98] transition-transform">
				<div class="w-9 h-9 rounded-xl bg-accent-warning/10 flex items-center justify-center shrink-0">
					<svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" class="text-accent-warning">
						<path d="M12 2v4"/><path d="m15.5 7.5 2.8-2.8"/><path d="M20 12h4"/><path d="m15.5 16.5 2.8 2.8"/><path d="M12 20v4"/><path d="m4.9 19.1 2.8-2.8"/><path d="M4 12H0"/><path d="m4.9 4.9 2.8 2.8"/>
					</svg>
				</div>
				<div class="flex-1"><p class="font-medium text-sm">Feature vorschlagen</p></div>
				<svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="text-surface-400"><path d="m9 18 6-6-6-6"/></svg>
			</a>

			<a href="/log"
				class="card px-4 py-3 flex items-center gap-3 active:scale-[0.98] transition-transform">
				<div class="w-9 h-9 rounded-xl bg-surface-100 dark:bg-surface-800 flex items-center justify-center shrink-0">
					<svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" class="text-surface-500">
						<path d="M12 8v4l3 3"/><circle cx="12" cy="12" r="10"/>
					</svg>
				</div>
				<div class="flex-1"><p class="font-medium text-sm">Bestandsverlauf</p></div>
				<svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="text-surface-400"><path d="m9 18 6-6-6-6"/></svg>
			</a>

			<a href="/categories"
				class="card px-4 py-3 flex items-center gap-3 active:scale-[0.98] transition-transform">
				<div class="w-9 h-9 rounded-xl bg-surface-100 dark:bg-surface-800 flex items-center justify-center shrink-0">
					<svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" class="text-surface-500">
						<rect width="7" height="7" x="3" y="3" rx="1"/><rect width="7" height="7" x="14" y="3" rx="1"/><rect width="7" height="7" x="14" y="14" rx="1"/><rect width="7" height="7" x="3" y="14" rx="1"/>
					</svg>
				</div>
				<div class="flex-1"><p class="font-medium text-sm">Kategorien verwalten</p></div>
				<svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="text-surface-400"><path d="m9 18 6-6-6-6"/></svg>
			</a>
		</div>
	</section>

	<!-- Tech Stack -->
	<section class="mb-8">
		<h3 class="font-display font-semibold text-sm text-surface-500 uppercase tracking-wider mb-3 px-1">
			Tech Stack
		</h3>
		<div class="card divide-y divide-surface-100 dark:divide-surface-800">
			{#each techStack as tech}
				<a href={tech.url} target="_blank" rel="noopener noreferrer"
					class="px-4 py-2.5 flex items-center justify-between hover:bg-surface-50 dark:hover:bg-surface-800/50 transition-colors first:rounded-t-3xl last:rounded-b-3xl">
					<span class="text-sm font-medium">{tech.name}</span>
					<span class="text-xs text-surface-400 font-mono">{tech.license}</span>
				</a>
			{/each}
		</div>
	</section>

	<!-- License -->
	<section class="mb-6">
		<div class="card px-4 py-3">
			<p class="text-sm">
				StoreStash ist Open Source unter der
				<a href="https://www.gnu.org/licenses/agpl-3.0.en.html" target="_blank" rel="noopener noreferrer"
					class="text-brand-600 dark:text-brand-400 underline underline-offset-2">AGPL-3.0</a> Lizenz.
			</p>
		</div>
	</section>

	<!-- Copyright -->
	<div class="text-center py-6">
		<p class="text-sm text-surface-500">
			Made with <span class="text-accent-danger">&#9829;</span> by Thomas Buß
		</p>
		<p class="text-xs text-surface-400 mt-1">
			&copy; {year} Thomas Buß. Alle Rechte vorbehalten.
		</p>
	</div>
</main>
