/**
 * StoreStash — Shared TypeScript Types
 * Mirrors backend Pydantic schemas.
 */

export interface Category {
	id: string;
	name: string;
	description?: string | null;
	icon?: string | null;
	color?: string | null;
	sort_order: number;
	created_at: string;
	updated_at: string;
}

export interface Location {
	id: string;
	name: string;
	description?: string | null;
	icon?: string | null;
	is_freezer: boolean;
	sort_order: number;
	created_at: string;
	updated_at: string;
}

export interface Product {
	id: string;
	name: string;
	description?: string | null;
	barcode?: string | null;
	category_id?: string | null;
	default_location_id?: string | null;
	min_stock_amount: number;
	default_quantity_unit: string;
	default_best_before_days?: number | null;
	created_at: string;
	updated_at: string;
	category?: Category | null;
}

export interface ProductListItem {
	id: string;
	name: string;
	barcode?: string | null;
	category?: Category | null;
	default_quantity_unit: string;
	min_stock_amount: number;
	is_favorite: boolean;
	total_stock: number;
}

export interface StockEntry {
	id: string;
	product_id: string;
	location_id: string;
	amount: number;
	best_before_date?: string | null;
	purchased_date?: string | null;
	price?: number | null;
	note?: string | null;
	opened: boolean;
	created_at: string;
	updated_at: string;
	product?: Product | null;
	location?: Location | null;
}

export interface StockLog {
	id: string;
	product_id: string;
	stock_entry_id?: string | null;
	action: 'add' | 'consume' | 'transfer' | 'adjust' | 'spoiled';
	amount: number;
	location_id?: string | null;
	note?: string | null;
	created_at: string;
}

export interface PaginatedResponse<T> {
	items: T[];
	total: number;
	page: number;
	page_size: number;
	pages: number;
}

// ─── Request Types ─────────────────────────

export interface CategoryCreate {
	name: string;
	description?: string;
	icon?: string;
	color?: string;
	sort_order?: number;
}

export interface LocationCreate {
	name: string;
	description?: string;
	icon?: string;
	is_freezer?: boolean;
	sort_order?: number;
}

export interface ProductCreate {
	name: string;
	description?: string;
	barcode?: string;
	category_id?: string;
	default_location_id?: string;
	min_stock_amount?: number;
	default_quantity_unit?: string;
	default_best_before_days?: number;
}

export interface StockEntryCreate {
	product_id: string;
	location_id: string;
	amount: number;
	best_before_date?: string;
	purchased_date?: string;
	price?: number;
	note?: string;
}

export interface StockConsumeRequest {
	stock_entry_id: string;
	amount: number;
	spoiled?: boolean;
	note?: string;
}

export interface StockTransferRequest {
	stock_entry_id: string;
	target_location_id: string;
	amount?: number;
	note?: string;
}
