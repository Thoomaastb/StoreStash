/** @type {import('@docusaurus/plugin-content-docs').SidebarsConfig} */
const sidebars = {
  docs: [
    'intro',
    {
      type: 'category',
      label: '🚀 Getting Started',
      collapsed: false,
      items: [
        'getting-started/installation',
        'getting-started/configuration',
        'getting-started/first-steps',
        'getting-started/pwa',
      ],
    },
    {
      type: 'category',
      label: '📱 User Guide',
      items: [
        'user-guide/dashboard',
        'user-guide/products',
        'user-guide/stock',
        'user-guide/barcode-scanner',
        'user-guide/locations',
        'user-guide/categories',
        'user-guide/settings',
        'user-guide/themes',
      ],
    },
    {
      type: 'category',
      label: '🔌 API Reference',
      items: [
        'api/overview',
        'api/products',
        'api/stock',
        'api/categories',
        'api/locations',
        'api/barcode',
      ],
    },
    {
      type: 'category',
      label: '🛠️ Developer Guide',
      items: [
        'developer/architecture',
        'developer/tech-stack',
        'developer/contributing',
        'developer/roadmap',
        'developer/i18n',
      ],
    },
    {
      type: 'category',
      label: '🔒 Deployment & Security',
      items: [
        'deployment/production',
        'deployment/security',
        'deployment/backup',
        'deployment/updates',
      ],
    },
  ],
};

module.exports = sidebars;
