<!--
  StoreStash — BarcodeScanner
  Camera-based barcode scanning using html5-qrcode.
  Emits 'scan' event with the barcode string.
-->
<script lang="ts">
	import { onMount, onDestroy, createEventDispatcher } from 'svelte';

	const dispatch = createEventDispatcher<{ scan: string; error: string }>();

	export let active = false;

	let scanner: any = null;
	let container: HTMLDivElement;
	let scanning = false;
	let cameraError = '';

	$: if (active && container && !scanning) {
		startScanner();
	}
	$: if (!active && scanning) {
		stopScanner();
	}

	async function startScanner() {
		cameraError = '';
		try {
			// Dynamic import — html5-qrcode must be installed as dependency
			const { Html5Qrcode } = await import('html5-qrcode');

			scanner = new Html5Qrcode(container.id);
			scanning = true;

			await scanner.start(
				{ facingMode: 'environment' },
				{
					fps: 10,
					qrbox: { width: 250, height: 100 },
					aspectRatio: 1.5,
					disableFlip: false,
				},
				(decodedText: string) => {
					// Barcode found — emit and stop
					dispatch('scan', decodedText);
					stopScanner();
				},
				() => {
					// QR code not found in frame — ignore, keep scanning
				}
			);
		} catch (err: any) {
			cameraError = err?.message || 'Kamera konnte nicht gestartet werden';
			dispatch('error', cameraError);
			scanning = false;
		}
	}

	async function stopScanner() {
		if (scanner && scanning) {
			try {
				await scanner.stop();
				scanner.clear();
			} catch { /* ignore */ }
		}
		scanning = false;
	}

	onDestroy(() => {
		stopScanner();
	});
</script>

<div class="relative">
	<div
		id="storestash-scanner"
		bind:this={container}
		class="w-full rounded-2xl overflow-hidden bg-black min-h-[200px]"
	></div>

	{#if cameraError}
		<div class="absolute inset-0 flex flex-col items-center justify-center bg-surface-900/90 rounded-2xl p-4 text-center">
			<svg xmlns="http://www.w3.org/2000/svg" width="32" height="32" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" class="text-accent-danger mb-2">
				<path d="m21.73 18-8-14a2 2 0 0 0-3.48 0l-8 14A2 2 0 0 0 4 21h16a2 2 0 0 0 1.73-3Z"/>
				<path d="M12 9v4"/><path d="M12 17h.01"/>
			</svg>
			<p class="text-sm text-white mb-1">Kamera nicht verfügbar</p>
			<p class="text-xs text-surface-400">{cameraError}</p>
		</div>
	{/if}

	{#if scanning && !cameraError}
		<div class="absolute bottom-2 left-0 right-0 text-center">
			<span class="text-xs text-white/80 bg-black/50 px-3 py-1 rounded-full">
				Barcode in den Rahmen halten…
			</span>
		</div>
	{/if}
</div>
