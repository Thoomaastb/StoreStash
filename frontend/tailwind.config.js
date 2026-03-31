/** @type {import('tailwindcss').Config} */
export default {
	content: ['./src/**/*.{html,js,svelte,ts}'],
	darkMode: 'class',
	theme: {
		extend: {
			colors: {
				// StoreStash brand palette — warm, organic tones
				brand: {
					50: '#faf7f2',
					100: '#f3ede3',
					200: '#e6d9c5',
					300: '#d4bea0',
					400: '#c1a07a',
					500: '#b38a5e',
					600: '#a67652',
					700: '#8a5f45',
					800: '#714e3c',
					900: '#5d4134',
					950: '#31211a',
				},
				surface: {
					0: '#ffffff',
					50: '#fafaf9',
					100: '#f5f5f4',
					200: '#e7e5e4',
					300: '#d6d3d1',
					400: '#a8a29e',
					500: '#78716c',
					600: '#57534e',
					700: '#44403c',
					800: '#292524',
					900: '#1c1917',
					950: '#0c0a09',
				},
				accent: {
					fresh: '#4ade80',    // green — fresh items
					warning: '#fb923c',  // orange — expiring soon
					danger: '#f87171',   // red — expired
					info: '#60a5fa',     // blue — informational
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
