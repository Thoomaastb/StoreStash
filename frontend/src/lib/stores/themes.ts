/**
 * StoreStash — Theme System
 * Injects a <style> tag that overrides Tailwind's color utility classes.
 * This approach works because Tailwind generates static classes at build time,
 * and our injected styles have higher specificity via the [data-theme] selector.
 */

import { writable, get } from 'svelte/store';

export interface ThemeDefinition {
	id: string;
	name: string;
	emoji: string;
	brand: Record<string, string>;
	surface: Record<string, string>;
	forceDark?: boolean;
}

// ─── Preset Themes ─────────────────────────────────────────

export const THEMES: ThemeDefinition[] = [
	{
		id: 'classic', name: 'Classic', emoji: '🪵',
		brand: { '50':'#faf7f2','100':'#f3ede3','200':'#e6d9c5','300':'#d4bea0','400':'#c1a07a','500':'#b38a5e','600':'#a67652','700':'#8a5f45','800':'#714e3c','900':'#5d4134','950':'#31211a' },
		surface: { '0':'#ffffff','50':'#fafaf9','100':'#f5f5f4','200':'#e7e5e4','300':'#d6d3d1','400':'#a8a29e','500':'#78716c','600':'#57534e','700':'#44403c','800':'#292524','900':'#1c1917','950':'#0c0a09' },
	},
	{
		id: 'oled', name: 'OLED', emoji: '🖤', forceDark: true,
		brand: { '50':'#f0fdf4','100':'#dcfce7','200':'#bbf7d0','300':'#86efac','400':'#4ade80','500':'#22c55e','600':'#16a34a','700':'#15803d','800':'#166534','900':'#14532d','950':'#052e16' },
		surface: { '0':'#050505','50':'#0a0a0a','100':'#111111','200':'#1c1c1c','300':'#333333','400':'#666666','500':'#888888','600':'#aaaaaa','700':'#1a1a1a','800':'#0d0d0d','900':'#050505','950':'#000000' },
	},
	{
		id: 'ocean', name: 'Ocean Blue', emoji: '🌊', forceDark: true,
		brand: { '50':'#eff6ff','100':'#dbeafe','200':'#bfdbfe','300':'#93c5fd','400':'#60a5fa','500':'#3b82f6','600':'#2563eb','700':'#1d4ed8','800':'#1e40af','900':'#1e3a8a','950':'#172554' },
		surface: { '0':'#f8fafc','50':'#f1f5f9','100':'#e2e8f0','200':'#cbd5e1','300':'#94a3b8','400':'#64748b','500':'#475569','600':'#334155','700':'#1e293b','800':'#0f172a','900':'#0c1425','950':'#060a14' },
	},
	{
		id: 'forest', name: 'Forest', emoji: '🌲', forceDark: true,
		brand: { '50':'#f0fdf4','100':'#dcfce7','200':'#bbf7d0','300':'#86efac','400':'#4ade80','500':'#22c55e','600':'#16a34a','700':'#15803d','800':'#166534','900':'#14532d','950':'#052e16' },
		surface: { '0':'#fafdf7','50':'#f0f4ec','100':'#dde5d5','200':'#c2d1b5','300':'#8aaa72','400':'#6b8c55','500':'#4a6838','600':'#364d28','700':'#243618','800':'#152110','900':'#0d150a','950':'#070b05' },
	},
	{
		id: 'danger', name: 'Danger Red', emoji: '🔴', forceDark: true,
		brand: { '50':'#fef2f2','100':'#fee2e2','200':'#fecaca','300':'#fca5a5','400':'#f87171','500':'#ef4444','600':'#dc2626','700':'#b91c1c','800':'#991b1b','900':'#7f1d1d','950':'#450a0a' },
		surface: { '0':'#fafafa','50':'#f5f5f5','100':'#e5e5e5','200':'#d4d4d4','300':'#a3a3a3','400':'#737373','500':'#525252','600':'#404040','700':'#262626','800':'#171717','900':'#0f0f0f','950':'#080808' },
	},
];

// ─── Custom Theme Colors ───────────────────────────────────

export interface CustomColorOption {
	id: string;
	name: string;
	hex: string;
	brand: Record<string, string>;
}

export const CUSTOM_COLORS: CustomColorOption[] = [
	{ id: 'violet', name: 'Violett', hex: '#8b5cf6', brand: { '50':'#f5f3ff','100':'#ede9fe','200':'#ddd6fe','300':'#c4b5fd','400':'#a78bfa','500':'#8b5cf6','600':'#7c3aed','700':'#6d28d9','800':'#5b21b6','900':'#4c1d95','950':'#2e1065' } },
	{ id: 'teal', name: 'Türkis', hex: '#14b8a6', brand: { '50':'#f0fdfa','100':'#ccfbf1','200':'#99f6e4','300':'#5eead4','400':'#2dd4bf','500':'#14b8a6','600':'#0d9488','700':'#0f766e','800':'#115e59','900':'#134e4a','950':'#042f2e' } },
	{ id: 'orange', name: 'Orange', hex: '#f97316', brand: { '50':'#fff7ed','100':'#ffedd5','200':'#fed7aa','300':'#fdba74','400':'#fb923c','500':'#f97316','600':'#ea580c','700':'#c2410c','800':'#9a3412','900':'#7c2d12','950':'#431407' } },
	{ id: 'pink', name: 'Pink', hex: '#ec4899', brand: { '50':'#fdf2f8','100':'#fce7f3','200':'#fbcfe8','300':'#f9a8d4','400':'#f472b6','500':'#ec4899','600':'#db2777','700':'#be185d','800':'#9d174d','900':'#831843','950':'#500724' } },
	{ id: 'gold', name: 'Gold', hex: '#eab308', brand: { '50':'#fefce8','100':'#fef9c3','200':'#fef08a','300':'#fde047','400':'#facc15','500':'#eab308','600':'#ca8a04','700':'#a16207','800':'#854d0e','900':'#713f12','950':'#422006' } },
];

// ─── Style Injection ───────────────────────────────────────

const STYLE_ID = 'storestash-theme';

function generateCSS(theme: ThemeDefinition): string {
	let css = '';
	const b = theme.brand;
	const s = theme.surface;

	// Generate overrides for all Tailwind color classes we use
	// Brand colors
	for (const [stop, color] of Object.entries(b)) {
		css += `.bg-brand-${stop} { background-color: ${color} !important; }\n`;
		css += `.text-brand-${stop} { color: ${color} !important; }\n`;
		css += `.border-brand-${stop} { border-color: ${color} !important; }\n`;
		css += `.ring-brand-${stop} { --tw-ring-color: ${color} !important; }\n`;
		css += `.outline-brand-${stop} { outline-color: ${color} !important; }\n`;
	}

	// Surface colors
	for (const [stop, color] of Object.entries(s)) {
		css += `.bg-surface-${stop} { background-color: ${color} !important; }\n`;
		css += `.text-surface-${stop} { color: ${color} !important; }\n`;
		css += `.border-surface-${stop} { border-color: ${color} !important; }\n`;
		css += `.ring-surface-${stop} { --tw-ring-color: ${color} !important; }\n`;
		css += `.divide-surface-${stop} > :not([hidden]) ~ :not([hidden]) { border-color: ${color} !important; }\n`;
	}

	// Dark mode variants
	css += `\n/* Dark mode overrides */\n`;
	for (const [stop, color] of Object.entries(b)) {
		css += `.dark .dark\\:bg-brand-${stop} { background-color: ${color} !important; }\n`;
		css += `.dark .dark\\:text-brand-${stop} { color: ${color} !important; }\n`;
		css += `.dark .dark\\:ring-brand-${stop} { --tw-ring-color: ${color} !important; }\n`;
	}
	for (const [stop, color] of Object.entries(s)) {
		css += `.dark .dark\\:bg-surface-${stop} { background-color: ${color} !important; }\n`;
		css += `.dark .dark\\:text-surface-${stop} { color: ${color} !important; }\n`;
		css += `.dark .dark\\:border-surface-${stop} { border-color: ${color} !important; }\n`;
		css += `.dark .dark\\:divide-surface-${stop} > :not([hidden]) ~ :not([hidden]) { border-color: ${color} !important; }\n`;
	}

	// Opacity variants for common patterns (bg-brand-600/10 etc.)
	for (const opacity of [10, 15, 20, 30]) {
		const alpha = (opacity / 100).toFixed(2);
		css += `.bg-brand-100\\/${opacity} { background-color: ${b['100']}${Math.round(opacity * 2.55).toString(16).padStart(2, '0')} !important; }\n`;
		css += `.bg-brand-600\\/${opacity} { background-color: ${b['600']}${Math.round(opacity * 2.55).toString(16).padStart(2, '0')} !important; }\n`;
		css += `.bg-brand-900\\/30 { background-color: ${b['900']}4d !important; }\n`;
		css += `.dark .dark\\:bg-brand-900\\/30 { background-color: ${b['900']}4d !important; }\n`;
	}

	// body background
	css += `body { background-color: ${s['50']} !important; }\n`;
	css += `.dark body, body.dark { background-color: ${s['950']} !important; }\n`;

	return css;
}

function injectStyles(theme: ThemeDefinition) {
	if (typeof document === 'undefined') return;

	let styleEl = document.getElementById(STYLE_ID) as HTMLStyleElement | null;
	if (!styleEl) {
		styleEl = document.createElement('style');
		styleEl.id = STYLE_ID;
		document.head.appendChild(styleEl);
	}

	// Don't inject for classic theme (use Tailwind defaults)
	if (theme.id === 'classic') {
		styleEl.textContent = '';
		return;
	}

	styleEl.textContent = generateCSS(theme);

	// Force dark mode for dark themes
	if (theme.forceDark) {
		document.documentElement.classList.add('dark');
	}
}

// ─── Store ─────────────────────────────────────────────────

function createThemeStore() {
	const storedId = typeof localStorage !== 'undefined' ? localStorage.getItem('storestash-theme-id') : null;
	const storedCustom = typeof localStorage !== 'undefined' ? localStorage.getItem('storestash-custom-color') : null;

	let initial: ThemeDefinition;
	if (storedId?.startsWith('custom-') && storedCustom) {
		const cc = CUSTOM_COLORS.find(c => c.id === storedCustom);
		initial = cc ? buildCustomTheme(cc) : THEMES[0];
	} else {
		initial = THEMES.find(t => t.id === storedId) ?? THEMES[0];
	}

	const { subscribe, set } = writable<ThemeDefinition>(initial);

	return {
		subscribe,
		select: (id: string) => {
			const theme = THEMES.find(t => t.id === id);
			if (!theme) return;
			set(theme);
			injectStyles(theme);
			try { localStorage.setItem('storestash-theme-id', id); localStorage.removeItem('storestash-custom-color'); } catch {}
		},
		selectCustom: (colorId: string) => {
			const cc = CUSTOM_COLORS.find(c => c.id === colorId);
			if (!cc) return;
			const theme = buildCustomTheme(cc);
			set(theme);
			injectStyles(theme);
			try { localStorage.setItem('storestash-theme-id', `custom-${colorId}`); localStorage.setItem('storestash-custom-color', colorId); } catch {}
		},
		init: () => {
			const current = get({ subscribe });
			injectStyles(current);
		}
	};
}

function buildCustomTheme(color: CustomColorOption): ThemeDefinition {
	return {
		id: `custom-${color.id}`,
		name: `Custom (${color.name})`,
		emoji: '🎨',
		brand: color.brand,
		forceDark: true,
		surface: { '0':'#fafafa','50':'#f5f5f5','100':'#e5e5e5','200':'#d4d4d4','300':'#a3a3a3','400':'#737373','500':'#525252','600':'#404040','700':'#262626','800':'#171717','900':'#0f0f0f','950':'#080808' },
	};
}

export const colorTheme = createThemeStore();
