import type {Config} from '@docusaurus/types';
import {themes as prismThemes} from 'prism-react-renderer';

const {
  RELEASE_TAG = 'dev',
  COMMIT_SHA = 'local',
  BUILD_DATE = '',
  GITHUB_REPO_URL = '',
  SITE_URL = 'http://localhost:3000',
  BASE_URL = '/',
  SITE_TITLE = 'KNIFE Starter',
} = process.env;

const commitLink =
  GITHUB_REPO_URL && COMMIT_SHA ? `${GITHUB_REPO_URL}/commit/${COMMIT_SHA}` : '';

const config: Config = {
  title: SITE_TITLE,
  url: SITE_URL,
  baseUrl: BASE_URL,
  deploymentBranch: 'gh-pages',
  favicon: 'img/favicon.ico',

  // i18n vypnuté – SK/EN riešené cez adresárovú štruktúru docs/sk/ + docs/en/
  // Bez tohto bloku Docusaurus nerobí locale prefix logiku (/en/sk/... problém)
  // Ak bude potrebné, vrátime sa k i18n refaktoru s Hugo-style štruktúrou.

  presets: [
    [
      'classic',
      {
        docs: {
          path: 'docs',
          routeBasePath: '/',
          sidebarPath: require.resolve('./sidebars.ts'),
          includeCurrentVersion: true,
          editCurrentVersion: false,
          tagsBasePath: 'doc-tags',
        },
        blog: false,
        theme: { customCss: require.resolve('./src/css/custom.css') },
      },
    ],
  ],

  themes: ['@docusaurus/theme-mermaid'],

  plugins: [
    [
      require.resolve('@easyops-cn/docusaurus-search-local'),
      {
        hashed: true,
        language: ['en'],
        indexDocs: true,
        indexBlog: false,
        indexPages: true,
        docsRouteBasePath: '/',
      },
    ],
  ],

  themeConfig: {
    mermaid: {
      theme: { light: 'neutral', dark: 'neutral' },
    },
    metadata: [
      { property: 'og:type', content: 'website' },
      { property: 'og:site_name', content: SITE_TITLE },
      { name: 'twitter:card', content: 'summary_large_image' },
    ],
    docs: {
      sidebar: {
        hideable: true,
        autoCollapseCategories: false,
      },
    },
    navbar: {
      title: SITE_TITLE,
      logo: {
        alt: 'KNIFE',
        src: 'img/logo.png',
        srcDark: 'img/logo-dark.png',
        target: '_self',
        href: '/',
      },
        items: [
          { href: '/sk/zacni-tu/', label: '🚀 Začni tu', position: 'left' },
          { href: '/sk/knifes/', label: '🔪 KNIFE', position: 'left' },
          { href: '/en/knifes/', label: '🔪 KNIFE (EN)', position: 'left' },
          { href: '/sk/courses/', label: '🎓 Kurzy', position: 'left' },
          { href: '/sk/7Ds/', label: '🧭 7Ds', position: 'left' },
          { href: '/sk/sdlc/', label: '⚙️ SDLC', position: 'left' },
          { href: '/sk/q12/', label: '📐 Q12', position: 'left' },
          { href: '/sk/dennik', label: '📔 Denník', position: 'left' },
          { href: '/doc-tags', label: 'Tags', position: 'right' },
          {
            href: commitLink || '#',
            label: `Release ${RELEASE_TAG} • ${COMMIT_SHA}`,
            position: 'right',
          },
        ],
      },

   // announcementBar: {
   //   id: 'build_info',
   //   content: commitLink
   //     ? `🔖 <strong>Release:</strong> ${RELEASE_TAG} &nbsp;•&nbsp; <strong>Commit:</strong> <a href="${commitLink}" target="_blank" rel="noopener noreferrer">${COMMIT_SHA}</a> &nbsp;•&nbsp; <strong>Build:</strong> ${BUILD_DATE}`
   //     : `🔖 <strong>Release:</strong> ${RELEASE_TAG} &nbsp;•&nbsp; <strong>Commit:</strong> ${COMMIT_SHA} &nbsp;•&nbsp; <strong>Build:</strong> ${BUILD_DATE}`,
   //   backgroundColor: '#f7f70aff',
   //   textColor: '#091E42',
   //   isCloseable: true,
   // },

    footer: {
      style: 'dark',
      copyright: `
  <div style="text-align:center;">
    © ${new Date().getFullYear()} ${SITE_TITLE}<br/>
    Platforma KNIFE: Roman Kazička · autor obsahu je uvedený pri zázname<br/>
    🔖 Release: <strong>${RELEASE_TAG}</strong><br/>
    💡 Commit: <code>${COMMIT_SHA}</code><br/>
    🕒 Build: ${BUILD_DATE}
  </div>
`,
    },

    prism: {
      theme: prismThemes.github,
      darkTheme: prismThemes.dracula,
    },
  },

  markdown: {
    mermaid: true,
    hooks: {
      onBrokenMarkdownImages: 'ignore',
    },
  },

  future: {
    
    faster: false,
  },
};

export default config;