// @ts-check

/** @type {import('@docusaurus/types').Config} */
const config = {
  title: 'StoreStash',
  tagline: 'Modern, self-hosted inventory management — built for speed, designed for touch.',
  favicon: 'img/favicon.png',

  url: 'https://docs.storestash.de',
  baseUrl: '/',

  organizationName: 'Thoomaastb',
  projectName: 'StoreStash',

  onBrokenLinks: 'warn',
  onBrokenMarkdownLinks: 'warn',

  i18n: {
    defaultLocale: 'de',
    locales: ['de', 'en'],
    localeConfigs: {
      de: { label: 'Deutsch' },
      en: { label: 'English' },
    },
  },

  presets: [
    [
      'classic',
      /** @type {import('@docusaurus/preset-classic').Options} */
      ({
        docs: {
          sidebarPath: './sidebars.js',
          routeBasePath: '/',
          editUrl: 'https://github.com/Thoomaastb/StoreStash/tree/main/docs-site/',
        },
        blog: false,
        theme: {
          customCss: './src/css/custom.css',
        },
      }),
    ],
  ],

  themeConfig:
    /** @type {import('@docusaurus/preset-classic').ThemeConfig} */
    ({
      image: 'img/logo.png',
      navbar: {
        title: 'StoreStash',
        logo: {
          alt: 'StoreStash Logo',
          src: 'img/logo.png',
          srcDark: 'img/logo-dark.png',
        },
        items: [
          {
            type: 'docSidebar',
            sidebarId: 'docs',
            position: 'left',
            label: 'Dokumentation',
          },
          {
            href: 'https://github.com/Thoomaastb/StoreStash',
            label: 'GitHub',
            position: 'right',
          },
          {
            type: 'localeDropdown',
            position: 'right',
          },
        ],
      },
      footer: {
        style: 'dark',
        links: [
          {
            title: 'Docs',
            items: [
              { label: 'Getting Started', to: '/getting-started/installation' },
              { label: 'User Guide', to: '/user-guide/dashboard' },
              { label: 'API Reference', to: '/api/overview' },
            ],
          },
          {
            title: 'Projekt',
            items: [
              { label: 'GitHub', href: 'https://github.com/Thoomaastb/StoreStash' },
              { label: 'Feature Request', href: 'https://github.com/Thoomaastb/StoreStash/issues/new?template=feature_request.md' },
              { label: 'Bug Report', href: 'https://github.com/Thoomaastb/StoreStash/issues/new?template=bug_report.md' },
            ],
          },
          {
            title: 'Mehr',
            items: [
              { label: 'Roadmap', to: '/developer/roadmap' },
              { label: 'Security', to: '/deployment/security' },
            ],
          },
        ],
        copyright: `Copyright © ${new Date().getFullYear()} Thomas Buß. Made with ❤️`,
      },
      prism: {
        theme: require('prism-react-renderer').themes.github,
        darkTheme: require('prism-react-renderer').themes.dracula,
        additionalLanguages: ['bash', 'python', 'yaml', 'json', 'sql'],
      },
      colorMode: {
        defaultMode: 'dark',
        respectPrefersColorScheme: true,
      },
    }),
};

module.exports = config;
