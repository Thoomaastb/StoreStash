<!--
  StoreStash — BottomNav
  Touch-optimized bottom navigation bar for mobile/tablet.
-->
<script lang="ts">
	import { page } from '$app/stores';

	const navItems = [
		{ href: '/', label: 'Übersicht', icon: 'home' },
		{ href: '/products', label: 'Produkte', icon: 'package' },
		{ href: '/stock', label: 'Bestand', icon: 'layers' },
		{ href: '/locations', label: 'Lagerorte', icon: 'map-pin' },
	];

	// Simple inline SVG icons (from Lucide icon set — ISC License)
	const icons: Record<string, string> = {
		home: '<path d="m3 9 9-7 9 7v11a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/><polyline points="9 22 9 12 15 12 15 22"/>',
		package: '<path d="m7.5 4.27 9 5.15"/><path d="M21 8a2 2 0 0 0-1-1.73l-7-4a2 2 0 0 0-2 0l-7 4A2 2 0 0 0 3 8v8a2 2 0 0 0 1 1.73l7 4a2 2 0 0 0 2 0l7-4A2 2 0 0 0 21 16Z"/><path d="m3.3 7 8.7 5 8.7-5"/><path d="M12 22V12"/>',
		layers: '<path d="m12.83 2.18a2 2 0 0 0-1.66 0L2.6 6.08a1 1 0 0 0 0 1.83l8.58 3.91a2 2 0 0 0 1.66 0l8.58-3.9a1 1 0 0 0 0-1.83Z"/><path d="m22.54 12.43-1.96-.89-8.58 3.9a2 2 0 0 1-1.65 0l-8.58-3.89-1.96.87a1 1 0 0 0 0 1.83l8.58 3.9a2 2 0 0 0 1.66 0l8.58-3.9a1 1 0 0 0 0-1.83Z"/><path d="m22.54 16.43-1.96-.89-8.58 3.9a2 2 0 0 1-1.65 0l-8.58-3.89-1.96.87a1 1 0 0 0 0 1.83l8.58 3.9a2 2 0 0 0 1.66 0l8.58-3.9a1 1 0 0 0 0-1.83Z"/>',
		'map-pin': '<path d="M20 10c0 4.993-5.539 10.193-7.399 11.799a1 1 0 0 1-1.202 0C9.539 20.193 4 14.993 4 10a8 8 0 0 1 16 0"/><circle cx="12" cy="10" r="3"/>',
	};

	function isActive(href: string, pathname: string): boolean {
		if (href === '/') return pathname === '/';
		return pathname.startsWith(href);
	}
</script>

<nav
	class="fixed bottom-0 left-0 right-0 z-50 bg-white/80 dark:bg-surface-900/80 
	       backdrop-blur-xl border-t border-surface-200/50 dark:border-surface-800/50
	       pb-safe"
>
	<div class="max-w-2xl mx-auto flex items-stretch">
		{#each navItems as item}
			{@const active = isActive(item.href, $page.url.pathname)}
			<a
				href={item.href}
				class="flex-1 flex flex-col items-center gap-0.5 py-2 pt-2.5 transition-colors duration-150
				       {active
					? 'text-brand-600 dark:text-brand-400'
					: 'text-surface-400 dark:text-surface-500 active:text-surface-600'}"
			>
				<svg
					xmlns="http://www.w3.org/2000/svg"
					width="22"
					height="22"
					viewBox="0 0 24 24"
					fill="none"
					stroke="currentColor"
					stroke-width={active ? 2.2 : 1.8}
					stroke-linecap="round"
					stroke-linejoin="round"
					class="transition-transform duration-150 {active ? 'scale-110' : ''}"
				>
					{@html icons[item.icon]}
				</svg>
				<span class="text-[10px] font-medium leading-none">{item.label}</span>
			</a>
		{/each}
	</div>
</nav>
