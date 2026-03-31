/**
 * StoreStash — API Client
 * Typed fetch wrapper for the FastAPI backend.
 */

import { env } from '$env/dynamic/public';

const BASE_URL = env.PUBLIC_API_URL ?? '';
const API = `${BASE_URL}/api/v1`;

class ApiError extends Error {
	status: number;
	detail: string;

	constructor(status: number, detail: string) {
		super(detail);
		this.status = status;
		this.detail = detail;
		this.name = 'ApiError';
	}
}

async function request<T>(path: string, options: RequestInit = {}): Promise<T> {
	const url = `${API}${path}`;
	const res = await fetch(url, {
		...options,
		headers: {
			'Content-Type': 'application/json',
			...options.headers
		}
	});

	if (!res.ok) {
		const body = await res.json().catch(() => ({ detail: res.statusText }));
		throw new ApiError(res.status, body.detail ?? 'Unknown error');
	}

	// 204 No Content
	if (res.status === 204) return undefined as T;

	return res.json();
}

// ─── Typed API Methods ─────────────────────

import type {
	Category, CategoryCreate,
	Location, LocationCreate,
	Product, ProductCreate, ProductListItem,
	StockEntry, StockEntryCreate,
	StockConsumeRequest, StockTransferRequest,
	StockLog, PaginatedResponse
} from '$types';

export const api = {
	// Categories
	categories: {
		list: () => request<Category[]>('/categories'),
		get: (id: string) => request<Category>(`/categories/${id}`),
		create: (data: CategoryCreate) =>
			request<Category>('/categories', { method: 'POST', body: JSON.stringify(data) }),
		update: (id: string, data: Partial<CategoryCreate>) =>
			request<Category>(`/categories/${id}`, { method: 'PATCH', body: JSON.stringify(data) }),
		delete: (id: string) =>
			request<void>(`/categories/${id}`, { method: 'DELETE' }),
	},

	// Locations
	locations: {
		list: () => request<Location[]>('/locations'),
		get: (id: string) => request<Location>(`/locations/${id}`),
		create: (data: LocationCreate) =>
			request<Location>('/locations', { method: 'POST', body: JSON.stringify(data) }),
		update: (id: string, data: Partial<LocationCreate>) =>
			request<Location>(`/locations/${id}`, { method: 'PATCH', body: JSON.stringify(data) }),
		delete: (id: string) =>
			request<void>(`/locations/${id}`, { method: 'DELETE' }),
	},

	// Products
	products: {
		list: (params?: { search?: string; category_id?: string; page?: number }) => {
			const query = new URLSearchParams();
			if (params?.search) query.set('search', params.search);
			if (params?.category_id) query.set('category_id', params.category_id);
			if (params?.page) query.set('page', String(params.page));
			const qs = query.toString();
			return request<PaginatedResponse<ProductListItem>>(`/products${qs ? '?' + qs : ''}`);
		},
		get: (id: string) => request<Product>(`/products/${id}`),
		create: (data: ProductCreate) =>
			request<Product>('/products', { method: 'POST', body: JSON.stringify(data) }),
		update: (id: string, data: Partial<ProductCreate>) =>
			request<Product>(`/products/${id}`, { method: 'PATCH', body: JSON.stringify(data) }),
		delete: (id: string) =>
			request<void>(`/products/${id}`, { method: 'DELETE' }),
	},

	// Stock
	stock: {
		list: (params?: { product_id?: string; location_id?: string; expiring_days?: number }) => {
			const query = new URLSearchParams();
			if (params?.product_id) query.set('product_id', params.product_id);
			if (params?.location_id) query.set('location_id', params.location_id);
			if (params?.expiring_days !== undefined) query.set('expiring_days', String(params.expiring_days));
			const qs = query.toString();
			return request<StockEntry[]>(`/stock${qs ? '?' + qs : ''}`);
		},
		add: (data: StockEntryCreate) =>
			request<StockEntry>('/stock', { method: 'POST', body: JSON.stringify(data) }),
		consume: (data: StockConsumeRequest) =>
			request<StockEntry | null>('/stock/consume', { method: 'POST', body: JSON.stringify(data) }),
		transfer: (data: StockTransferRequest) =>
			request<StockEntry>('/stock/transfer', { method: 'POST', body: JSON.stringify(data) }),
		expiring: (days = 7) => request<StockEntry[]>(`/stock/expiring?days=${days}`),
		log: (productId?: string, limit = 50) => {
			const query = new URLSearchParams({ limit: String(limit) });
			if (productId) query.set('product_id', productId);
			return request<StockLog[]>(`/stock/log?${query}`);
		},
	},
};

export { ApiError };
