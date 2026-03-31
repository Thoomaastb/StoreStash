<!--
  StoreStash — About Page
  Version info, changelog link, copyright, and licenses.
-->
<script lang="ts">
	import Header from '$components/layout/Header.svelte';

	const version = '0.3.2-dev';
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
		<div class="w-20 h-20 rounded-3xl bg-brand-600 dark:bg-brand-500 flex items-center justify-center mb-4 shadow-soft">
			<svg xmlns="http://www.w3.org/2000/svg" width="36" height="36" viewBox="0 0 24 24" fill="none" stroke="white" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
				<path d="m7.5 4.27 9 5.15"/>
				<path d="M21 8a2 2 0 0 0-1-1.73l-7-4a2 2 0 0 0-2 0l-7 4A2 2 0 0 0 3 8v8a2 2 0 0 0 1 1.73l7 4a2 2 0 0 0 2 0l7-4A2 2 0 0 0 21 16Z"/>
				<path d="m3.3 7 8.7 5 8.7-5"/>
				<path d="M12 22V12"/>
			</svg>
		</div>
		<h2 class="font-display font-bold text-2xl tracking-tight">StoreStash</h2>
		<p class="text-sm text-surface-500 mt-1">
			Moderne Inventarverwaltung — selbst gehostet
		</p>
		<span class="badge bg-brand-100 dark:bg-brand-900/30 text-brand-700 dark:text-brand-300 mt-3 font-mono text-xs">
			v{version}
		</span>
	</div>

	<!-- Links -->
	<div class="flex flex-col gap-2 mb-8">
		<a
			href="https://github.com/Thoomaastb/StoreStash/blob/main/CHANGELOG.md"
			target="_blank"
			rel="noopener noreferrer"
			class="card px-4 py-3.5 flex items-center gap-3.5 active:scale-[0.98] transition-transform duration-100"
		>
			<div class="w-10 h-10 rounded-2xl bg-accent-info/10 flex items-center justify-center shrink-0">
				<svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" class="text-accent-info">
					<path d="M12 20h9"/><path d="M16.5 3.5a2.12 2.12 0 0 1 3 3L7 19l-4 1 1-4Z"/>
				</svg>
			</div>
			<div class="flex-1">
				<p class="font-medium text-sm">Changelog</p>
				<p class="text-xs text-surface-500">Alle Änderungen und Versionen</p>
			</div>
			<svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="text-surface-400">
				<path d="m9 18 6-6-6-6"/>
			</svg>
		</a>

		<a
			href="https://github.com/Thoomaastb/StoreStash"
			target="_blank"
			rel="noopener noreferrer"
			class="card px-4 py-3.5 flex items-center gap-3.5 active:scale-[0.98] transition-transform duration-100"
		>
			<div class="w-10 h-10 rounded-2xl bg-surface-100 dark:bg-surface-800 flex items-center justify-center shrink-0">
				<svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="currentColor" class="text-surface-600 dark:text-surface-400">
					<path d="M12 0c-6.626 0-12 5.373-12 12 0 5.302 3.438 9.8 8.207 11.387.599.111.793-.261.793-.577v-2.234c-3.338.726-4.033-1.416-4.033-1.416-.546-1.387-1.333-1.756-1.333-1.756-1.089-.745.083-.729.083-.729 1.205.084 1.839 1.237 1.839 1.237 1.07 1.834 2.807 1.304 3.492.997.107-.775.418-1.305.762-1.604-2.665-.305-5.467-1.334-5.467-5.931 0-1.311.469-2.381 1.236-3.221-.124-.303-.535-1.524.117-3.176 0 0 1.008-.322 3.301 1.23.957-.266 1.983-.399 3.003-.404 1.02.005 2.047.138 3.006.404 2.291-1.552 3.297-1.23 3.297-1.23.653 1.653.242 2.874.118 3.176.77.84 1.235 1.911 1.235 3.221 0 4.609-2.807 5.624-5.479 5.921.43.372.823 1.102.823 2.222v3.293c0 .319.192.694.801.576 4.765-1.589 8.199-6.086 8.199-11.386 0-6.627-5.373-12-12-12z"/>
				</svg>
			</div>
			<div class="flex-1">
				<p class="font-medium text-sm">GitHub Repository</p>
				<p class="text-xs text-surface-500">Quellcode & Mitwirken</p>
			</div>
			<svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="text-surface-400">
				<path d="m9 18 6-6-6-6"/>
			</svg>
		</a>

		<a
			href="https://github.com/Thoomaastb/StoreStash/blob/main/docs/ROADMAP.md"
			target="_blank"
			rel="noopener noreferrer"
			class="card px-4 py-3.5 flex items-center gap-3.5 active:scale-[0.98] transition-transform duration-100"
		>
			<div class="w-10 h-10 rounded-2xl bg-accent-fresh/10 flex items-center justify-center shrink-0">
				<svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" class="text-accent-fresh">
					<path d="M22 11.08V12a10 10 0 1 1-5.93-9.14"/>
					<path d="m9 11 3 3L22 4"/>
				</svg>
			</div>
			<div class="flex-1">
				<p class="font-medium text-sm">Roadmap</p>
				<p class="text-xs text-surface-500">Geplante Features und Meilensteine</p>
			</div>
			<svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="text-surface-400">
				<path d="m9 18 6-6-6-6"/>
			</svg>
		</a>
	</div>

	<!-- Tech Stack -->
	<section class="mb-8">
		<h3 class="font-display font-semibold text-sm text-surface-500 uppercase tracking-wider mb-3 px-1">
			Tech Stack
		</h3>
		<div class="card divide-y divide-surface-100 dark:divide-surface-800">
			{#each techStack as tech}
				<a
					href={tech.url}
					target="_blank"
					rel="noopener noreferrer"
					class="px-4 py-3 flex items-center justify-between hover:bg-surface-50 dark:hover:bg-surface-800/50 transition-colors first:rounded-t-3xl last:rounded-b-3xl"
				>
					<span class="text-sm font-medium">{tech.name}</span>
					<span class="text-xs text-surface-400 font-mono">{tech.license}</span>
				</a>
			{/each}
		</div>
	</section>

	<!-- License -->
	<section class="mb-8">
		<h3 class="font-display font-semibold text-sm text-surface-500 uppercase tracking-wider mb-3 px-1">
			Lizenz
		</h3>
		<div class="card px-4 py-3.5">
			<p class="text-sm">
				StoreStash ist Open Source unter der
				<a
					href="https://www.gnu.org/licenses/agpl-3.0.en.html"
					target="_blank"
					rel="noopener noreferrer"
					class="text-brand-600 dark:text-brand-400 underline underline-offset-2"
				>AGPL-3.0</a> Lizenz.
			</p>
		</div>
	</section>

	<!-- Copyright footer -->
	<div class="text-center py-6">
		<p class="text-sm text-surface-500">
			Made with <span class="text-accent-danger">&#9829;</span> by Thomas Buß
		</p>
		<p class="text-xs text-surface-400 mt-1">
			&copy; {year} Thomas Buß. Alle Rechte vorbehalten.
		</p>
	</div>
</main>
