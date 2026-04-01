/**
 * StoreStash — i18n System
 * Simple translation store with DE (default) and EN.
 * Designed for community contributions of additional languages.
 */

import { writable, derived, get } from 'svelte/store';
import de from './de';
import en from './en';

export type Locale = 'de' | 'en';
type TranslationKey = keyof typeof de;
type Translations = Record<TranslationKey, string>;

const TRANSLATIONS: Record<Locale, Translations> = { de, en };

export const LOCALES: { id: Locale; name: string; flag: string }[] = [
	{ id: 'de', name: 'Deutsch', flag: '🇩🇪' },
	{ id: 'en', name: 'English', flag: '🇬🇧' },
];

function createLocaleStore() {
	const stored = typeof localStorage !== 'undefined' ? localStorage.getItem('storestash-locale') as Locale | null : null;
	const browserLang = typeof navigator !== 'undefined' ? navigator.language.split('-')[0] : 'de';
	const initial: Locale = stored ?? (browserLang === 'en' ? 'en' : 'de');

	const { subscribe, set } = writable<Locale>(initial);

	return {
		subscribe,
		set: (locale: Locale) => {
			set(locale);
			try { localStorage.setItem('storestash-locale', locale); } catch {}
			if (typeof document !== 'undefined') {
				document.documentElement.lang = locale;
			}
		},
		init: () => {
			const current = get({ subscribe });
			if (typeof document !== 'undefined') {
				document.documentElement.lang = current;
			}
		}
	};
}

export const locale = createLocaleStore();

/** Reactive translation function */
export const t = derived(locale, ($locale) => {
	const translations = TRANSLATIONS[$locale] ?? TRANSLATIONS.de;

	return (key: TranslationKey, params?: Record<string, string | number>): string => {
		let text = translations[key] ?? TRANSLATIONS.de[key] ?? key;

		// Replace {param} placeholders
		if (params) {
			for (const [k, v] of Object.entries(params)) {
				text = text.replace(`{${k}}`, String(v));
			}
		}

		return text;
	};
});
