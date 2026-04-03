<!--
  StoreStash — Setup Wizard
  First-run page to create the admin account.
  Only accessible when no users exist.
-->
<script lang="ts">
	import { goto } from '$app/navigation';
	import { showToast } from '$stores';

	let step = 1;
	let username = '';
	let password = '';
	let passwordConfirm = '';
	let displayName = '';
	let saving = false;
	let error = '';

	$: passwordMatch = password === passwordConfirm;
	$: passwordStrong = password.length >= 12;
	$: canSubmit = username.length >= 3 && passwordStrong && passwordMatch && !saving;

	async function submit() {
		if (!canSubmit) return;
		saving = true;
		error = '';
		try {
			const res = await fetch('/api/v1/auth/setup', {
				method: 'POST',
				headers: { 'Content-Type': 'application/json' },
				body: JSON.stringify({
					username,
					password,
					display_name: displayName || undefined,
					language: 'de',
				}),
			});
			if (!res.ok) {
				const data = await res.json().catch(() => ({ detail: 'Fehler' }));
				error = data.detail || 'Setup fehlgeschlagen';
				return;
			}
			showToast('Willkommen bei StoreStash!', 'success');
			goto('/');
		} catch {
			error = 'Verbindungsfehler';
		} finally {
			saving = false;
		}
	}
</script>

<svelte:head>
	<title>Setup — StoreStash</title>
</svelte:head>

<main class="min-h-screen min-h-[100dvh] flex items-center justify-center px-6 py-12 bg-surface-50 dark:bg-surface-950">
	<div class="w-full max-w-sm">
		<!-- Logo -->
		<div class="text-center mb-8">
			<img src="/assets/logo-transparent.png" alt="StoreStash" class="w-20 h-20 rounded-3xl shadow-soft mx-auto mb-4" />
			<h1 class="font-display text-2xl font-bold">StoreStash einrichten</h1>
			<p class="text-sm text-surface-500 mt-1">Erstelle deinen Admin-Account</p>
		</div>

		{#if step === 1}
			<!-- Step 1: Credentials -->
			<div class="flex flex-col gap-4 animate-fade-in">
				<div>
					<label class="text-xs text-surface-500 mb-1 block px-1">Benutzername *</label>
					<input
						bind:value={username}
						placeholder="admin"
						class="input"
						autofocus
						minlength="3"
					/>
					{#if username && username.length < 3}
						<p class="text-xs text-accent-danger mt-1 px-1">Mindestens 3 Zeichen</p>
					{/if}
				</div>

				<div>
					<label class="text-xs text-surface-500 mb-1 block px-1">Anzeigename (optional)</label>
					<input bind:value={displayName} placeholder="Thomas" class="input" />
				</div>

				<div>
					<label class="text-xs text-surface-500 mb-1 block px-1">Passwort *</label>
					<input
						bind:value={password}
						type="password"
						placeholder="Mindestens 12 Zeichen"
						class="input"
					/>
					{#if password}
						<div class="flex items-center gap-2 mt-1.5 px-1">
							<div class="flex-1 h-1.5 rounded-full bg-surface-200 dark:bg-surface-800 overflow-hidden">
								<div
									class="h-full rounded-full transition-all duration-300
									       {password.length >= 16 ? 'bg-accent-fresh w-full' :
									        password.length >= 12 ? 'bg-accent-warning w-3/4' :
									        password.length >= 8 ? 'bg-accent-danger w-1/2' : 'bg-accent-danger w-1/4'}"
								></div>
							</div>
							<span class="text-[10px] text-surface-400">
								{password.length >= 16 ? 'Stark' : password.length >= 12 ? 'OK' : 'Zu kurz'}
							</span>
						</div>
					{/if}
				</div>

				<div>
					<label class="text-xs text-surface-500 mb-1 block px-1">Passwort bestätigen *</label>
					<input
						bind:value={passwordConfirm}
						type="password"
						placeholder="Passwort wiederholen"
						class="input {passwordConfirm && !passwordMatch ? 'border-accent-danger' : ''}"
					/>
					{#if passwordConfirm && !passwordMatch}
						<p class="text-xs text-accent-danger mt-1 px-1">Passwörter stimmen nicht überein</p>
					{/if}
				</div>

				{#if error}
					<p class="text-sm text-accent-danger text-center">{error}</p>
				{/if}

				<button on:click={submit} disabled={!canSubmit} class="btn-primary mt-2">
					{saving ? 'Wird eingerichtet…' : 'StoreStash einrichten'}
				</button>
			</div>
		{/if}

		<!-- Footer -->
		<p class="text-center text-xs text-surface-400 mt-8">
			Made with <span class="text-accent-danger">♥</span> by Thomas Buß
		</p>
	</div>
</main>
