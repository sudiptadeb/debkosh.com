<template>
  <div>
    <SiteHeader :max-width="1080" nav-gap="2px">
      <template #brand>
        <SiteBrand domain="debkosh.com" />
      </template>
      <template #nav>
        <a href="#build" class="nav-link">Build</a>
        <a href="#work" class="nav-link">Work</a>
        <a href="#write" class="nav-link">Write</a>
        <a href="#about" class="nav-link">About</a>
      </template>
    </SiteHeader>

    <!-- HERO -->
    <section class="hero">
      <div class="hero-inner">
        <div>
          <div class="hero-eyebrow">
            <span class="hero-dot" />
            Sudipta Deb · India
          </div>
          <h1 class="hero-title">
            I <span class="hero-accent">build</span> the things I couldn't find, and write the
            things whitepapers won't.
          </h1>
          <p class="hero-sub">
            Tools I needed and couldn't find anywhere, usually the hard version. By day I lead
            Ulaa, a Chromium-based enterprise browser, and the SASE stack built into it, designed
            and shipped, not integrated. The writing is the part vendors leave out: how enforcement
            actually works, and what the tradeoffs really cost.
          </p>
          <div class="hero-links">
            <a href="https://github.com/sudiptadeb" target="_blank" rel="noopener" class="hero-link">
              <Icon name="github" />
              GitHub <span class="hero-handle">sudiptadeb</span>
            </a>
            <a
              href="https://www.linkedin.com/in/-sudiptadeb"
              target="_blank"
              rel="noopener"
              class="hero-link"
            >
              <Icon name="linkedin" />
              LinkedIn
            </a>
            <a href="mailto:hello@debkosh.com" class="hero-link">
              <Icon name="mail" />
              Email
            </a>
          </div>
        </div>
        <div class="meta-panel">
          <div class="meta-row"><span>Now</span><span class="meta-val">Ulaa · platform &amp; security lead</span></div>
          <div class="meta-row"><span>Focus</span><span class="meta-val">Enterprise browser security</span></div>
          <div class="meta-row"><span>Building</span><span class="meta-val meta-accent">memd</span></div>
          <div class="meta-row">
            <span>Writing</span>
            <NuxtLink to="/blogs" class="meta-val meta-link">debkosh.com/blogs</NuxtLink>
          </div>
          <div class="meta-row meta-last"><span>Résumé</span><span class="meta-val">on request</span></div>
        </div>
      </div>
    </section>

    <!-- BUILD -->
    <section id="build" class="sec">
      <div class="sec-inner">
        <div class="sec-head">
          <h2 class="sec-title">Things I built</h2>
        </div>
        <p class="sec-lede">
          Tools I needed and couldn't find done right, so I built them. I gravitate to the hard
          ones.
        </p>

        <!-- the hosted apps -->
        <div class="group-head">
          <h3 class="group-title">Use them now</h3>
          <span class="group-sub">One account opens all three.</span>
          <a href="https://apps.debkosh.com" class="open-btn group-action">
            Open apps <Icon name="arrow-right" :size="13" stroke="currentColor" />
          </a>
        </div>
        <div class="apps">
          <div v-for="a in apps" :key="a.name" class="app">
            <ProjectIcon :name="a.name" :size="40" />
            <h4 class="app-name"><a :href="a.home" class="card-link">{{ a.name }}</a></h4>
            <p class="app-line">{{ a.line }}</p>
            <a :href="repo(a.name)" target="_blank" rel="noopener" class="code-link">GitHub</a>
          </div>
        </div>

        <!-- project-b -->
        <div class="feature">
          <div>
            <h3 class="feature-name"><ProjectIcon name="project-b" :size="30" /><a href="https://projectb.debkosh.com" class="card-link">Project B</a></h3>
            <p class="feature-line">A browser you can make your own, for Mac, Android and Linux.</p>
            <p class="feature-body">
              The interface is a web page anyone can change or replace. A small Go core makes every
              decision, and unpatched Chromium draws the pages.
            </p>
            <div class="feature-links">
              <a href="https://projectb.debkosh.com" class="open-btn">Get Project B <Icon name="arrow-right" :size="13" stroke="currentColor" /></a>
              <NuxtLink to="/project-b" class="code-link">How it's built</NuxtLink>
              <a href="https://github.com/debkosh/project-b" target="_blank" rel="noopener" class="code-link">GitHub</a>
            </div>
          </div>
          <img
            src="/images/project-b.webp"
            alt="Project B in the dark theme with a teal frame on a Mac, showing stripe.com, and the Mobile shell on an Android phone"
            loading="lazy"
            class="feature-img"
          />
        </div>

        <!-- everything else, one line each -->
        <div v-for="g in groups" :key="g.title" class="group">
          <h3 class="group-title">{{ g.title }}</h3>
          <div class="tools">
            <a v-for="t in g.tools" :key="t.name" :href="t.home || repo(t.name)" class="tool">
              <ProjectIcon v-if="!t.plain" :name="t.name" :size="32" />
              <span v-else class="tool-letter" aria-hidden="true">{{ t.name[0] }}</span>
              <span>
                <span class="tool-name">{{ t.name }}</span>
                <span class="tool-line">{{ t.line }}</span>
              </span>
            </a>
          </div>
        </div>

        <NuxtLink to="/labs" class="more-link build-more">
          Everything, with details and code <Icon name="arrow-right" :size="13" />
        </NuxtLink>
      </div>
    </section>

    <!-- WORK -->
    <section id="work" class="sec">
      <div class="sec-inner">
        <div class="sec-head sec-head-spaced">
          <h2 class="sec-title">The day job</h2>
          <span class="sec-aside">Ulaa, and the stack underneath it</span>
        </div>
        <div class="work-grid">
          <div>
            <p class="work-lead">
              By day I lead Ulaa, a Chromium-based enterprise browser, and I built the full SASE
              stack inside it from scratch: secure web gateway, ZTNA, CASB, DLP, and remote browser
              isolation. Designed and shipped, not integrated.
            </p>
            <p class="work-body">
              I designed the DLP pipeline, the inline TLS inspection layer, the RBI rendering
              architecture, and a post-quantum VPN stack for government customers, and I keep a
              sub-24-hour CVE-to-production pipeline on Chromium. I move between two seats: the
              architect writing the hard parts in Go, and the product lead owning the roadmap. The
              hard parts are written up, not bulleted here.
            </p>
            <NuxtLink to="/blogs" class="work-blog-link">
              Deep-dives on the blog <Icon name="arrow-right" :size="14" />
            </NuxtLink>
          </div>
          <div class="work-seats">
            <div class="seat-card">
              <div class="seat-label">Architect</div>
              <div class="seat-desc">DLP, TLS inspection, RBI, post-quantum VPN. In Go and C++.</div>
            </div>
            <div class="seat-card">
              <div class="seat-label">Product lead</div>
              <div class="seat-desc">Roadmap and direction.</div>
            </div>
          </div>
        </div>
        <div class="chips">
          <span v-for="chip in workChips" :key="chip" class="chip">{{ chip }}</span>
        </div>
      </div>
    </section>

    <!-- WRITE -->
    <section id="write" class="sec">
      <div class="sec-inner">
        <div class="sec-head sec-head-spaced">
          <h2 class="sec-title">What I write</h2>
          <span class="sec-aside">The part vendors leave out</span>
        </div>
        <p class="write-lede">
          I write about how enterprise browsers, proxies, and security actually work: the
          enforcement mechanics, the real tradeoffs, the parts whitepapers and product pages skip.
          Same voice and audience as my LinkedIn.
        </p>

        <div class="write-list">
          <NuxtLink to="/blogs/extension-ceiling-1-mandatory-screen-recording" class="write-row">
            <div>
              <div class="write-title">The extension ceiling</div>
              <p class="write-sum">
                Where browser-extension security tooling hits its limits: mandatory screen
                recording, Chrome sync MDM scoping, incognito bypass, DLP on the page vs the wire.
              </p>
            </div>
            <span class="write-tag">SERIES · 4 PARTS</span>
          </NuxtLink>
          <NuxtLink to="/blogs/enterprise-browser-pam-collision" class="write-row">
            <div>
              <div class="write-title">The enterprise browser and PAM are on a collision course</div>
              <p class="write-sum">
                Two categories holding half of the same buyer's problem. Whoever closes the gap
                wins more than the extension argument.
              </p>
            </div>
            <span />
          </NuxtLink>
          <NuxtLink to="/blogs/why-rdp-cant-authenticate-like-ssh" class="write-row">
            <div>
              <div class="write-title">Why RDP can't authenticate like SSH</div>
              <p class="write-sum">
                SSH solved short-lived, identity-attributed access with a one-page config. RDP
                needs an Active Directory project. The gap is structural.
              </p>
            </div>
            <span />
          </NuxtLink>
          <NuxtLink to="/blogs/merging-the-browser-and-the-sase-stack" class="write-row write-row-last">
            <div>
              <div class="write-title">Merging the browser and the SASE stack</div>
              <p class="write-sum">What enforcement actually looks like when you merge them.</p>
            </div>
            <span />
          </NuxtLink>
        </div>

        <div class="write-foot">
          <div class="write-where">
            <div class="write-foot-label">Where it lives</div>
            <p class="write-foot-body">
              LinkedIn is where these get posted and reach the enterprise-browser-security crowd.
              The canonical long-form versions live here, at debkosh.com/blogs.
            </p>
            <NuxtLink to="/blogs" class="write-foot-link">
              Read the blog <Icon name="arrow-right" :size="13" />
            </NuxtLink>
          </div>
          <div class="write-press">
            <div class="write-foot-label write-press-label">Featured / press</div>
            <a
              href="https://ulaa.com/enterprise/blogs/browsers-new-endpoint.html"
              target="_blank"
              rel="noopener"
              class="press-card"
            >
              <span class="press-text">
                <span class="press-title">Securing the last mile: the browser is the new endpoint</span>
                <span class="press-src">Ulaa · byline</span>
              </span>
              <Icon name="arrow-up-right" :size="14" stroke="var(--fg-3)" />
            </a>
            <a
              href="https://www.linkedin.com/in/-sudiptadeb"
              target="_blank"
              rel="noopener"
              class="press-card"
            >
              <span class="press-text">
                <span class="press-title">Ulaa strikes the right balance between privacy and usability</span>
                <span class="press-src">Financial Express</span>
              </span>
              <Icon name="arrow-up-right" :size="14" stroke="var(--fg-3)" />
            </a>
          </div>
        </div>
      </div>
    </section>

    <!-- ABOUT -->
    <section id="about" class="sec">
      <div class="sec-inner">
        <div class="sec-head sec-head-spaced">
          <h2 class="sec-title">A bit about me</h2>
          <span class="sec-aside">Based in India</span>
        </div>
        <div class="about-row">
          <img src="/images/avatar.jpg" alt="Sudipta Deb" class="about-avatar" />
          <p class="about-text">
            I build things I needed and couldn't find, and I like the ones that are hard. I came up
            through offensive security and SOC architecture, and for the last few years I've led
            the team building Ulaa and its SASE stack from scratch. Ten years in, security
            architecture is still the most interesting engineering I know: you hold adversaries,
            performance, and product experience in your head at once, and getting any one of them
            wrong breaks the whole thing.
          </p>
        </div>
        <div class="about-actions">
          <a href="mailto:hello@debkosh.com" class="btn btn-primary">
            <Icon name="mail" :size="15" />Email
          </a>
          <a href="https://github.com/sudiptadeb" target="_blank" rel="noopener" class="btn">
            <Icon name="github" :size="15" />GitHub
          </a>
          <a href="https://www.linkedin.com/in/-sudiptadeb" target="_blank" rel="noopener" class="btn">
            <Icon name="linkedin" :size="15" />LinkedIn
          </a>
          <span class="about-cv">Résumé (PDF) on request</span>
        </div>
      </div>
    </section>

    <SiteFooter :max-width="1080" label="debkosh.com" :margin-top="56">
      <NuxtLink to="/blogs">blog</NuxtLink>
      <NuxtLink to="/labs">lab</NuxtLink>
      <a href="https://github.com/sudiptadeb" target="_blank" rel="noopener">github</a>
      <a href="https://www.linkedin.com/in/-sudiptadeb" target="_blank" rel="noopener">linkedin</a>
      <a href="mailto:hello@debkosh.com">email</a>
    </SiteFooter>
  </div>
</template>

<script setup lang="ts">
const repo = (name: string) => `https://github.com/debkosh/${name}`

// The apps we host, also at apps.debkosh.com.
const apps = [
  { name: 'memd', home: 'https://memd.debkosh.com', line: 'One memory that all your AI agents share, kept as files you own.' },
  { name: 'termulaa', home: 'https://termulaa.debkosh.com', line: 'Your terminals and coding agents, from any browser or your phone.' },
  { name: 'synckosh', home: 'https://synckosh.debkosh.com', line: 'Private sync for apps on your devices. The server can\'t read it.' },
]

// The rest. `home` is where a tool can be used, if not its repo; `plain` ones have no icon.
type Tool = { name: string; line: string; home?: string; plain?: boolean }
const groups: { title: string; tools: Tool[] }[] = [
  {
    title: 'Apps',
    tools: [
      { name: 'naksha', home: 'https://naksha.debkosh.com', line: 'Plan a room from a tape measure' },
      { name: 'dlauncher', home: 'https://github.com/debkosh/dlauncher/releases/latest', line: 'A fast, light Android home screen' },
      { name: 'etchosts', line: 'A hosts file for Android, without root' },
      { name: 'sackup', plain: true, line: 'Back up a phone to a USB drive' },
      { name: 'keysat', plain: true, line: 'Private activity tracking for the Mac' },
    ],
  },
  {
    title: 'For developers',
    tools: [
      { name: 'amarit', line: 'Keeps programs running and up to date' },
      { name: 'keykosh', line: 'Your keys in one folder, sealed' },
      { name: 'deskrig', line: 'Lets agents test a real desktop app' },
      { name: 'gulal', home: '/gulal', line: 'Colours made for where they sit' },
      { name: 'linfer', plain: true, line: 'The right local AI setup for your machine' },
      { name: 'linfer-bench', plain: true, line: 'Tests AI models the way agents use them' },
    ],
  },
]

const workChips = [
  'Secure web gateway',
  'ZTNA',
  'CASB',
  'DLP',
  'Remote browser isolation',
  'Post-quantum VPN',
  'Inline TLS inspection',
]

useSeoMeta({
  description:
    'Sudipta Deb builds the things he couldn\'t find and writes the things whitepapers won\'t. Ulaa, an enterprise browser, the SASE stack underneath it, and tools like memd, Project B, synckosh, linfer, amarit, and termulaa.',
  ogTitle: 'Sudipta Deb · debkosh.com',
  ogDescription:
    'I build the things I couldn\'t find, and write the things whitepapers won\'t.',
  ogImage: 'https://debkosh.com/og/default.png',
  ogUrl: 'https://debkosh.com/',
})

useHead({
  link: [{ rel: 'canonical', href: 'https://debkosh.com/' }],
  script: [
    {
      type: 'application/ld+json',
      innerHTML: JSON.stringify({
        '@context': 'https://schema.org',
        '@type': 'Person',
        name: 'Sudipta Deb',
        url: 'https://debkosh.com',
        sameAs: [
          'https://github.com/sudiptadeb',
          'https://www.linkedin.com/in/-sudiptadeb',
        ],
        jobTitle: 'Platform & security lead',
        description:
          'I build the things I couldn\'t find, and write the things whitepapers won\'t.',
      }),
    },
  ],
})
</script>

<style scoped>
/* ----- header nav ----- */
.nav-link {
  color: var(--fg-2);
  padding: 6px 10px;
  border-radius: var(--radius-sm);
  text-decoration: none;
  font: 500 12.5px/1 var(--font-sans);
  letter-spacing: -0.005em;
  transition:
    background var(--dur-fast) var(--ease-out),
    color var(--dur-fast) var(--ease-out);
}

.nav-link:hover {
  background: var(--surface-2);
  color: var(--fg-1);
}

/* ----- hero ----- */
.hero {
  border-bottom: 1px solid var(--border);
}

.hero-inner {
  max-width: 1080px;
  margin: 0 auto;
  padding: 52px 40px 44px;
  display: grid;
  grid-template-columns: 1.55fr 1fr;
  gap: 48px;
  align-items: end;
}

.hero-eyebrow {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  font: 500 10.5px/1 var(--font-mono);
  letter-spacing: 0.12em;
  text-transform: uppercase;
  color: var(--fg-3);
  margin-bottom: 18px;
}

.hero-dot {
  width: 6px;
  height: 6px;
  border-radius: 50%;
  background: var(--accent);
}

.hero-title {
  font: 600 42px/1.05 var(--font-sans);
  letter-spacing: -0.035em;
  color: var(--fg-1);
  margin: 0;
  text-wrap: balance;
  max-width: 680px;
}

.hero-accent {
  color: var(--accent);
}

.hero-sub {
  font: 400 15px/1.55 var(--font-sans);
  color: var(--fg-2);
  margin: 16px 0 0;
  max-width: 600px;
}

.hero-links {
  display: flex;
  flex-wrap: wrap;
  gap: 20px;
  margin-top: 22px;
}

.hero-link {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  color: var(--fg-2);
  text-decoration: none;
  font: 500 13px/1 var(--font-sans);
  letter-spacing: -0.005em;
  transition: color var(--dur-fast) var(--ease-out);
}

.hero-link:hover {
  color: var(--accent);
}

.hero-handle {
  color: var(--fg-3);
  font-family: var(--font-mono);
  font-size: 12px;
}

.meta-panel {
  display: flex;
  flex-direction: column;
  font-family: var(--font-mono);
  font-size: 12px;
  color: var(--fg-3);
  letter-spacing: 0.01em;
  border: 1px solid var(--border);
  border-radius: var(--radius-lg);
  background: var(--surface-1);
  padding: 6px 18px;
}

.meta-row {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 16px;
  padding: 9px 0;
  border-bottom: 1px solid var(--border);
}

.meta-row.meta-last {
  border-bottom: none;
}

.meta-val {
  color: var(--fg-1);
  font-family: var(--font-sans);
  font-weight: 500;
  letter-spacing: -0.01em;
  text-align: right;
}

.meta-accent {
  color: var(--accent);
}

.meta-link {
  text-decoration: none;
  transition: color var(--dur-fast) var(--ease-out);
}

.meta-link:hover {
  color: var(--accent);
}

/* ----- shared section chrome ----- */
.sec-inner {
  max-width: 1080px;
  margin: 0 auto;
  padding: 52px 40px 0;
}

.sec {
  scroll-margin-top: 64px;
}

.sec-head {
  display: flex;
  align-items: baseline;
  gap: 14px;
  margin-bottom: 14px;
  padding-bottom: 11px;
  border-bottom: 1px solid var(--border);
}

.sec-head-spaced {
  margin-bottom: 20px;
}

.sec-title {
  font: 600 22px/1 var(--font-sans);
  letter-spacing: -0.025em;
  color: var(--fg-1);
  margin: 0;
}

.sec-aside {
  margin-left: auto;
  font: 400 12.5px/1.4 var(--font-sans);
  color: var(--fg-3);
  text-align: right;
}

.sec-lede {
  font: 400 15px/1.55 var(--font-sans);
  color: var(--fg-2);
  margin: 0 0 20px;
  max-width: 620px;
}

/* Where a project can be used comes first; its code is a quiet link beside it. */
.open-btn {
  display: inline-flex;
  align-items: center;
  gap: 7px;
  font: 600 12.5px/1 var(--font-sans);
  color: var(--bg);
  background: var(--fg-1);
  border-radius: var(--radius-md);
  padding: 10px 14px;
  text-decoration: none;
  white-space: nowrap;
  transition: background var(--dur-fast) var(--ease-out);
}

.open-btn:hover,
.open-btn:focus-visible {
  background: var(--accent);
  color: var(--accent-fg);
}

/* The project name is the card's link; the whole card clicks through to it. */
.card-link {
  color: var(--fg-1);
  text-decoration: none;
}

.card-link::after {
  content: '';
  position: absolute;
  inset: 0;
}

.app:hover .card-link,
.feature:hover .card-link,
.card-link:focus-visible {
  color: var(--accent);
}

.group-head {
  display: flex;
  align-items: center;
  gap: 4px 12px;
  margin-bottom: 12px;
}

.group-title {
  font: 600 15px/1.2 var(--font-sans);
  letter-spacing: -0.01em;
  color: var(--fg-1);
  margin: 0;
}

.group-sub {
  font: 400 13px/1.3 var(--font-sans);
  color: var(--fg-3);
}

.group-action {
  margin-left: auto;
}

.apps {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 12px;
}

.app,
.feature {
  position: relative;
  border: 1px solid var(--border);
  border-radius: var(--radius-xl);
  background: var(--surface-1);
  transition: border-color var(--dur-fast) var(--ease-out);
}

.app:hover,
.feature:hover {
  border-color: var(--accent);
}

.app {
  display: flex;
  flex-direction: column;
  align-items: flex-start;
  padding: 20px;
}

.app-name {
  font: 600 18px/1.2 var(--font-sans);
  letter-spacing: -0.02em;
  margin: 14px 0 6px;
}

.app-line {
  font: 400 13.5px/1.5 var(--font-sans);
  color: var(--fg-2);
  margin: 0 0 10px;
}

.app .code-link {
  align-self: flex-start;
  margin: auto 0 -10px -6px;
}

.feature {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 28px;
  align-items: center;
  margin-top: 12px;
  padding: 24px;
}

.feature-name {
  display: flex;
  align-items: center;
  gap: 12px;
  font: 600 24px/1.1 var(--font-sans);
  letter-spacing: -0.03em;
  color: var(--fg-1);
  margin: 0 0 12px;
}

.feature-line {
  font: 500 15px/1.45 var(--font-sans);
  color: var(--fg-1);
  margin: 0 0 8px;
}

.feature-body {
  font: 400 13.5px/1.55 var(--font-sans);
  color: var(--fg-2);
  margin: 0;
}

.feature-links {
  position: relative;
  z-index: 1;
  display: flex;
  flex-wrap: wrap;
  gap: 4px 10px;
  margin-top: 18px;
}

.feature-img {
  width: 100%;
  border-radius: var(--radius-lg);
  display: block;
}

.group {
  margin-top: 36px;
}

.tools {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 4px 12px;
  margin: 8px -10px 0;
}

.tool {
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 10px;
  border-radius: var(--radius-lg);
  text-decoration: none;
  transition: background var(--dur-fast) var(--ease-out);
}

.tool:hover,
.tool:focus-visible {
  background: var(--surface-2);
}

.tool-letter {
  flex-shrink: 0;
  display: grid;
  place-items: center;
  width: 32px;
  height: 32px;
  border-radius: 22%;
  background: var(--surface-2);
  color: var(--fg-2);
  font: 600 15px/1 var(--font-sans);
}

.tool-name,
.tool-line {
  display: block;
}

.tool-name {
  font: 600 14px/1.3 var(--font-sans);
  color: var(--fg-1);
}

.tool-line {
  font: 400 12.5px/1.4 var(--font-sans);
  color: var(--fg-2);
}

.build-more {
  margin-top: 24px;
}

.code-link {
  position: relative;
  z-index: 1;
  align-self: center;
  font: 500 12px/1 var(--font-sans);
  color: var(--fg-3);
  text-decoration: none;
  padding: 10px 6px;
}

.code-link:hover,
.code-link:focus-visible {
  color: var(--accent);
}

.more-link {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  font: 500 12.5px/1 var(--font-sans);
  color: var(--accent);
  text-decoration: none;
  letter-spacing: -0.005em;
  white-space: nowrap;
  transition: color var(--dur-fast) var(--ease-out);
}

.more-link:hover {
  color: var(--accent-hover);
}

/* ----- work ----- */
.work-grid {
  display: grid;
  grid-template-columns: 1.5fr 1fr;
  gap: 44px;
  align-items: start;
}

.work-lead {
  font: 400 15px/1.6 var(--font-sans);
  color: var(--fg-1);
  margin: 0;
  max-width: 600px;
}

.work-body {
  font: 400 13.5px/1.6 var(--font-sans);
  color: var(--fg-2);
  margin: 12px 0 0;
  max-width: 600px;
}

.work-blog-link {
  display: inline-flex;
  align-items: center;
  gap: 7px;
  font: 500 13.5px/1 var(--font-sans);
  color: var(--accent);
  text-decoration: none;
  letter-spacing: -0.005em;
  margin-top: 18px;
  transition: color var(--dur-fast) var(--ease-out);
}

.work-blog-link:hover {
  color: var(--accent-hover);
}

.work-seats {
  display: flex;
  flex-direction: column;
  gap: 14px;
}

.seat-card {
  border: 1px solid var(--border);
  border-radius: var(--radius-lg);
  background: var(--surface-1);
  padding: 14px 16px;
}

.seat-label {
  font: 500 10px/1 var(--font-mono);
  letter-spacing: 0.1em;
  text-transform: uppercase;
  color: var(--fg-3);
  margin-bottom: 8px;
}

.seat-desc {
  font: 400 13.5px/1.5 var(--font-sans);
  color: var(--fg-2);
}

.chips {
  display: flex;
  flex-wrap: wrap;
  gap: 7px;
  margin-top: 22px;
}

.chip {
  font: 400 11.5px/1 var(--font-mono);
  color: var(--fg-2);
  background: var(--surface-2);
  border: 1px solid var(--border);
  padding: 7px 11px;
  border-radius: var(--radius-pill);
  letter-spacing: 0.01em;
}

/* ----- write ----- */
.write-lede {
  font: 400 15px/1.6 var(--font-sans);
  color: var(--fg-1);
  margin: 0 0 4px;
  max-width: 640px;
}

.write-list {
  margin-top: 16px;
}

.write-row {
  display: grid;
  grid-template-columns: 1fr auto;
  gap: 22px;
  padding: 13px 12px;
  border-top: 1px solid var(--border);
  align-items: baseline;
  text-decoration: none;
  border-radius: var(--radius-md);
  transition: background var(--dur-fast) var(--ease-out);
}

.write-row:hover {
  background: var(--surface-1);
}

.write-row-last {
  border-bottom: 1px solid var(--border);
}

.write-title {
  font: 600 15.5px/1.3 var(--font-sans);
  color: var(--fg-1);
  letter-spacing: -0.015em;
}

.write-sum {
  font: 400 13px/1.5 var(--font-sans);
  color: var(--fg-2);
  margin: 4px 0 0;
  max-width: 640px;
}

.write-tag {
  font: 400 10.5px/1 var(--font-mono);
  color: var(--fg-3);
  letter-spacing: 0.04em;
}

.write-foot {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 14px;
  margin-top: 22px;
}

.write-where {
  display: flex;
  flex-direction: column;
  gap: 16px;
}

.write-foot-label {
  font: 500 10.5px/1 var(--font-mono);
  letter-spacing: 0.1em;
  text-transform: uppercase;
  color: var(--fg-3);
}

.write-foot-body {
  font: 400 13.5px/1.6 var(--font-sans);
  color: var(--fg-2);
  margin: 0;
  max-width: 440px;
}

.write-foot-link {
  display: inline-flex;
  align-items: center;
  gap: 7px;
  font: 500 13px/1 var(--font-sans);
  color: var(--accent);
  text-decoration: none;
  letter-spacing: -0.005em;
  transition: color var(--dur-fast) var(--ease-out);
}

.write-foot-link:hover {
  color: var(--accent-hover);
}

.write-press {
  display: flex;
  flex-direction: column;
  gap: 10px;
}

.write-press-label {
  margin-bottom: 6px;
}

.press-card {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 12px;
  border: 1px solid var(--border);
  border-radius: var(--radius-md);
  background: var(--surface-1);
  padding: 14px 16px;
  text-decoration: none;
  transition: border-color var(--dur-fast) var(--ease-out);
}

.press-card:hover {
  border-color: var(--accent);
}

.press-text {
  display: flex;
  flex-direction: column;
  gap: 3px;
}

.press-title {
  font: 600 13.5px/1.3 var(--font-sans);
  color: var(--fg-1);
}

.press-src {
  font: 400 11.5px/1 var(--font-mono);
  color: var(--fg-3);
}

/* ----- about ----- */
.about-row {
  display: flex;
  gap: 24px;
  align-items: flex-start;
}

.about-avatar {
  width: 52px;
  height: 52px;
  border-radius: 50%;
  border: 1px solid var(--border);
  object-fit: cover;
  flex-shrink: 0;
  margin-top: 5px;
}

.about-text {
  font: 400 15px/1.6 var(--font-sans);
  color: var(--fg-1);
  margin: 0;
  max-width: 620px;
  letter-spacing: -0.01em;
  text-wrap: pretty;
}

.about-actions {
  display: flex;
  flex-wrap: wrap;
  gap: 10px;
  margin-top: 22px;
  align-items: center;
}

.btn {
  display: inline-flex;
  align-items: center;
  gap: 7px;
  font: 600 13px/1 var(--font-sans);
  background: var(--bg);
  color: var(--fg-1);
  border: 1px solid var(--border);
  padding: 10px 15px;
  border-radius: var(--radius-md);
  text-decoration: none;
  letter-spacing: -0.005em;
  transition:
    background var(--dur-fast) var(--ease-out),
    border-color var(--dur-fast) var(--ease-out);
}

.btn:hover {
  background: var(--surface-2);
}

.btn-primary {
  background: var(--ink);
  color: var(--bg);
  border-color: var(--ink);
}

.btn-primary:hover {
  background: var(--fg-2);
  border-color: var(--fg-2);
}

.about-cv {
  font: 400 12px/1 var(--font-mono);
  color: var(--fg-3);
  margin-left: 6px;
}

/* ----- responsive ----- */
@media (max-width: 880px) {
  .hero-inner {
    grid-template-columns: 1fr;
    gap: 40px;
    align-items: start;
    padding-top: 64px;
  }

  .hero-title {
    font-size: clamp(32px, 6.5vw, 42px);
  }

  .work-grid {
    grid-template-columns: 1fr;
    gap: 28px;
  }

  .write-foot {
    grid-template-columns: 1fr;
    gap: 32px;
  }
}

@media (max-width: 760px) {
  .apps,
  .feature {
    grid-template-columns: 1fr;
  }

  .tools {
    grid-template-columns: 1fr 1fr;
  }
}

@media (max-width: 640px) {
  .tools {
    grid-template-columns: 1fr;
  }

  .group-sub {
    display: none;
  }

  .nav-link {
    padding: 5px 6px;
    font-size: 12px;
  }

  .hero-inner,
  .sec-inner {
    padding-left: 20px;
    padding-right: 20px;
  }

  .sec-aside {
    display: none;
  }

  .write-row {
    grid-template-columns: 1fr;
    gap: 8px;
  }

  .about-row {
    flex-direction: column;
    gap: 18px;
  }
}
</style>
