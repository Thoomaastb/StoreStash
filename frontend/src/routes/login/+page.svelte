<!--
  StoreStash — Login
  Username/password authentication.
-->
<script lang="ts">
	import { goto } from '$app/navigation';
	import { showToast } from '$stores';

	let username = '';
	let password = '';
	let loading = false;
	let error = '';

	async function login() {
		if (!username || !password) return;
		loading = true;
		error = '';
		try {
			const res = await fetch('/api/v1/auth/login', {
				method: 'POST',
				headers: { 'Content-Type': 'application/json' },
				body: JSON.stringify({ username, password }),
			});
			if (!res.ok) {
				error = res.status === 401 ? 'Benutzername oder Passwort falsch' : 'Anmeldung fehlgeschlagen';
				return;
			}
			const data = await res.json();
			showToast(`Willkommen, ${data.username}!`, 'success');
			goto('/');
		} catch {
			error = 'Verbindungsfehler';
		} finally {
			loading = false;
		}
	}

	function handleKeydown(e: KeyboardEvent) {
		if (e.key === 'Enter') login();
	}
</script>

<svelte:head>
	<title>Anmelden — StoreStash</title>
</svelte:head>

<main class="min-h-screen min-h-[100dvh] flex items-center justify-center px-6 py-12 bg-surface-50 dark:bg-surface-950">
	<div class="w-full max-w-sm">
		<!-- Logo -->
		<div class="text-center mb-8">
			<img src="/assets/logo-transparent.png" alt="StoreStash" class="w-20 h-20 rounded-3xl shadow-soft mx-auto mb-4" />
			<h1 class="font-display text-2xl font-bold">StoreStash</h1>
			<p class="text-sm text-surface-500 mt-1">Bitte anmelden</p>
		</div>

		<div class="flex flex-col gap-4 animate-fade-in" on:keydown={handleKeydown}>
			<div>
				<label class="text-xs text-surface-500 mb-1 block px-1">Benutzername</label>
				<input
					bind:value={username}
					placeholder="Benutzername"
					class="input"
					autofocus
					autocomplete="username"
				/>
			</div>

			<div>
				<label class="text-xs text-surface-500 mb-1 block px-1">Passwort</label>
				<input
					bind:value={password}
					type="password"
					placeholder="Passwort"
					class="input"
					autocomplete="current-password"
				/>
			</div>

			{#if error}
				<div class="bg-accent-danger/10 text-accent-danger text-sm rounded-xl px-4 py-2.5 text-center">
					{error}
				</div>
			{/if}

			<button
				on:click={login}
				disabled={!username || !password || loading}
				class="btn-primary mt-1"
			>
				{loading ? 'Anmelden…' : 'Anmelden'}
			</button>
		</div>

		<!-- Footer -->
		<p class="text-center text-xs text-surface-400 mt-8">
			Made with <span class="text-accent-danger">♥</span> by Thomas Buß
		</p>
	</div>
</main>
