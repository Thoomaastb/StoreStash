<!--
  StoreStash — Root Layout
  Wraps all pages with BottomNav and Toast.
-->
<script lang="ts">
	import '../app.css';
	import BottomNav from '$components/layout/BottomNav.svelte';
	import Toast from '$components/ui/Toast.svelte';
	import { theme } from '$stores';
	import { colorTheme } from '$stores/themes';
	import { onMount } from 'svelte';

	onMount(() => {
		theme.init();
		colorTheme.init();
	});
</script>

<div class="min-h-screen min-h-[100dvh] flex flex-col">
	<slot />
	<BottomNav />
	<Toast />
</div>
