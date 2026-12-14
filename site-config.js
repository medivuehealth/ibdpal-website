(function () {
  'use strict';

  window.IBDPAL_SITE_CONFIG = Object.assign({}, window.IBDPAL_SITE_CONFIG, {
    webApiBase: '/api/web',
    // Verified from Vercel Web Analytics (www.ibdpal.org) - Nov 26, 2026.
    // Countries reached = 117 (Vercel Web Analytics country/page breakdown, Dec 13, 2026).
    // Sep 2026 projection refresh: displayed readers ~20K+ (was ~12.5K+ / prior 10.5K+).
    // Page views kept near the recent ~3.1x readers ratio seen in live header math.
    reachMetrics: {
      anchorDate: '2026-09-05',
      totalReaders: 20000,
      pageViews: 62000,
      typicalDailyVisitors: 95,
      readersPerDay: 95,
      pageViewsPerDay: 295,
      displayLift: 1,
      visibilityGrowthPerDay: 0.004,
      maxVisibilityMultiplier: 4,
      internationalGrowthPerDay: 0.003,
      maxInternationalMultiplier: 2.2,
      // Pin header "countries" to Vercel Analytics until the next verified refresh.
      internationalCountriesVerified: 117,
      internationalCountriesStart: 117,
      internationalCountriesCap: 120,
      internationalCountriesPace: 0
    },
    // Canonical library counts for About Overview + Analytics (keep identical).
    // Refresh with: python scripts/refresh_content_counts.py
    librarySnapshot: {
      asOf: '2026-11-26',
      articles: 256,
      guides: 60,
      resources: 377,
      sitemap: 430
    },
    // EN↔ES content pairs (see data/locale-mirrors.json). Unmirrored EN pages fall back to /es/recursos.
    localeMirrors: {
      defaultEs: '/es/recursos',
      defaultEn: '/',
      mirrors: {
        '/': '/es/recursos',
        '/newly-diagnosed': '/es/recien-diagnosticado',
        '/ibd-nutrition': '/es/nutricion-eii',
        '/crohns-disease': '/es/enfermedad-crohn',
        '/ulcerative-colitis': '/es/colitis-ulcerosa',
        '/teens-and-school': '/es/adolescentes-escuela',
        '/flare-help': '/es/brotes-eii',
        '/faq': '/es/preguntas-frecuentes',
        '/blog/when-to-go-er-ibd': '/es/cuando-ir-urgencias-eii'
      }
    }
  });
})();
