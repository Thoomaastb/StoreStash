/** @type {import('tailwindcss').Config} */
export default {
	content: ['./src/**/*.{html,js,svelte,ts}'],
	darkMode: 'class',
	theme: {
		extend: {
			colors: {
				// Dynamic theme colors via CSS variables
				brand: {
					50:  'var(--brand-50)',
					100: 'var(--brand-100)',
					200: 'var(--brand-200)',
					300: 'var(--brand-300)',
					400: 'var(--brand-400)',
					500: 'var(--brand-500)',
					600: 'var(--brand-600)',
					700: 'var(--brand-700)',
					800: 'var(--brand-800)',
					900: 'var(--brand-900)',
					950: 'var(--brand-950)',
				},
				surface: {
					0:   'var(--surface-0)',
					50:  'var(--surface-50)',
					100: 'var(--surface-100)',
					200: 'var(--surface-200)',
					300: 'var(--surface-300)',
					400: 'var(--surface-400)',
					500: 'var(--surface-500)',
					600: 'var(--surface-600)',
					700: 'var(--surface-700)',
					800: 'var(--surface-800)',
					900: 'var(--surface-900)',
					950: 'var(--surface-950)',
				},
				accent: {
					fresh: '#4ade80',
					warning: '#fb923c',
					danger: '#f87171',
					info: '#60a5fa',
				},
			},
			fontFamily: {
				sans: ['"DM Sans"', 'system-ui', '-apple-system', 'sans-serif'],
				display: ['"Outfit"', '"DM Sans"', 'system-ui', 'sans-serif'],
				mono: ['"JetBrains Mono"', 'ui-monospace', 'monospace'],
			},
			borderRadius: {
				'2xl': '1rem',
				'3xl': '1.25rem',
				'4xl': '1.5rem',
			},
			boxShadow: {
				'soft': '0 2px 15px -3px rgba(0, 0, 0, 0.07), 0 10px 20px -2px rgba(0, 0, 0, 0.04)',
				'card': '0 1px 3px rgba(0, 0, 0, 0.04), 0 1px 2px rgba(0, 0, 0, 0.06)',
				'elevated': '0 10px 40px -10px rgba(0, 0, 0, 0.1)',
			},
			animation: {
				'slide-up': 'slideUp 0.3s cubic-bezier(0.16, 1, 0.3, 1)',
				'slide-down': 'slideDown 0.3s cubic-bezier(0.16, 1, 0.3, 1)',
				'fade-in': 'fadeIn 0.2s ease-out',
				'scale-in': 'scaleIn 0.15s ease-out',
			},
			keyframes: {
				slideUp: {
					'0%': { transform: 'translateY(10px)', opacity: '0' },
					'100%': { transform: 'translateY(0)', opacity: '1' },
				},
				slideDown: {
					'0%': { transform: 'translateY(-10px)', opacity: '0' },
					'100%': { transform: 'translateY(0)', opacity: '1' },
				},
				fadeIn: {
					'0%': { opacity: '0' },
					'100%': { opacity: '1' },
				},
				scaleIn: {
					'0%': { transform: 'scale(0.95)', opacity: '0' },
					'100%': { transform: 'scale(1)', opacity: '1' },
				},
			},
		},
	},
	plugins: [],
};
