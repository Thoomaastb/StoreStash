/**
 * StoreStash — Svelte Stores
 * Reactive state management with writable stores.
 */

import { writable, derived } from 'svelte/store';
import type { Category, Location, ProductListItem, StockEntry } from '$types';

// ─── Data Stores ───────────────────────────

export const categories = writable<Category[]>([]);
export const locations = writable<Location[]>([]);
export const products = writable<ProductListItem[]>([]);
export const stockEntries = writable<StockEntry[]>([]);

// ─── UI State ──────────────────────────────

export const searchQuery = writable('');
export const selectedCategoryId = writable<string | null>(null);
export const sortBy = writable<'name' | 'stock-asc' | 'stock-desc' | 'category'>('name');
export const stockFilter = writable<'all' | 'low' | 'out' | 'ok'>('all');
export const isLoading = writable(false);
export const toastMessage = writable<{ text: string; type: 'success' | 'error' | 'info' } | null>(null);

// ─── Bulk Selection ────────────────────────

export const selectedProductIds = writable<Set<string>>(new Set());
export const bulkMode = writable(false);

// ─── Theme ─────────────────────────────────

function createThemeStore() {
	const { subscribe, set } = writable<'light' | 'dark'>('light');

	return {
		subscribe,
		toggle: () => {
			set(document.documentElement.classList.contains('dark') ? 'light' : 'dark');
			document.documentElement.classList.toggle('dark');
			try {
				localStorage.setItem(
					'storestash-theme',
					document.documentElement.classList.contains('dark') ? 'dark' : 'light'
				);
			} catch { /* ignore */ }
		},
		init: () => {
			try {
				const saved = localStorage.getItem('storestash-theme');
				const prefersDark = window.matchMedia('(prefers-color-scheme: dark)').matches;
				const isDark = saved === 'dark' || (!saved && prefersDark);
				if (isDark) {
					document.documentElement.classList.add('dark');
					set('dark');
				}
			} catch { /* ignore */ }
		}
	};
}

export const theme = createThemeStore();

// ─── Derived Stores ────────────────────────

/** Products filtered by search, category, stock status, then sorted */
export const filteredProducts = derived(
	[products, searchQuery, selectedCategoryId, sortBy, stockFilter],
	([$products, $search, $categoryId, $sortBy, $stockFilter]) => {
		let result = $products;

		// Text search
		if ($search) {
			const q = $search.toLowerCase();
			result = result.filter(
				(p) => p.name.toLowerCase().includes(q) || p.barcode?.toLowerCase().includes(q)
			);
		}

		// Category filter
		if ($categoryId) {
			result = result.filter((p) => p.category?.id === $categoryId);
		}

		// Stock status filter
		if ($stockFilter === 'low') {
			result = result.filter((p) => p.min_stock_amount > 0 && p.total_stock <= p.min_stock_amount && p.total_stock > 0);
		} else if ($stockFilter === 'out') {
			result = result.filter((p) => p.total_stock === 0);
		} else if ($stockFilter === 'ok') {
			result = result.filter((p) => p.min_stock_amount === 0 || p.total_stock > p.min_stock_amount);
		}

		// Sort
		result = [...result].sort((a, b) => {
			switch ($sortBy) {
				case 'stock-asc': return a.total_stock - b.total_stock;
				case 'stock-desc': return b.total_stock - a.total_stock;
				case 'category': return (a.category?.name ?? 'zzz').localeCompare(b.category?.name ?? 'zzz');
				default: return a.name.localeCompare(b.name);
			}
		});

		return result;
	}
);

/** Products with low stock */
export const lowStockProducts = derived(products, ($products) =>
	$products.filter((p) => p.total_stock <= p.min_stock_amount && p.min_stock_amount > 0)
);

/** Stock entries expiring within 7 days */
export const expiringEntries = derived(stockEntries, ($entries) => {
	const now = new Date();
	const weekFromNow = new Date(now.getTime() + 7 * 24 * 60 * 60 * 1000);
	return $entries.filter((e) => {
		if (!e.best_before_date) return false;
		const expDate = new Date(e.best_before_date);
		return expDate <= weekFromNow;
	});
});

// ─── Toast Helper ──────────────────────────

let toastTimeout: ReturnType<typeof setTimeout>;

export function showToast(text: string, type: 'success' | 'error' | 'info' = 'success') {
	clearTimeout(toastTimeout);
	toastMessage.set({ text, type });
	toastTimeout = setTimeout(() => toastMessage.set(null), 3000);
}
