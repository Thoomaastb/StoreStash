<!--
  StoreStash — ProductCard
  Compact product display with stock level indicator.
-->
<script lang="ts">
	import type { ProductListItem } from '$types';

	export let product: ProductListItem;

	$: isLowStock = product.min_stock_amount > 0 && product.total_stock <= product.min_stock_amount;
	$: stockColor = isLowStock
		? 'text-accent-danger'
		: product.total_stock > 0
			? 'text-accent-fresh dark:text-green-400'
			: 'text-surface-400';
</script>

<a
	href="/products/{product.id}"
	class="card px-4 py-3.5 flex items-center gap-3.5 active:scale-[0.98] transition-transform duration-100"
>
	<!-- Category color dot -->
	<div
		class="w-10 h-10 rounded-2xl flex items-center justify-center shrink-0
		       {product.category?.color ? '' : 'bg-surface-100 dark:bg-surface-800'}"
		style={product.category?.color ? `background-color: ${product.category.color}22` : ''}
	>
		<span class="text-lg">
			{product.category?.icon ?? '📦'}
		</span>
	</div>

	<!-- Product info -->
	<div class="flex-1 min-w-0">
		<p class="font-medium text-sm truncate">{product.name}</p>
		{#if product.category}
			<p class="text-xs text-surface-500 truncate">{product.category.name}</p>
		{/if}
	</div>

	<!-- Stock amount -->
	<div class="text-right shrink-0">
		<p class="font-display font-semibold tabular-nums {stockColor}">
			{product.total_stock}
		</p>
		<p class="text-[10px] text-surface-400 uppercase tracking-wider">
			{product.default_quantity_unit}
		</p>
	</div>
</a>
