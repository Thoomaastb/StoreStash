<!--
  StoreStash — ChangelogTimeline
  Scrollable inline changelog parsed from structured data.
-->
<script lang="ts">
	interface ChangelogEntry {
		version: string;
		date: string;
		highlights: string[];
		type: 'major' | 'minor' | 'patch';
	}

	const changelog: ChangelogEntry[] = [
		{
			version: '0.5.1', date: '2026-04-01', type: 'minor',
			highlights: [
				'Theme-System funktioniert! 5 Presets + Custom mit 5 Farben',
				'Kategorie-Verwaltung mit Icon-Picker und Farbwahl',
				'Bestandsverlauf / Audit Log Seite',
				'GitHub Issue-Templates für Feature Requests',
			]
		},
		{
			version: '0.5.0', date: '2026-04-01', type: 'minor',
			highlights: [
				'Automatisch von semantic-release erstellt',
				'Enthält v0.4.3 Features (Themes, Changelog, README)',
			]
		},
		{
			version: '0.4.3', date: '2026-04-01', type: 'patch',
			highlights: [
				'Inline-Changelog als Timeline',
				'Versionsbadge im Header',
				'README mit Screenshots-Sektion',
			]
		},
		{
			version: '0.4.2', date: '2026-03-31', type: 'patch',
			highlights: [
				'Standard-Lagerorte & Kategorien beim ersten Start',
				'Bottom Sheet Padding-Fix',
			]
		},
		{
			version: '0.4.1', date: '2026-03-31', type: 'patch',
			highlights: [
				'Security Hardening (Referenz-ID Check, max_length, Debug-Default)',
				'Pictogram-Logo-Varianten',
			]
		},
		{
			version: '0.4.0', date: '2026-03-31', type: 'minor',
			highlights: [
				'Produktdetail-Seite mit Bestandsverwaltung',
				'Skeleton Loading statt Spinner',
				'Offline-/Fehlerbanner mit Retry',
				'Formular-Validierung',
			]
		},
		{
			version: '0.3.x', date: '2026-03-31', type: 'patch',
			highlights: [
				'Security Audit & Fixes',
				'CI/CD mit semantic-release',
				'Logo-Integration',
				'Lizenzprüfung im Build',
			]
		},
		{
			version: '0.2.0', date: '2026-03-31', type: 'minor',
			highlights: [
				'REST API (Products, Categories, Locations, Stock)',
				'SQLAlchemy Models & Alembic Migrations',
				'Stock-Operationen: Hinzufügen, Verbrauchen, Umlagern',
			]
		},
		{
			version: '0.1.0', date: '2026-03-31', type: 'minor',
			highlights: [
				'Projektstruktur & Docker Compose',
				'FastAPI + SvelteKit Grundgerüst',
				'PostgreSQL-Anbindung',
			]
		},
	];

	const typeColors: Record<string, string> = {
		major: 'bg-accent-danger text-white',
		minor: 'bg-brand-600 dark:bg-brand-500 text-white',
		patch: 'bg-surface-300 dark:bg-surface-600 text-surface-800 dark:text-surface-100',
	};

	let expanded: string | null = null;

	function toggle(version: string) {
		expanded = expanded === version ? null : version;
	}
</script>

<div class="relative">
	<!-- Timeline line -->
	<div class="absolute left-[19px] top-2 bottom-2 w-px bg-surface-200 dark:bg-surface-700"></div>

	<div class="flex flex-col gap-1">
		{#each changelog as entry, i (entry.version)}
			<button
				on:click={() => toggle(entry.version)}
				class="relative flex items-start gap-3 text-left w-full py-2.5 px-0 rounded-xl
				       hover:bg-surface-50 dark:hover:bg-surface-800/50 transition-colors"
			>
				<!-- Dot -->
				<div class="relative z-10 mt-0.5 w-[10px] h-[10px] rounded-full shrink-0 ml-[14px]
				            {entry.type === 'minor' ? 'bg-brand-600 dark:bg-brand-400' : 'bg-surface-400 dark:bg-surface-500'}
				            {i === 0 ? 'ring-4 ring-brand-600/20 dark:ring-brand-400/20' : ''}">
				</div>

				<!-- Content -->
				<div class="flex-1 min-w-0 -mt-0.5">
					<div class="flex items-center gap-2">
						<span class="font-display font-semibold text-sm">v{entry.version}</span>
						<span class="text-[10px] px-1.5 py-0.5 rounded-full font-medium {typeColors[entry.type]}">
							{entry.type}
						</span>
						<span class="text-xs text-surface-400 ml-auto shrink-0">{entry.date}</span>
					</div>

					{#if expanded === entry.version || i === 0}
						<div class="mt-1.5 flex flex-col gap-1 animate-fade-in">
							{#each entry.highlights as highlight}
								<p class="text-xs text-surface-500 dark:text-surface-400 leading-relaxed">
									• {highlight}
								</p>
							{/each}
						</div>
					{/if}
				</div>

				<!-- Expand indicator -->
				<svg
					xmlns="http://www.w3.org/2000/svg" width="14" height="14" viewBox="0 0 24 24"
					fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"
					class="text-surface-400 shrink-0 mt-1 transition-transform duration-200
					       {expanded === entry.version || i === 0 ? 'rotate-180' : ''}"
				>
					<path d="m6 9 6 6 6-6"/>
				</svg>
			</button>
		{/each}
	</div>
</div>
