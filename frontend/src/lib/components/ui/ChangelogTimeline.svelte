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
			version: '0.12.0', date: '2026-04-19', type: 'minor',
			highlights: [
				'Erster öffentlicher Release 🎉',
				'Multi-Arch Docker-Images auf GHCR (amd64 + arm64)',
				'Offizielle Docs-Site unter docs.storestash.de',
				'SECURITY.md mit Responsible Disclosure Policy',
				'Dependabot für automatische Dependency-Updates',
			]
		},
		{
			version: '0.11.5', date: '2026-04-03', type: 'patch',
			highlights: [
				'Versions-Cleanup: Changelog & Roadmap synchronisiert',
				'Dokumentation und App-Versionen vereinheitlicht',
			]
		},
		{
			version: '0.11.4', date: '2026-04-03', type: 'patch',
			highlights: [
				'Nerd Stats Dashboard mit Charts und Kennzahlen',
				'Verschwendungsquote, Top 10, Lagerort-Auslastung',
				'SVG-Flaggen statt Emoji (plattformunabhängig)',
			]
		},
		{
			version: '0.11.2', date: '2026-04-03', type: 'patch',
			highlights: [
				'Security Audit: Auth-Fokus (9 Findings, alle gefixt)',
				'Login Rate-Limiting (5/username/15min)',
				'Auth-Dependency auf allen Inventory-Endpoints',
				'Timing-Schutz mit pre-computed DUMMY_HASH',
			]
		},
		{
			version: '0.11.1', date: '2026-04-03', type: 'patch',
			highlights: [
				'BottomNav Fix nach Auth-Guard Einführung',
			]
		},
		{
			version: '0.11.0', date: '2026-04-03', type: 'minor',
			highlights: [
				'Auth Frontend: Setup-Wizard, Login, Logout',
				'Auth-Guard im Root Layout',
			]
		},
		{
			version: '0.10.0', date: '2026-04-03', type: 'minor',
			highlights: [
				'Authentifizierung: Setup-Wizard, Login, RBAC',
				'API-Keys für Home Assistant',
				'Kiosk-Modus (Login-frei für Tablets)',
				'Self-Hosted Fonts (DSGVO-konform)',
				'Alle 500er Fehler behoben',
			]
		},
		{
			version: '0.9.1', date: '2026-04-03', type: 'patch',
			highlights: [
				'Demo-Modus: 40 Produkte, 42 Bestandseinträge',
			]
		},
		{
			version: '0.9.0', date: '2026-04-01', type: 'minor',
			highlights: [
				'PWA: installierbar, Fullscreen, Shortcuts',
				'Quick Consume: Ein-Tap Verbrauchen auf Dashboard',
				'Einkaufsliste → v1.0.0+ verschoben',
			]
		},
		{
			version: '0.8.0', date: '2026-04-01', type: 'minor',
			highlights: [
				'Barcode Scanner mit Kamera (html5-qrcode)',
				'Open Food Facts Integration (Name, Brand, Nutri-Score)',
				'Quick-Add: Scan → Produkt existiert → Bestand hinzufügen',
				'Manuelle Barcode-Eingabe als Fallback',
			]
		},
		{
			version: '0.7.4', date: '2026-04-01', type: 'patch',
			highlights: [
				'Stock Create 500 Fix (Payload-Bereinigung)',
				'Ganzzahl-Mengen als Default, Teilmengen in Settings',
				'Gewichteter Preisdurchschnitt mit ⌀-Übernahme',
			]
		},
		{
			version: '0.7.3', date: '2026-04-01', type: 'patch',
			highlights: [
				'Settings-Seite mit Theme, Sprache, Verwaltungslinks',
				'i18n: Deutsch + Englisch, erweiterbar',
				'Device Session ohne Login',
				'OLED Theme Fix, Scrollbar Fix',
			]
		},
		{
			version: '0.7.2', date: '2026-04-01', type: 'patch',
			highlights: [
				'Sortierung: Name, Bestand, Kategorie',
				'Bestandsfilter: Alle, Ausreichend, Knapp, Leer',
				'Bulk-Aktionen: Mehrfachauswahl + Verbrauchen',
				'Security Audit v0.7.2',
			]
		},
		{
			version: '0.7.1', date: '2026-04-01', type: 'patch',
			highlights: [
				'Product Create 500 Bug gefixt',
				'semantic-release: feat → Patch (kontrollierte Versionen)',
				'Roadmap und Changelog bereinigt',
			]
		},
		{
			version: '0.7.0', date: '2026-04-01', type: 'minor',
			highlights: [
				'5 Themes + Custom Theme (Violett, Türkis, Orange, Pink, Gold)',
				'Kategorie-Verwaltung mit Icon-Picker und Farbwahl',
				'Bestandsverlauf / Audit Log Seite',
				'Inline-Changelog, Versionsbadge, README Redesign',
			]
		},
		{
			version: '0.4.x', date: '2026-03-31', type: 'patch',
			highlights: [
				'Produktdetail-Seite mit Bestandsverwaltung',
				'Skeleton Loading, Offline-Banner, Validierung',
				'Seed Data, Security Hardening, Logo-Varianten',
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
