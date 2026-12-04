"""Shared HTML snippets for premium UI (resource toolbar, etc.)."""

RESOURCE_TOOLBAR_HTML = """
                    <div class="resource-library__toolbar resource-library__toolbar--premium">
                        <div class="resource-library__search-wrap">
                            <svg class="resource-library__search-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="M20 20l-3-3"/></svg>
                            <input type="search" class="resource-library__search" placeholder="Search dairy, gluten, flare, school…" aria-label="Search resources">
                        </div>
                        <div class="resource-library__pills" role="group" aria-label="Filter by category">
                            <button type="button" class="resource-pill is-active" data-category="">All</button>
                            <button type="button" class="resource-pill" data-category="getting-started">Getting started</button>
                            <button type="button" class="resource-pill" data-category="nutrition">Nutrition</button>
                            <button type="button" class="resource-pill" data-category="treatment">Treatment</button>
                            <button type="button" class="resource-pill" data-category="wellness">Wellness</button>
                            <button type="button" class="resource-pill" data-category="community">Community</button>
                            <button type="button" class="resource-pill" data-category="family">Family</button>
                            <button type="button" class="resource-pill" data-category="clinical">Clinical</button>
                        </div>
                        <select class="resource-library__filter sr-only" aria-hidden="true" tabindex="-1">
                            <option value="">All</option>
                            <option value="getting-started">Getting started</option>
                            <option value="community">Community</option>
                            <option value="nutrition">Nutrition</option>
                            <option value="wellness">Wellness</option>
                            <option value="treatment">Treatment</option>
                            <option value="family">Family</option>
                            <option value="clinical">Clinical</option>
                        </select>
                    </div>
                    <div class="resource-library__empty" hidden>
                        <svg class="resource-library__empty-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" aria-hidden="true"><path d="M21 21l-4.3-4.3M10.5 18a7.5 7.5 0 1 0 0-15 7.5 7.5 0 0 0 0 15z"/><path d="M8 10h5M8 13h3"/></svg>
                        <p class="resource-library__empty-title">No matches yet</p>
                        <p class="resource-library__empty-hint">Try <strong>dairy</strong>, <strong>gluten</strong>, <strong>immune</strong>, or clear your filters. Still stuck? <a href="/ask?from=resource_library" data-ask-with-search>Ask a question</a>.</p>
                    </div>
"""

BLOG_FILTER_PILLS_HTML = """
                    <div class="blog-index-toolbar" role="group" aria-label="Filter articles">
                        <button type="button" class="blog-pill is-active" data-blog-filter="">All topics</button>
                        <button type="button" class="blog-pill" data-blog-filter="nutrition">Nutrition</button>
                        <button type="button" class="blog-pill" data-blog-filter="autoimmune">Autoimmune</button>
                        <button type="button" class="blog-pill" data-blog-filter="associations">Associations</button>
                        <button type="button" class="blog-pill" data-blog-filter="treatment">Treatment</button>
                        <button type="button" class="blog-pill" data-blog-filter="wellness">Wellness</button>
                        <button type="button" class="blog-pill" data-blog-filter="family">Family</button>
                        <button type="button" class="blog-pill" data-blog-filter="teen">Teens</button>
                        <button type="button" class="blog-pill" data-blog-filter="flare">Flares</button>
                    </div>
"""

BLOG_VOTE_THUMB_UP_SVG = (
    '<svg class="blog-vote-svg" viewBox="0 0 24 24" aria-hidden="true" focusable="false">'
    '<path fill="currentColor" d="M1 21h4V9H1v12zm22-11c0-1.1-.9-2-2-2h-6.31l.95-4.57.03-.32c0-.41-.17-.79-.44-1.06L14.17 1 7.59 7.59C7.22 7.96 7 8.45 7 9v10c0 1.1.9 2 2 2h9c.83 0 1.54-.5 1.84-1.22l3.02-7.05c.09-.23.14-.47.14-.73v-2z"/>'
    "</svg>"
)

BLOG_VOTE_THUMB_DOWN_SVG = (
    '<svg class="blog-vote-svg" viewBox="0 0 24 24" aria-hidden="true" focusable="false">'
    '<path fill="currentColor" d="M15 3H6c-.83 0-1.54.5-1.84 1.22l-3.02 7.05c-.09.23-.14.47-.14.73v2c0 1.1.9 2 2 2h6.31l-.95 4.57-.03.32c0 .41-.17.79-.44 1.06L9.83 23 16.41 16.41c.37-.37.59-.86.59-1.41V5c0-1.1-.9-2-2-2zm4 0v12h4V3h-4z"/>'
    "</svg>"
)

BLOG_BACK_LINK_HTML = (
    '<p class="blog-back">'
    '<a href="/blog" class="blog-back-link">&larr; All posts</a></p>'
)

UPDATES_MONTHLY_SECTIONS_HTML = """
                    <section class="seo-landing__block updates-month">
                        <h2>November 2026</h2>
                        <ul class="seo-landing__list">
                            <li><strong>Reach refresh:</strong> header and Analytics countries counter updated to <strong>114</strong> from the verified Vercel Web Analytics country breakdown (Dec 4, 2026)</li>
                            <li><strong>Reach refresh:</strong> header and Analytics countries counter updated to <strong>110</strong> from the verified Vercel Web Analytics country breakdown (Dec 1, 2026)</li>
                            <li><strong>Reach refresh:</strong> header and Analytics countries counter updated to <strong>108</strong> from the verified Vercel Web Analytics country breakdown (Nov 29, 2026)</li>
                            <li><strong>Founder research recognition:</strong> updated founder biography and new page <a href="/research/aryan-shashi-kumar-bacteriophage-research">Aryan Shashi Kumar recognized in published University of South Carolina bacteriophage research</a> (PMC13120211)</li>
                            <li><strong>Public text audit exports:</strong> <a href="/analytics.txt">analytics.txt</a>, <a href="/content-insights.txt">content-insights.txt</a>, <a href="/content-inventory.txt">content-inventory.txt</a> (aggregated, no PII); executive summary rewritten for nonprofit mission</li>
                            <li><strong>Traffic-gap pack (Nov 26):</strong> <a href="/foods-ibd">Can I eat X? food hub</a>; new food micros for <a href="/blog/pineapple-ibd">pineapple</a>, <a href="/blog/quinoa-ibd">quinoa</a>, <a href="/blog/honey-sweeteners-ibd">honey/sweeteners</a>, <a href="/blog/plant-milks-ibd">plant milks</a>, <a href="/blog/popcorn-ibd">popcorn</a>, <a href="/blog/chickpeas-hummus-ibd">chickpeas/hummus</a>; <a href="/blog/turmeric-curcumin-ibd">turmeric/curcumin</a>, <a href="/blog/loperamide-antispasmodics-ibd">loperamide/antispasmodics</a>, <a href="/blog/cbd-cannabis-ibd">CBD/cannabis</a>, <a href="/blog/autism-ibd-connection">autism and IBD</a>, <a href="/blog/adalimumab-vs-ustekinumab-ibd">adalimumab vs ustekinumab</a></li>
                            <li><strong>Search-gap article:</strong> new ~10-minute guide on <a href="/blog/seasonings-herbs-spices-ibd">seasonings, herbs, and spices with IBD</a>; aliases for seasoning/spice/herbal plus stronger Crohn diet search aliases for the existing overview</li>
                            <li><strong>Reach refresh:</strong> header and Analytics countries counter updated to <strong>91</strong> from the verified Vercel Web Analytics country breakdown (Nov 14, 2026)</li>
                            <li><strong>Reach refresh:</strong> header and Analytics countries counter updated to <strong>87</strong> from the verified Vercel Web Analytics country breakdown (Nov 11, 2026)</li>
                            <li><strong>Reach refresh:</strong> header and Analytics countries counter updated to <strong>84</strong> from the verified Vercel Web Analytics country breakdown (Nov 8, 2026)</li>
                            <li><strong>Reach refresh:</strong> header and Analytics countries counter updated to <strong>83</strong> from the verified Vercel Web Analytics country breakdown (Nov 4, 2026)</li>
                            <li><strong>News &amp; advocacy refresh:</strong> <a href="/#news">Latest</a> adds FDA subcutaneous Skyrizi induction for Crohn&rsquo;s and Omvoh one-year composite outcomes; <a href="/#news-advocacy">Advocacy</a> adds UnitedHealthcare Oct. 1 colonoscopy / endoscopy advance-notification rollback and refreshes Safe Step Act status to Nov. 2026</li>
                            <li><strong>Treatment explainer:</strong> new ~10-minute article on <a href="/blog/skyrizi-subcutaneous-induction-crohns">Skyrizi subcutaneous induction for Crohn&rsquo;s</a> (AFFIRM results, home on-body injector, TB label note, insurance and clinic checklist)</li>
                            <li><strong>Library snapshot:</strong> <strong>236</strong> articles, <strong>60</strong> guides, <strong>365</strong> resources, <strong>406</strong> sitemap URLs (Nov 1, 2026)</li>
                        </ul>
                    </section>
                    <section class="seo-landing__block updates-month">
                        <h2>October 2026</h2>
                        <ul class="seo-landing__list">
                            <li><strong>Reach refresh:</strong> header and Analytics countries counter updated to <strong>80</strong> from the verified Vercel Web Analytics country breakdown (Nov 1, 2026)</li>
                            <li><strong>Reader Q&amp;A:</strong> published five pending Ask answers (~6&ndash;7 min each): <a href="/ask/inflammation-vs-scar-tissue-ibd-bowel">inflammation vs scar tissue</a>, <a href="/ask/is-ibd-autoimmune-disease-or-something-else">is IBD autoimmune?</a>, <a href="/ask/ibd-immune-system-flu-cold-everyday-illness">IBD, flu, and colds</a>, <a href="/ask/how-much-exercise-safe-can-workout-trigger-flare">safe exercise and flares</a>, <a href="/ask/how-often-ibd-guidelines-change-keep-care-plan-current">keeping care plans current</a></li>
                            <li><strong>Reader Q&amp;A:</strong> published a ~10-minute answer on <a href="/ask/cant-remember-child-stomach-pain-doctor-visit">remembering a child&rsquo;s stomach pain when he shrugs at the visit</a> (caregiver memory, simple logs, visit prep)</li>
                            <li><strong>SEO health, diet, and fitness batch (~10 min each):</strong> <a href="/blog/ulcerative-colitis-diet-overview-ibd">UC diet overview</a>, <a href="/blog/cded-crohns-exclusion-diet-ibd">CDED</a>, <a href="/blog/specific-carbohydrate-diet-scd-ibd">SCD</a>, <a href="/blog/ibd-colon-cancer-risk-surveillance">colon cancer surveillance</a>, <a href="/blog/smoking-ibd-crohns-colitis">smoking and IBD</a>, <a href="/blog/disability-fmla-work-ibd">disability / FMLA</a>, <a href="/blog/running-jogging-ibd">running / jogging</a>, <a href="/blog/spicy-foods-nuts-seeds-ibd">spicy foods, nuts, and seeds</a></li>
                            <li><strong>News tabs refresh:</strong> <a href="/#news">Latest</a> adds Yusimry HCF, Entyvio pediatric sBLA, and Immgolis/Simponi biosimilar cards; Advocacy updates Safe Step Act cosponsor status; Partners adds SIMPONI withMe and refreshes listing dates</li>
                            <li><strong>Search-gap articles:</strong> new posts on <a href="/blog/mango-ibd-crohns-colitis">mango and IBD</a> and <a href="/blog/abdominal-pain-stomach-pain-ibd">abdominal / stomach pain</a>, plus aliases for mango, stomach pain, and latest IBD news</li>
                            <li><strong>Library snapshot sync:</strong> About Overview and Analytics driven from <code>site-config.js</code> <code>librarySnapshot</code> (<strong>235</strong> articles, <strong>60</strong> guides, <strong>364</strong> resources, <strong>405</strong> sitemap)</li>
                            <li><strong>Reader Q&amp;A:</strong> published 12 new ~10-minute answers on <a href="/ask">Ask</a> (pediatric Crohn&rsquo;s feeding, safe foods, visit prep, trusted IBD info, flare trigger tracking, day-to-day symptom swings, newly diagnosed UC, between-visit logs, doctor-ready summaries, child nutrition, normal tests but still sick, plain-language learning)</li>
                            <li><strong>Reach refresh:</strong> header and Analytics countries counter updated to <strong>70</strong> from the verified Vercel Web Analytics country breakdown (Oct 14, 2026)</li>
                            <li><strong>Reach refresh:</strong> header and Analytics countries counter updated to <strong>65</strong> from the verified Vercel Web Analytics country breakdown (Oct 7, 2026)</li>
                            <li><strong>Reach refresh:</strong> header and Analytics countries counter updated to <strong>59</strong> from the verified Vercel Web Analytics country breakdown (Oct 4, 2026)</li>
                        </ul>
                    </section>
                    <section class="seo-landing__block updates-month">
                        <h2>September 2026</h2>
                        <ul class="seo-landing__list">
                            <li><strong>Kindle free promo ended:</strong> removed the temporary Sat–Mon flash strip above “What do you need today?” and restored the standard header book banner and <a href="/eating-with-ibd">book landing</a> copy</li>
                            <li><strong>Fitness and health articles (~10 min each):</strong> new commonly searched posts on <a href="/blog/yoga-for-ibd-crohns-colitis">yoga</a>, <a href="/blog/walking-for-ibd-crohns-colitis">walking</a>, <a href="/blog/strength-training-gym-ibd">strength training / gym</a>, <a href="/blog/exercise-during-ibd-flare">exercise during flares</a>, <a href="/blog/weight-loss-ibd-safe-guide">safe weight loss</a>, and <a href="/blog/pelvic-floor-exercises-ibd">pelvic floor exercises</a></li>
                            <li><strong>Latest IBD news refresh:</strong> added FDA pediatric Stelara UC approval, pediatric adalimumab biosimilar-switch study, and pediatric anti-TNF infection-risk research to <a href="/#news">News &rarr; Latest news</a></li>
                            <li><strong>30-day analytics gap posts (~10 min each):</strong> <a href="/blog/flare-foods-ibd">flare foods</a>, <a href="/blog/crohns-diet-overview-ibd">Crohn&rsquo;s diet overview</a>, <a href="/blog/ibd-surgery-peer-support">surgery peer support</a>, <a href="/blog/adalimumab-dose-frequency-ibd">adalimumab dosing</a>, <a href="/blog/periods-menstrual-cycle-ibd">periods and IBD</a>, <a href="/blog/eating-with-ibd-book-guide">Eating With IBD book guide</a>; search aliases + About Analytics refresh</li>
                            <li><strong>Reach refresh:</strong> header metrics updated to about <strong>20K+</strong> readers, <strong>62K+</strong> page views, and <strong>51</strong> countries (Vercel Web Analytics, Sep 27, 2026)</li>
                            <li><strong>Reader Q&amp;A:</strong> published editorial answers on <a href="/ask">Ask</a> (flare timing, bloodwork, diet, ER vs nurse line, biologics, insurance, vitamins, pediatric, pregnancy, GLP-1, EIMs) with searchable answered questions</li>
                            <li><strong>Food image accuracy:</strong> corrected mismatched Part VI / nutrition blog photos (including zucchini and green plantain)</li>
                            <li><strong>Library snapshot:</strong> <strong>225 articles</strong>, <strong>61 guides</strong>, <strong>353</strong> resource entries, <strong>395</strong> sitemap URLs</li>
                        </ul>
                    </section>
                    <section class="seo-landing__block updates-month">
                        <h2>August 2026</h2>
                        <ul class="seo-landing__list">
                            <li><strong>Content analytics refresh:</strong> library counts updated to <strong>213 articles</strong>, <strong>58 guides</strong>, <strong>335+</strong> resource entries, and <strong>375+</strong> sitemap education pages (Aug 23, 2026)</li>
                            <li><strong>Partners &amp; Student Research:</strong> News Partners &amp; programs tab with manufacturer support listings and <a href="/partners/media-kit">media kit</a>; new <a href="/#student-research">Student Research</a> main tab featuring NHSJS stem-cell review; researcher accounts and admin review desk</li>
                            <li><strong>Food &amp; nutrition waves:</strong> large food-by-food article set (fruits, vegetables, proteins, grains, dairy alternatives, vitamins/minerals, cultural staples such as plantain, dal, chapati, congee, and miso) plus flare versus remission tips</li>
                            <li><strong>Enteral nutrition series:</strong> EEN/PEN, hospital feeding, formula types, taste fatigue, post-surgery feeds, and food reintroduction after EEN</li>
                            <li><strong>Flare safety cluster:</strong> dehydration, electrolytes, fever, vomiting/obstruction warnings, and after-ER follow-up guides</li>
                            <li><strong>Stool &amp; labs education:</strong> Bristol chart, stool-color articles, high calprotectin next steps, and CRP-with-symptoms explainers; <a href="/stool-labs-decoder">stool labs decoder</a> hub</li>
                            <li><strong>Microbiome &amp; biologics Q&amp;A:</strong> microbiome lab testing, probiotics practical guide, Visbiome clinic questions, and patient questions for Remicade, Stelara, Humira, Rinvoq, and Skyrizi</li>
                            <li><strong>Spanish hubs:</strong> expanded <a href="/es/recursos">Spanish resources</a> plus nutrition, Crohn&rsquo;s, colitis, teens, flares, and ER guidance pages</li>
                            <li><strong>Search engines:</strong> IndexNow key + Bing submit tooling; robots and sitemap refreshed for discovery</li>
                            <li><strong>Traffic expansion wave 2:</strong> broader autoimmune articles and nutrition guides; Patient Library Research Publications tab; Articles Autoimmune/Associations filters; Sources includes Crohn's &amp; Colitis Foundation hubs</li>
                            <li><strong>Traffic expansion wave 1:</strong> autoimmune association articles and <a href="/ibd-autoimmune-associations">associations hub</a>; nutrition guides for anti-inflammatory eating, iron, vitamin D, protein, and elimination diets; PubMed and society links on <a href="/research">research</a></li>
                            <li><strong>Crohn&rsquo;s &amp; Colitis Foundation:</strong> licensed-education homepage strip; expanded <a href="/crohns-colitis-foundation-resources">Foundation resources hub</a>; attributed guides for <a href="/guides/camp-oasis-kids-ibd">Camp Oasis</a>, <a href="/guides/ibd-prior-authorization-foundation">prior authorization</a>, and <a href="/guides/foundation-diet-nutrition-ibd">diet and nutrition</a>; Foundation links in the <a href="/resources">resource library</a></li>
                            <li><strong>Homepage UX:</strong> brighter high-contrast type, bold black menu labels, compact Foundation strip so search stays visible</li>
                            <li><strong>Library counts:</strong> <strong>213 articles</strong>, <strong>58 guides</strong>, <strong>335+</strong> resource entries, <strong>375+</strong> sitemap education pages</li>
                        </ul>
                    </section>
                    <section class="seo-landing__block updates-month">
                        <h2>July 2026</h2>
                        <ul class="seo-landing__list">
                            <li><strong>Analytics-gap articles:</strong> 13 new posts covering urgent care vs GI, chronic diarrhea, blood in stool, newly diagnosed first 30 days, vaccines on immunosuppressants, prior authorization, starting a biologic, Entyvio, nutrition, weight changes, care outside the U.S., work conversations, and dating/intimacy</li>
                            <li><strong>Spanish:</strong> <a href="/es/cuando-ir-urgencias-eii">Cu&aacute;ndo ir a urgencias (EII)</a> plus hub links on flare, newly diagnosed, and nutrition pages</li>
                            <li><strong>Header reach metrics:</strong> live readers, page views, daily visitors, and countries counters aligned with site analytics growth</li>
                            <li><strong>App download nudges:</strong> contextual CTAs on education pages (without changing main tab order)</li>
                            <li><strong>Privacy split:</strong> separate <a href="/privacy">Website Privacy Policy</a> and <a href="/privacy/app">App Privacy Policy</a> so App Store and web visitors each get the right policy</li>
                            <li><strong>July gap articles (short reads):</strong> <a href="/blog/constipation-ibd-causes">constipation</a>, <a href="/blog/steroid-taper-what-to-expect-ibd">steroid taper</a>, <a href="/blog/swimming-pool-beach-ibd-ostomy">swimming/beach</a>, <a href="/blog/uveitis-eye-inflammation-ibd">eye inflammation</a>, <a href="/blog/humid-weather-ibd-symptoms">humid weather</a>, <a href="/blog/anemia-iron-deficiency-ibd">anemia</a>, <a href="/blog/reading-ibd-labs-calprotectin-crp">reading labs</a>, <a href="/blog/pyoderma-erythema-nodosum-ibd">skin flares (EN/PG)</a></li>
                            <li>Content library counts refreshed to <strong>85 articles</strong> and <strong>210+</strong> education pages</li>
                        </ul>
                    </section>
                    <section class="seo-landing__block updates-month">
                        <h2>June 2026</h2>
                        <ul class="seo-landing__list">
                            <li><strong>Family, lifestyle, and research articles:</strong> 9 June posts, with expanded depth across <a href="/blog/ibd-summer-heat-hydration">summer heat</a>, <a href="/blog/ibd-flare-go-bag">flare go-bag</a>, <a href="/blog/siblings-when-child-has-ibd">siblings</a>, <a href="/blog/when-to-call-ibd-help-center">Help Center vs clinic</a>, <a href="/blog/dining-out-ibd-restaurants">dining out</a>, <a href="/blog/infusion-day-what-to-expect">infusion day</a>, <a href="/blog/summer-travel-ibd-restrooms-meds-food-heat">summer travel</a>, <a href="/blog/school-planning-ibd-before-august">school planning</a>, and <a href="/blog/free-government-ibd-research-sources">free government research sources</a></li>
                            <li><strong>Patient guides:</strong> 3 new guides - <a href="/guides/first-gastroenterology-appointment-ibd">first GI appointment</a>, <a href="/guides/ibd-flare-emergency-supplies">flare supplies</a>, <a href="/guides/dining-out-with-ibd">dining out</a></li>
                            <li><strong>Start-here and safety pages:</strong> Added <a href="/start-here">newly diagnosed roadmap</a>, <a href="/ibd-red-flags-urgent-care">red flags guide</a>, <a href="/crohns-colitis-foundation-resources">Foundation resources</a>, and <a href="/trusted-ibd-resources">trusted resource comparison</a></li>
                            <li><strong>Caregiver refresh:</strong> Expanded <a href="/pediatric-caregivers">pediatric caregiver resources</a> for parents, siblings, school nurses, and teens</li>
                            <li><strong>ImproveCareNow (ICN):</strong> <strong>10 resource highlights</strong> total (+3: <a href="/blog/icn-self-management-handbook-ibd">self-management handbook</a>, <a href="/blog/icn-health-literacy-toolkit-ibd">health literacy</a>, <a href="/blog/icn-lifestyle-ibd-toolkit">lifestyle toolkit</a>)</li>
                            <li><strong>Crohn&rsquo;s &amp; Colitis Foundation:</strong> CCF non-affiliation disclaimer on <a href="/about">About</a> and softened content notes site-wide</li>
                            <li>Compact ICN source footnotes; article topic filter fix; sitemap rebuild for Google indexing</li>
                            <li>New nonprofit pages: <a href="/about">About</a>, <a href="/founder">MediVue Founders</a>, <a href="/contact">Contact</a>, <a href="/impact">Impact</a>, <a href="/library">Content library</a></li>
                        </ul>
                    </section>
                    <section class="seo-landing__block updates-month">
                        <h2>May 2026</h2>
                        <ul class="seo-landing__list">
                            <li><strong>7 wellness articles:</strong> <a href="/blog/depression-anxiety-ibd">depression &amp; anxiety</a>, <a href="/blog/probiotics-ibd-gut-health">probiotics</a>, <a href="/blog/micronutrients-ibd-deficiencies">micronutrients</a>, <a href="/blog/stress-coping-strategies-ibd">stress coping</a>, <a href="/blog/ibd-fatigue-brain-fog">fatigue &amp; brain fog</a>, <a href="/blog/ibd-joint-pain-arthritis">joint pain</a>, <a href="/blog/ibd-night-sweats">night sweats</a></li>
                            <li>Nutrition article series with imagery: <a href="/blog/best-foods-crohns-flare">flare nutrition</a>, <a href="/blog/foods-that-may-trigger-uc-symptoms">UC food triggers</a>, <a href="/blog/hydration-tips-ibd">hydration</a>, <a href="/blog/how-nutrition-impacts-gut-health-ibd">gut health</a>, <a href="/blog/tracking-food-symptoms-ibdpal">food &amp; symptom tracking</a></li>
                            <li>Patient Library navigation: six main tabs with docked sub-tabs for mobile</li>
                            <li>SEO improvements: meta tags, structured data, and organic discovery metrics on Overview</li>
                        </ul>
                    </section>
                    <section class="seo-landing__block updates-month">
                        <h2>April 2026</h2>
                        <ul class="seo-landing__list">
                            <li>Lifestyle and treatment articles: travel, biologics, low-residue diet, workplace rights</li>
                            <li>Homepage refresh with start-here hub and magazine-style article cards</li>
                            <li>Resources search tuned for common patient terms (dairy, gluten, flare, school)</li>
                        </ul>
                    </section>
                    <section class="seo-landing__block updates-month">
                        <h2>March 2026</h2>
                        <ul class="seo-landing__list">
                            <li>Patient guides expansion: flares, nutrition, pediatric help, ostomy living</li>
                            <li>Searchable <a href="/resources">resource library</a> with category filters</li>
                            <li><a href="/research">Trusted clinical sources</a> hub for AGA, NIH, and partner organizations</li>
                        </ul>
                    </section>
                    <section class="seo-landing__block updates-month">
                        <h2>February 2026</h2>
                        <ul class="seo-landing__list">
                            <li>50-state <a href="/#community">community support map</a> refreshed with local chapters and programs</li>
                            <li><a href="/clinical-partnerships">Clinical partnerships</a> and admissions information pages</li>
                        </ul>
                    </section>
                    <section class="seo-landing__block updates-month">
                        <h2>January 2026</h2>
                        <ul class="seo-landing__list">
                            <li>Patient Library <a href="/#articles">Articles tab</a> launched with topic filters</li>
                            <li>First IBDPal introduction article and social sharing on blog posts</li>
                            <li>App Store QR code; homepage updated from &ldquo;Coming Soon&rdquo; to <a href="/#app">Available at App Store</a></li>
                            <li>Tab URL routing so sections open via direct links (e.g. <code>/#articles</code>)</li>
                        </ul>
                    </section>
                    <section class="seo-landing__block updates-month">
                        <h2>December 2025</h2>
                        <ul class="seo-landing__list">
                            <li>Age-inclusive language across site copy and blog content</li>
                            <li>Medical disclaimer blocks added to patient education articles</li>
                        </ul>
                    </section>
                    <section class="seo-landing__block updates-month">
                        <h2>November 2025</h2>
                        <ul class="seo-landing__list">
                            <li><strong>How it Works</strong> tab: Track &amp; Discover, Optimize &amp; Reduce, Test &amp; Verify, Sustain &amp; Evolve</li>
                            <li>Phase imagery and tagline highlighting micronutrient tracking from daily foods</li>
                        </ul>
                    </section>
                    <section class="seo-landing__block updates-month">
                        <h2>October 2025</h2>
                        <ul class="seo-landing__list">
                            <li>Deployed to <strong>Vercel</strong> with clean URLs for all pages</li>
                            <li><a href="/privacy">Privacy</a>, <a href="/support">Support</a>, and <a href="/terms">Terms</a> pages with full legal content</li>
                            <li>Tab-based navigation, compact healthcare layout, and app screenshots gallery</li>
                        </ul>
                    </section>
                    <section class="seo-landing__block updates-month">
                        <h2>September 2025</h2>
                        <ul class="seo-landing__list">
                            <li><strong>ibdpal.org</strong> launch as MediVue nonprofit patient education site</li>
                            <li>MediVue legal, trademark, and 501(c)(3) information in site footer</li>
                            <li>Website palette aligned with IBDPal iOS app and App Store branding</li>
                        </ul>
                    </section>
"""

SITE_UPDATES_SUBTAB_HTML = """
                <article class="support-section seo-landing tab-page-section tab-page-section--compact">
                    <header class="page-header-compact">
                        <h2 class="page-header-compact__title">Site Updates</h2>
                        <p class="page-header-compact__lead">Month-by-month changelog &middot; updated September 2026</p>
                    </header>
{UPDATES_MONTHLY_SECTIONS_HTML}
                    <section class="seo-landing__block">
                        <h2>Stay in the loop</h2>
                        <p><a href="/blog">All articles</a> &middot; <a href="/library">Content library</a> &middot; <a href="/#about">About MediVue</a></p>
                    </section>
                    <div class="signup-section signup-section--compact" data-track-impression="email_signup_section" data-track-label="Stay Updated signup">
                        <h3>Email updates</h3>
                        <p>Get notified about new IBDPal features and articles.</p>
                        <form class="email-form" id="emailForm">
                            <div class="input-group">
                                <input type="email" id="email" placeholder="Enter your email address" required>
                                <button type="submit">Notify Me</button>
                            </div>
                            <p class="form-note">We respect your privacy. Unsubscribe at any time.</p>
                        </form>
                    </div>
                </article>
"""

METRICS_SUBTAB_HTML = """
                <article class="support-section seo-landing tab-page-section tab-page-section--compact">
                    <header class="page-header-compact">
                        <h2 class="page-header-compact__title">Website &amp; App Analytics</h2>
                        <p class="page-header-compact__lead">App Store and site discovery snapshots</p>
                    </header>
                    <section class="discovery-dashboard discovery-dashboard--compact" aria-labelledby="metrics-app-heading">
                        <div class="discovery-dashboard__panel">
                            <header class="discovery-dashboard__head">
                                <p class="discovery-dashboard__eyebrow">IBDPal app</p>
                                <h2 id="metrics-app-heading" class="discovery-dashboard__title">App Store reach</h2>
                            </header>
                            <div class="discovery-metrics-rows" role="group" aria-label="App discovery snapshot">
                                <div class="discovery-metrics-row">
                                    <span class="discovery-metrics-row__label">App Store Search Visibility</span>
                                    <span class="discovery-metrics-row__value">2.0K+</span>
                                </div>
                                <div class="discovery-metrics-row">
                                    <span class="discovery-metrics-row__label">Total App Store Reach</span>
                                    <span class="discovery-metrics-row__value">2.1K+</span>
                                </div>
                                <div class="discovery-metrics-row">
                                    <span class="discovery-metrics-row__label">Search-driven discovery</span>
                                    <span class="discovery-metrics-row__value">~94%</span>
                                </div>
                            </div>
                        </div>
                    </section>
                    <section class="seo-landing__block">
                        <h2>Website (ibdpal.org)</h2>
                        <ul class="seo-landing__list">
                            <li><strong>185+</strong> patient education and resource pages (articles, guides, state support)</li>
                            <li>Privacy-oriented analytics via Vercel Web Analytics (anonymous page views, no PHI)</li>
                            <li>Structured data and sitemap for search discovery; organic SEO metrics on Overview</li>
                        </ul>
                    </section>
                </article>
"""

IBD_NEWS_TAB_HTML = """
                <article class="support-section seo-landing tab-page-section">
                    <h1>IBD Policy &amp; Advocacy News</h1>
                    <p class="support-intro">Federal and state IBD policy highlights with links to the <a href="https://www.crohnscolitisfoundation.org/" rel="noopener noreferrer">Crohn&rsquo;s &amp; Colitis Foundation</a>. Updated November 2026. Education only. For research headlines see <a href="/#news">News &rarr; Latest news</a>.</p>

                    <section class="seo-landing__block ibd-news-featured">
                        <h2>Active in 2026</h2>
                        <article class="ibd-news-card">
                            <p class="ibd-news-card__tag">Congress &middot; Step therapy &middot; Pending &middot; Updated Nov. 2026</p>
                            <h3 class="ibd-news-card__title">Safe Step Act: ~46 Senate cosponsors, still awaiting floor action</h3>
                            <p>The <strong>Safe Step Act</strong> (H.R. 5509 / S. 2903) would require group health plans to offer a clear, timely exceptions process when step therapy is not in a patient&rsquo;s best interest. More than 40% of IBD patients report step therapy barriers that delay doctor-prescribed care.</p>
                            <p>As of early November 2026, S. 2903 still lists roughly <strong>46 Senate cosponsors</strong> (bipartisan) plus the sponsor on public trackers, after a March 2026 HELP Committee hearing. The bill has not yet cleared committee for floor votes. Ask your members of Congress to cosponsor and move the bill.</p>
                            <p class="ibd-news-card__actions">
                                <a href="https://www.crohnscolitisfoundation.org/get-involved/be-advocate/advocacy-priorities/step-therapy/federal-safe-step-act" rel="noopener noreferrer">Safe Step Act overview</a>
                                &middot;
                                <a href="https://action.crohnscolitisfoundation.org/a/ssa-webpage" rel="noopener noreferrer">Ask Congress to pass it</a>
                                &middot;
                                <a href="https://www.govtrack.us/congress/bills/119/s2903" rel="noopener noreferrer">GovTrack: S. 2903</a>
                            </p>
                        </article>
                        <article class="ibd-news-card">
                            <p class="ibd-news-card__tag">Insurer policy &middot; Colonoscopy access &middot; In effect Oct. 1, 2026</p>
                            <h3 class="ibd-news-card__title">UnitedHealthcare ends advance notification for many GI endoscopies</h3>
                            <p>Effective <strong>Oct. 1, 2026</strong>, UnitedHealthcare commercial and Oxford NY/CT plans stopped requiring advance notification for selected GI endoscopy services (including diagnostic and surveillance colonoscopies) and ended related GI site-of-service reviews. Confirm each member&rsquo;s plan before scheduling.</p>
                            <p class="ibd-news-card__actions">
                                <a href="https://www.uhcprovider.com/en/resource-library/news/2026/gi-endoscopy-advance-notification.html" rel="noopener noreferrer">UHC provider notice</a>
                                &middot;
                                <a href="https://www.crohnscolitisfoundation.org/your-guide-to-navigating-prior-authorization" rel="noopener noreferrer">CCF prior authorization guide</a>
                            </p>
                        </article>
                        <article class="ibd-news-card">
                            <p class="ibd-news-card__tag">Federal regulation &middot; Prior authorization &middot; In effect</p>
                            <h3 class="ibd-news-card__title">CMS prior authorization timelines are now law for many plans</h3>
                            <p>Since <strong>Jan. 1, 2026</strong>, the <strong>CMS Interoperability and Prior Authorization Final Rule (CMS-0057-F)</strong> requires Medicare Advantage, Medicaid managed care, CHIP, and Affordable Care Act marketplace plans to decide <strong>urgent</strong> prior auth requests within <strong>72 hours</strong> and <strong>standard</strong> requests within <strong>7 calendar days</strong>.</p>
                            <p>The first public prior authorization performance metrics from impacted payers were due <strong>March 31, 2026</strong>. The next major milestone: FHIR-based prior auth APIs required by <strong>Jan. 1, 2027</strong>.</p>
                            <p class="ibd-news-card__actions">
                                <a href="https://www.cms.gov/newsroom/fact-sheets/cms-interoperability-and-prior-authorization-final-rule-cms-0057-f" rel="noopener noreferrer">CMS fact sheet</a>
                                &middot;
                                <a href="https://www.crohnscolitisfoundation.org/your-guide-to-navigating-prior-authorization" rel="noopener noreferrer">CCF prior authorization guide</a>
                                &middot;
                                <a href="https://www.crohnscolitisfoundation.org/get-involved/be-an-advocate/action-center" rel="noopener noreferrer">Take action (CCF)</a>
                            </p>
                        </article>
                    </section>

                    <section class="seo-landing__block">
                        <h2>2026 policy timeline</h2>
                        <ul class="seo-landing__list">
                            <li><strong>Jan. 1, 2026:</strong> Faster prior authorization decision timelines under CMS-0057-F took effect for impacted federal plans</li>
                            <li><strong>March 19, 2026:</strong> Senate HELP Committee hearing included the Safe Step Act (S. 2903)</li>
                            <li><strong>March 31, 2026:</strong> First public prior authorization performance metrics due from impacted payers</li>
                            <li><strong>Spring 2026:</strong> Foundation <strong>#IBDinDC</strong> Hill meetings on Safe Step Act, research funding, and pediatric access</li>
                            <li><strong>Oct. 1, 2026:</strong> UnitedHealthcare ends advance notification / GI site-of-service reviews for many colonoscopies and related endoscopies</li>
                            <li><strong>Nov. 2026:</strong> Safe Step Act (S. 2903) still pending with roughly 46 Senate cosponsors</li>
                            <li><strong>Jan. 1, 2027:</strong> Prior authorization and interoperability FHIR APIs required in production (next milestone)</li>
                        </ul>
                    </section>

                    <section class="seo-landing__block">
                        <h2>Advocacy highlights</h2>
                        <ul class="seo-landing__list">
                            <li><strong>#IBDinDC (2026):</strong> Crohn&rsquo;s &amp; Colitis Foundation volunteers met with Members of Congress on Safe Step Act, research funding, and pediatric access</li>
                            <li><strong>Step therapy hearing:</strong> Rep. Lucy McBath and patient advocates highlighted how fail-first protocols can delay biologics</li>
                            <li><strong>Young-adult access survey:</strong> about 35% of young adults with IBD reported step-therapy mandates in a year</li>
                            <li><strong>Prior auth progress:</strong> UnitedHealthcare&rsquo;s Oct. 1, 2026 endoscopy notification rollback follows years of colonoscopy-access advocacy</li>
                        </ul>
                        <p><em>Source: Crohn&rsquo;s &amp; Colitis Foundation federal and grassroots advocacy updates; UnitedHealthcare provider notices.</em></p>
                    </section>

                    <section class="seo-landing__block">
                        <h2>Take action</h2>
                        <ul class="seo-landing__list">
                            <li><a href="https://www.crohnscolitisfoundation.org/get-involved/be-an-advocate/action-center" rel="noopener noreferrer">CCF Action Center</a> - contact lawmakers in two clicks</li>
                            <li><a href="https://action.crohnscolitisfoundation.org/a/ssa-webpage" rel="noopener noreferrer">Support the Safe Step Act</a></li>
                            <li><a href="https://www.crohnscolitisfoundation.org/science-and-professionals/program-materials/appeal-letters" rel="noopener noreferrer">Appeal letter templates</a> for denied biologics and treatments</li>
                            <li><a href="https://www.crohnscolitisfoundation.org/get-involved/be-an-advocate/advocacy-priorities/step-therapy/state-legislation" rel="noopener noreferrer">Step therapy state legislation</a></li>
                        </ul>
                    </section>

                    <section class="seo-landing__block">
                        <h2>More resources</h2>
                        <p><a href="/#news">Latest IBD news</a> &middot; <a href="/#site-updates">IBDPal site updates</a> &middot; <a href="/#about">About MediVue</a> &middot; <a href="/research">Trusted clinical sources</a> &middot; <a href="/#community">Find support by state</a></p>
                    </section>
                </article>
"""


def blog_vote_widget(slug: str) -> str:
    """Thumbs up/down feedback block for blog articles (SVG icons, encoding-safe)."""
    return f""" <div class="blog-vote" data-blog-slug="{slug}">
                        <p class="blog-vote-prompt">Was this article helpful?</p>
                        <div class="blog-vote-actions">
                            <button type="button" class="blog-vote-btn blog-vote-btn--up" data-vote="up" aria-label="Thumbs up, helpful">
                                {BLOG_VOTE_THUMB_UP_SVG}
                                <span class="blog-vote-count" data-vote-count="up">0</span>
                            </button>
                            <button type="button" class="blog-vote-btn blog-vote-btn--down" data-vote="down" aria-label="Thumbs down, not helpful">
                                {BLOG_VOTE_THUMB_DOWN_SVG}
                                <span class="blog-vote-count" data-vote-count="down">0</span>
                            </button>
                        </div>
                        <p class="blog-vote-status" hidden></p>
                    </div>"""
