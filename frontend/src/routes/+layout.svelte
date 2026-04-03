<!--
  StoreStash — Root Layout
  Auth guard, BottomNav, Toast.
-->
<script lang="ts">
	import '../app.css';
	import { page } from '$app/stores';
	import { goto } from '$app/navigation';
	import BottomNav from '$components/layout/BottomNav.svelte';
	import Toast from '$components/ui/Toast.svelte';
	import { theme } from '$stores';
	import { colorTheme } from '$stores/themes';
	import { locale } from '$lib/i18n';
	import { deviceSession } from '$stores/device';
	import { onMount } from 'svelte';

	let authChecked = false;
	let authenticated = false;
	let authEnabled = false; // Default false until confirmed by backend

	// Pages that don't require auth
	const publicPaths = ['/login', '/setup'];

	$: currentPath = $page.url.pathname;
	$: isPublicPage = publicPaths.some(p => currentPath.startsWith(p));
	$: showChrome = authChecked && !isPublicPage;

	onMount(async () => {
		theme.init();
		colorTheme.init();
		locale.init();
		deviceSession.init();

		// Check auth status
		try {
			const res = await fetch('/api/v1/auth/status');
			if (res.ok) {
				const data = await res.json();
				authEnabled = data.auth_enabled;
				authenticated = data.authenticated;

				if (data.auth_enabled) {
					if (data.setup_required && currentPath !== '/setup') {
						goto('/setup');
						authChecked = true;
						return;
					}
					if (!data.authenticated && !isPublicPage) {
						goto('/login');
						authChecked = true;
						return;
					}
				}
			}
		} catch {
			// Backend unreachable or no auth endpoint — show app normally
			authEnabled = false;
			authenticated = false;
		}
		authChecked = true;
	});
</script>

{#if !authChecked}
	<!-- Auth check loading -->
	<div class="min-h-screen min-h-[100dvh] flex items-center justify-center bg-surface-50 dark:bg-surface-950">
		<div class="text-center">
			<img src="/assets/logo-transparent.png" alt="StoreStash" class="w-16 h-16 rounded-2xl mx-auto mb-4 animate-pulse" />
			<p class="text-sm text-surface-500">Laden…</p>
		</div>
	</div>
{:else}
	<div class="min-h-screen min-h-[100dvh] flex flex-col">
		<slot />
		{#if showChrome}
			<BottomNav />
		{/if}
		<Toast />
	</div>
{/if}
