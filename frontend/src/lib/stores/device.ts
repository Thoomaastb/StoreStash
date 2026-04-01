/**
 * StoreStash — Device Session
 * Stores per-device preferences without user authentication.
 * Uses localStorage with a unique device ID for future sync capability.
 */

import { writable, get } from 'svelte/store';

export interface DeviceSettings {
	deviceId: string;
	locale: string;
	themeId: string;
	customColorId: string | null;
	darkMode: boolean;
	allowFractions: boolean;
	createdAt: string;
	lastSeen: string;
}

const STORAGE_KEY = 'storestash-device';

function generateDeviceId(): string {
	// Crypto-random device ID
	if (typeof crypto !== 'undefined' && crypto.randomUUID) {
		return crypto.randomUUID();
	}
	return 'dev-' + Date.now().toString(36) + '-' + Math.random().toString(36).slice(2, 10);
}

function loadSettings(): DeviceSettings {
	try {
		const raw = localStorage.getItem(STORAGE_KEY);
		if (raw) {
			const parsed = JSON.parse(raw) as DeviceSettings;
			parsed.lastSeen = new Date().toISOString();
			return parsed;
		}
	} catch { /* ignore */ }

	// First visit — create new device session
	return {
		deviceId: generateDeviceId(),
		locale: 'de',
		themeId: 'classic',
		customColorId: null,
		darkMode: false,
		allowFractions: false,
		createdAt: new Date().toISOString(),
		lastSeen: new Date().toISOString(),
	};
}

function createDeviceStore() {
	const initial = typeof localStorage !== 'undefined' ? loadSettings() : {
		deviceId: 'ssr', locale: 'de', themeId: 'classic', customColorId: null,
		darkMode: false, allowFractions: false, createdAt: '', lastSeen: '',
	};

	const { subscribe, set, update } = writable<DeviceSettings>(initial);

	function save() {
		try {
			const current = get({ subscribe });
			localStorage.setItem(STORAGE_KEY, JSON.stringify(current));
		} catch { /* ignore */ }
	}

	return {
		subscribe,
		/** Update a single setting and persist */
		patch: (partial: Partial<DeviceSettings>) => {
			update(s => ({ ...s, ...partial, lastSeen: new Date().toISOString() }));
			save();
		},
		/** Get the device ID (stable across sessions) */
		getDeviceId: (): string => get({ subscribe }).deviceId,
		/** Initialize and persist first-visit data */
		init: () => {
			save();
		},
	};
}

export const deviceSession = createDeviceStore();
