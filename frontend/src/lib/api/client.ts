/**
 * StoreStash — API Client
 * Typed fetch wrapper for the FastAPI backend.
 * Uses relative URLs — all /api/* requests are proxied by Nginx to the backend.
 */

const API = '/api/v1';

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
		add: (data: StockEntryCreate) => {
			// Clean payload: ensure numbers, remove empty optional fields
			const payload: Record<string, any> = {
				product_id: data.product_id,
				location_id: data.location_id,
				amount: Number(data.amount) || 1,
			};
			if (data.best_before_date) payload.best_before_date = data.best_before_date;
			if (data.purchased_date) payload.purchased_date = data.purchased_date;
			if (data.price !== undefined && data.price !== null && String(data.price) !== '') payload.price = Number(data.price);
			if (data.note) payload.note = data.note;
			return request<StockEntry>('/stock', { method: 'POST', body: JSON.stringify(payload) });
		},
		consume: (data: StockConsumeRequest) => {
			const payload: Record<string, any> = {
				stock_entry_id: data.stock_entry_id,
				amount: Number(data.amount) || 1,
			};
			if (data.spoiled) payload.spoiled = true;
			if (data.note) payload.note = data.note;
			return request<StockEntry | null>('/stock/consume', { method: 'POST', body: JSON.stringify(payload) });
		},
		transfer: (data: StockTransferRequest) => {
			const payload: Record<string, any> = {
				stock_entry_id: data.stock_entry_id,
				target_location_id: data.target_location_id,
			};
			if (data.amount !== undefined && data.amount !== null) payload.amount = Number(data.amount);
			if (data.note) payload.note = data.note;
			return request<StockEntry>('/stock/transfer', { method: 'POST', body: JSON.stringify(payload) });
		},
		expiring: (days = 7) => request<StockEntry[]>(`/stock/expiring?days=${days}`),
		log: (productId?: string, limit = 50) => {
			const query = new URLSearchParams({ limit: String(limit) });
			if (productId) query.set('product_id', productId);
			return request<StockLog[]>(`/stock/log?${query}`);
		},
		avgPrice: (productId: string) =>
			request<{ product_id: string; avg_price: number | null }>(`/stock/avg-price/${productId}`),
	},

	// Barcode
	barcode: {
		lookup: (code: string) =>
			request<{
				barcode: string;
				found: boolean;
				name: string;
				brand: string;
				categories: string[];
				image_url: string;
				quantity: string;
				nutriscore: string;
			}>(`/barcode/${encodeURIComponent(code)}`),
	},
};

export { ApiError };
