/**
 * StoreStash — Theme System
 * 6 predefined color themes applied via CSS custom properties.
 */

import { writable } from 'svelte/store';

export interface ThemeColors {
	id: string;
	name: string;
	emoji: string;
	mode: 'light' | 'dark';
	colors: {
		brand50: string;
		brand100: string;
		brand500: string;
		brand600: string;
		brand700: string;
		surface0: string;
		surface50: string;
		surface100: string;
		surface200: string;
		surface700: string;
		surface800: string;
		surface900: string;
		surface950: string;
		text: string;
		textSecondary: string;
	};
}

export const THEMES: ThemeColors[] = [
	{
		id: 'classic',
		name: 'Classic',
		emoji: '🪵',
		mode: 'dark',
		colors: {
			brand50: '#faf7f2', brand100: '#f3ede3', brand500: '#b38a5e',
			brand600: '#a67652', brand700: '#8a5f45',
			surface0: '#ffffff', surface50: '#fafaf9', surface100: '#f5f5f4',
			surface200: '#e7e5e4', surface700: '#44403c', surface800: '#292524',
			surface900: '#1c1917', surface950: '#0c0a09',
			text: '#1c1917', textSecondary: '#78716c',
		}
	},
	{
		id: 'oled',
		name: 'Friendly OLED',
		emoji: '🖤',
		mode: 'dark',
		colors: {
			brand50: '#f0fdf4', brand100: '#dcfce7', brand500: '#22c55e',
			brand600: '#16a34a', brand700: '#15803d',
			surface0: '#ffffff', surface50: '#fafafa', surface100: '#f4f4f5',
			surface200: '#e4e4e7', surface700: '#18181b', surface800: '#0a0a0a',
			surface900: '#000000', surface950: '#000000',
			text: '#fafafa', textSecondary: '#a1a1aa',
		}
	},
	{
		id: 'ocean',
		name: 'Ocean Blue',
		emoji: '🌊',
		mode: 'dark',
		colors: {
			brand50: '#eff6ff', brand100: '#dbeafe', brand500: '#3b82f6',
			brand600: '#2563eb', brand700: '#1d4ed8',
			surface0: '#ffffff', surface50: '#f8fafc', surface100: '#f1f5f9',
			surface200: '#e2e8f0', surface700: '#1e293b', surface800: '#0f172a',
			surface900: '#0c1425', surface950: '#060a14',
			text: '#f1f5f9', textSecondary: '#94a3b8',
		}
	},
	{
		id: 'forest',
		name: 'Forest Green',
		emoji: '🌲',
		mode: 'dark',
		colors: {
			brand50: '#f0fdf4', brand100: '#dcfce7', brand500: '#22c55e',
			brand600: '#16a34a', brand700: '#15803d',
			surface0: '#ffffff', surface50: '#f7faf7', surface100: '#eef3ee',
			surface200: '#d4e0d4', surface700: '#1a2e1a', surface800: '#112211',
			surface900: '#0a1a0a', surface950: '#050f05',
			text: '#ecfdf5', textSecondary: '#86a886',
		}
	},
	{
		id: 'danger',
		name: 'Danger Red',
		emoji: '🔴',
		mode: 'dark',
		colors: {
			brand50: '#fef2f2', brand100: '#fee2e2', brand500: '#ef4444',
			brand600: '#dc2626', brand700: '#b91c1c',
			surface0: '#ffffff', surface50: '#fafafa', surface100: '#f5f5f5',
			surface200: '#e5e5e5', surface700: '#262626', surface800: '#171717',
			surface900: '#0f0f0f', surface950: '#080808',
			text: '#fafafa', textSecondary: '#a3a3a3',
		}
	},
	{
		id: 'light-danger',
		name: 'Light Danger Red',
		emoji: '🩷',
		mode: 'light',
		colors: {
			brand50: '#fff1f2', brand100: '#ffe4e6', brand500: '#f43f5e',
			brand600: '#e11d48', brand700: '#be123c',
			surface0: '#ffffff', surface50: '#fffbfb', surface100: '#fff5f5',
			surface200: '#fecdd3', surface700: '#881337', surface800: '#4c0519',
			surface900: '#2a0211', surface950: '#1a010a',
			text: '#1a010a', textSecondary: '#9f1239',
		}
	},
];

function createThemeColorStore() {
	const stored = typeof localStorage !== 'undefined' ? localStorage.getItem('storestash-color-theme') : null;
	const initial = THEMES.find(t => t.id === stored) ?? THEMES[0];
	const { subscribe, set } = writable<ThemeColors>(initial);

	function applyTheme(theme: ThemeColors) {
		if (typeof document === 'undefined') return;
		const root = document.documentElement;
		const c = theme.colors;

		// Apply dark/light mode
		if (theme.mode === 'dark' || (theme.id === 'classic' && root.classList.contains('dark'))) {
			root.style.setProperty('--ss-brand-600', c.brand600);
			root.style.setProperty('--ss-brand-500', c.brand500);
			root.style.setProperty('--ss-bg', c.surface950);
			root.style.setProperty('--ss-card', c.surface900);
			root.style.setProperty('--ss-border', c.surface700);
			root.style.setProperty('--ss-text', c.text);
			root.style.setProperty('--ss-text-secondary', c.textSecondary);
		} else {
			root.style.setProperty('--ss-brand-600', c.brand600);
			root.style.setProperty('--ss-brand-500', c.brand500);
			root.style.setProperty('--ss-bg', c.surface50);
			root.style.setProperty('--ss-card', c.surface0);
			root.style.setProperty('--ss-border', c.surface200);
			root.style.setProperty('--ss-text', c.text);
			root.style.setProperty('--ss-text-secondary', c.textSecondary);
		}

		try { localStorage.setItem('storestash-color-theme', theme.id); } catch { /* ignore */ }
	}

	return {
		subscribe,
		select: (themeId: string) => {
			const theme = THEMES.find(t => t.id === themeId);
			if (!theme) return;
			set(theme);
			applyTheme(theme);
		},
		init: () => {
			const stored = typeof localStorage !== 'undefined' ? localStorage.getItem('storestash-color-theme') : null;
			const theme = THEMES.find(t => t.id === stored) ?? THEMES[0];
			set(theme);
			applyTheme(theme);
		}
	};
}

export const colorTheme = createThemeColorStore();
