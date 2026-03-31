<!--
  StoreStash — Toast
  Animated notification overlay.
-->
<script lang="ts">
	import { toastMessage } from '$stores';

	const typeStyles = {
		success: 'bg-accent-fresh/90 text-green-950',
		error: 'bg-accent-danger/90 text-red-950',
		info: 'bg-accent-info/90 text-blue-950',
	};
</script>

{#if $toastMessage}
	<div
		class="fixed top-6 left-1/2 -translate-x-1/2 z-[60] animate-slide-down"
		role="alert"
	>
		<div
			class="px-5 py-3 rounded-2xl backdrop-blur-sm shadow-elevated font-medium text-sm
			       {typeStyles[$toastMessage.type]}"
		>
			{$toastMessage.text}
		</div>
	</div>
{/if}
