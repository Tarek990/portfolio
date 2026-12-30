#!/usr/bin/env python3
"""Rewrite the portfolio copy from Tarek's CV (30 Dec 2026) and LinkedIn.

Runs inside the deploy workflow against the cloned preview build:
    python3 content.py site

Every replacement is anchored on text that exists in the preview build and
must match exactly once, so a silent miss fails the deploy instead of
shipping half-updated copy.
"""
import base64
import io
import os
import re
import sys

ROOT = sys.argv[1] if len(sys.argv) > 1 else "site"


def sub1(h, pattern, repl, label, flags=re.S):
    new, n = re.subn(pattern, repl, h, count=1, flags=flags)
    if n != 1:
        raise SystemExit("content.py: no match for %s" % label)
    return new


# ---------------------------------------------------------------- index.html
HERO = """Front-end developer at geexar, building React and Next.js
              interfaces in TypeScript: storefronts, admin dashboards and
              client sites, wired to REST APIs and shipped to real users."""

ABOUT_LEAD = """I'm Tarek, a front-end developer in Mansoura, Egypt,
            currently at geexar. I build React and Next.js interfaces in
            TypeScript, style them with Tailwind CSS, and wire them to REST
            APIs."""

ABOUT_P1 = """At geexar I work on Benaa, Dr Wael Mansour's website, geecard,
              the Next Play Digital storefront and the Panda admin dashboard: reusable React components,
              responsive layouts and REST API integration. Before that,
              front-end work at Insight, a React and TypeScript internship at
              Zikola, a summer internship at Codveda in 2024, and freelance
              landing pages and small apps for clients."""

ABOUT_P2 = """What I care about: layout that holds at every width, state
              that behaves under real clicks, pages that load fast on a phone,
              and code the next developer can read. Most of the state I handle
              is real: carts, filters, tables and forms, with Redux Toolkit and
              REST APIs underneath."""

SKILLS = """<div class="courses" data-reveal>
          <article class="course">
            <div class="course__head">
              <span class="course__num">I</span>
              <h3 class="course__title">Core stack</h3>
              <p class="course__note">What I build with day to day.</p>
            </div>
            <ul class="course__list">
              <li><b>React.js</b><span>Hooks, component architecture, reusable UI.</span></li>
              <li><b>Next.js</b><span>App Router, routing, server components, SEO.</span></li>
              <li><b>TypeScript</b><span>Typed props and state, safer refactors.</span></li>
              <li><b>JavaScript ES6+</b><span>Async patterns, the DOM, the event loop.</span></li>
            </ul>
          </article>
          <article class="course">
            <div class="course__head">
              <span class="course__num">II</span>
              <h3 class="course__title">State and data</h3>
              <p class="course__note">Where the logic lives.</p>
            </div>
            <ul class="course__list">
              <li><b>Redux Toolkit</b><span>Cart, filter and dashboard state.</span></li>
              <li><b>REST APIs</b><span>Fetching, caching, loading and error states.</span></li>
              <li><b>HTML5</b><span>Semantic structure a screen reader can follow.</span></li>
              <li><b>CSS3</b><span>Grid, flex and custom properties at real widths.</span></li>
            </ul>
          </article>
          <article class="course">
            <div class="course__head">
              <span class="course__num">III</span>
              <h3 class="course__title">Shipping</h3>
              <p class="course__note">What keeps it working once it is live.</p>
            </div>
            <ul class="course__list">
              <li><b>Tailwind CSS</b><span>Consistent spacing and type at speed.</span></li>
              <li><b>Bootstrap</b><span>Layouts where a project already uses it.</span></li>
              <li><b>Responsive design</b><span>Mobile-first layouts and cross-browser fixes.</span></li>
              <li><b>next-intl</b><span>Arabic and English content with RTL layouts.</span></li>
              <li><b>Git, GitHub &amp; npm</b><span>Branching, reviews, clean history, Pages deploys.</span></li>
            </ul>
          </article>
        </div>"""

TIMELINE = """<div class="timeline">
          <span class="timeline__line" aria-hidden="true"><i id="timelineFill"></i></span>

          <article class="timeline__item" data-reveal>
            <span class="timeline__dot" aria-hidden="true"></span>
            <div class="timeline__when">
              <span>geexar</span>
              <span>Jun 2026 — now</span>
            </div>
            <div class="timeline__what">
              <h3>Frontend Developer <em>· geexar</em></h3>
              <p>
                Front-end features for Benaa, Dr Wael Mansour's website, geecard,
                Next Play Digital and the Panda admin dashboard: reusable
                React components, responsive layouts and REST API integration.
              </p>
            </div>
          </article>

          <article class="timeline__item" data-reveal>
            <span class="timeline__dot" aria-hidden="true"></span>
            <div class="timeline__when">
              <span>Insight</span>
              <span>May — Jun 2026</span>
            </div>
            <div class="timeline__what">
              <h3>Frontend Developer <em>· Insight, El Mansoura</em></h3>
              <p>
                Full-time front-end development role at Insight, working in the
                team in El Mansoura.
              </p>
            </div>
          </article>

          <article class="timeline__item" data-reveal>
            <span class="timeline__dot" aria-hidden="true"></span>
            <div class="timeline__when">
              <span>Freelance</span>
              <span>Jan 2026 — now</span>
            </div>
            <div class="timeline__what">
              <h3>Frontend Developer <em>· Freelance</em></h3>
              <p>
                Delivered 8+ landing pages and small web applications for
                clients with React, JavaScript and Tailwind CSS. Turned
                requirements into responsive interfaces and fixed cross-browser
                issues until they behaved everywhere.
              </p>
            </div>
          </article>

          <article class="timeline__item" data-reveal>
            <span class="timeline__dot" aria-hidden="true"></span>
            <div class="timeline__when">
              <span>Zikola</span>
              <span>Feb — Apr 2026</span>
            </div>
            <div class="timeline__what">
              <h3>Frontend Developer Intern <em>· Zikola, Mansoura</em></h3>
              <p>
                Built interactive UI components with React and TypeScript and
                managed application state with Redux Toolkit. Worked with the
                team on usability and front-end performance.
              </p>
            </div>
          </article>

          <article class="timeline__item" data-reveal>
            <span class="timeline__dot" aria-hidden="true"></span>
            <div class="timeline__when">
              <span>Codveda</span>
              <span>Jun — Aug 2024</span>
            </div>
            <div class="timeline__what">
              <h3>Front-End Intern <em>· Codveda</em></h3>
              <p>
                Developed React and JavaScript UI components and worked with the
                team on responsive layouts.
              </p>
            </div>
          </article>

          <article class="timeline__item" data-reveal>
            <span class="timeline__dot" aria-hidden="true"></span>
            <div class="timeline__when">
              <span>Delta University</span>
              <span>2021 — 2025</span>
            </div>
            <div class="timeline__what">
              <h3>B.Sc. Artificial Intelligence <em>· Delta University for Science and Technology</em></h3>
              <p>
                Graduated 2025 with a grade of very good. Front-End Certificate,
                SEF Academy (2025).
              </p>
            </div>
          </article>
        </div>"""


def patch_index(h):
    h = sub1(
        h,
        r'<p class="hero__lede"[^>]*>.*?</p>',
        '<p class="hero__lede" data-reveal style="--d: 120ms">\n            '
        + HERO
        + "\n          </p>",
        "hero lede",
    )
    h = sub1(
        h,
        r'<p class="about__lead"[^>]*>.*?</p>',
        '<p class="about__lead" data-split-lines>\n            '
        + ABOUT_LEAD
        + "\n          </p>",
        "about lead",
    )
    h = sub1(
        h,
        r'<div class="about__cols">.*?</div>',
        '<div class="about__cols">\n            <p data-reveal>\n              '
        + ABOUT_P1
        + '\n            </p>\n            <p data-reveal style="--d: 100ms">\n              '
        + ABOUT_P2
        + "\n            </p>\n          </div>",
        "about cols",
    )
    h = sub1(h, r'<div class="courses"[^>]*>.*?</div>\s*</section>', SKILLS + "\n      </section>", "skills")
    h = sub1(h, r'<div class="timeline">.*?</div>\s*</section>', TIMELINE + "\n      </section>", "timeline")

    # project descriptions and tags, anchored on the card heading
    cards = [
        (
            "Benaa",
            "Front-end work on a multi-supplier marketplace for construction and "
            "finishing materials: location-based product categories, cart, "
            "quick price-quote requests and service-provider registration.",
            ["Marketplace", "Location", "Quotes", "Cart"],
        ),
        (
            "Dr Wael Mansour",
            "Front-end work on an Arabic website for a bone tumour surgeon: "
            "appointment booking, services, health articles and videos, patient "
            "reviews, FAQs, WhatsApp contact and clinic map.",
            ["Healthcare", "Booking", "Articles", "Arabic RTL"],
        ),
        (
            "Next Play Digital (NPD)",
            "Front-end work on an e-commerce marketplace for electronics, books "
            "and digital cards: product search, category browsing, best sellers, "
            "cart, user account and WhatsApp support.",
            ["E-commerce", "Search", "Cart", "Account"],
        ),
        (
            "geecard",
            "Front-end work on a storefront for gift cards and game top-ups: "
            "category navigation, best sellers, featured offers and a brand "
            "showcase.",
            ["Gift cards", "Top-ups", "Offers"],
        ),
        (
            "Panda",
            "Front-end work on the admin dashboard of an e-commerce platform: "
            "Arabic sign-in with remember-me and password recovery, plus tables, "
            "forms and data views.",
            ["Admin", "Auth", "Tables", "Forms"],
        ),
    ]
    h = sub1(
        h,
        r'<title>[^<]*</title>',
        "<title>Tarek Eltohamy - Front-End Developer (React, Next.js, TypeScript)</title>",
        "title",
    )
    # Next.js re-applies its metadata on hydration from the payload, so the
    # old title string is replaced there too.
    h = re.sub(
        r"Tarek Eltohamy - Front-End Developer(?! \()",
        "Tarek Eltohamy - Front-End Developer (React, Next.js, TypeScript)",
        h,
    )
    for title, desc, tags in cards:
        tag_html = '<ul class="tags">' + "".join("<li>%s</li>" % t for t in tags) + "</ul>"
        pattern = (
            r'(<h3>' + re.escape(title) + r'</h3>\s*)<p>.*?</p>(\s*)'
            r'<ul class="tags">.*?</ul>'
        )
        h = sub1(h, pattern, lambda m, d=desc, t=tag_html: m.group(1) + "<p>" + d + "</p>" + m.group(2) + t, "project " + title)
        back = r'(<div class="project__back"><b>' + re.escape(title) + r'</b>\s*)<ul class="tags">.*?</ul>'
        h = sub1(h, back, lambda m, t=tag_html: m.group(1) + t, "card back " + title)
    return h


# ---------------------------------------------------------------- about.html
ABOUT_PAGE_WHO = """Since then I've worked as a front-end developer at
            <strong>geexar</strong>, working on Benaa, Dr Wael
            Mansour's website, geecard, Next Play Digital and the Panda admin
            dashboard, after a full-time
            role at <strong>Insight</strong>, a React and TypeScript internship
            at <strong>Zikola</strong>, a UI internship at
            <strong>Codveda</strong> in the summer of 2024, and
            <strong>8+ landing pages and small web apps</strong> delivered for
            clients as a freelancer. Along the way I've worked on a
            construction-materials marketplace, a medical practice website,
            admin dashboards and e-commerce storefronts. Most of that is React
            and Next.js, written in TypeScript, styled with Tailwind CSS."""

ABOUT_PAGE_EXP = """<h3>Frontend Developer — geexar (Jun 2026 – present)</h3>
          <p>
            Front-end features for Benaa, Dr Wael Mansour's website, geecard,
            Next Play Digital and the Panda admin dashboard: reusable React
            components, responsive layouts and REST API integration.
          </p>

          <h3>Frontend Developer — Insight, El Mansoura (May – Jun 2026)</h3>
          <p>
            Full-time front-end development role at Insight, working in the team
            in El Mansoura.
          </p>

          <h3>Frontend Developer — Freelance (Jan 2026 – present)</h3>
          <p>
            Delivered 8+ landing pages and small web applications for clients
            with React, JavaScript and Tailwind CSS. Translated client
            requirements into responsive interfaces and worked through
            cross-browser compatibility until the pages behaved everywhere.
          </p>

          <h3>Frontend Developer Intern — Zikola, Mansoura (Feb – Apr 2026)</h3>
          <p>
            Built interactive UI components with React and TypeScript and
            managed application state with Redux Toolkit. Worked with the team on
            usability and front-end performance.
          </p>

          <h3>Front-End Intern — Codveda (Jun – Aug 2024)</h3>
          <p>
            Developed React and JavaScript UI components and worked with the team
            on responsive layouts.
          </p>"""

ABOUT_PAGE_PROJECTS = """<ul>
            <li>
              <a href="https://benaa.com.sa" target="_blank" rel="noopener">Benaa</a>
              — multi-supplier marketplace for construction materials, with price-quote requests and a cart.
            </li>
            <li>
              <a href="https://drwaelmansour.com" target="_blank" rel="noopener">Dr Wael Mansour</a>
              — Arabic website for a bone tumour surgeon, with booking, articles, reviews and FAQs.
            </li>
            <li>
              <a href="https://next-play-digital.geexar.dev" target="_blank" rel="noopener">Next Play Digital (NPD)</a>
              — e-commerce marketplace with search, categories, cart and account.
            </li>
            <li>
              <a href="https://giftcards-f.geexar.dev" target="_blank" rel="noopener">geecard</a>
              — gift cards and game top-ups storefront.
            </li>
            <li>
              <a href="https://panda-s.geexar.dev" target="_blank" rel="noopener">Panda</a>
              — sign-in-protected admin dashboard for an e-commerce platform.
            </li>
          </ul>"""


def patch_about(h):
    h = sub1(h, r"<p>\s*Since then I've worked as a front-end intern.*?</p>", "<p>\n            " + ABOUT_PAGE_WHO + "\n          </p>", "about page who")
    h = sub1(
        h,
        r'<h3>Front-End Developer — Geexar.*?<h3>Front-End Intern — Codveda.*?</p>',
        ABOUT_PAGE_EXP,
        "about page experience",
    )
    h = sub1(h, r'<h2>Selected projects</h2>\s*<ul>.*?</ul>', "<h2>Selected projects</h2>\n          " + ABOUT_PAGE_PROJECTS, "about page projects")
    h = sub1(h, r"\(Panda and a second analytics\s+dashboard\)", "(mainly the Panda dashboard)", "about dashboards")
    h = sub1(h, r"from a medical practice site to\s+single-page", "including single-page", "about landing pages")
    old = r"A construction-materials marketplace \(Benaa\).*?landing\s+pages\."
    new = ("Benaa (construction-materials marketplace), Dr Wael Mansour's medical "
           "website, Next Play Digital, geecard and the Panda admin dashboard, "
           "plus client landing pages.")
    h, n = re.subn(old, new, h, flags=re.S)
    if n != 2:
        raise SystemExit("content.py: about FAQ matched %d times" % n)
    return h


def patch_cv(h):
    """Point the Download CV button at the current cv.pdf kept beside this file."""
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "cv.pdf")
    with open(path, "rb") as f:
        data = base64.b64encode(f.read()).decode("ascii")
    return sub1(h, r"data:application/pdf;base64,[A-Za-z0-9+/=]+",
                lambda m: "data:application/pdf;base64," + data, "cv")


def main():
    index = os.path.join(ROOT, "index.html")
    about = os.path.join(ROOT, "about.html")
    h = io.open(index, encoding="utf-8").read()
    h = patch_cv(patch_index(h))
    io.open(index, "w", encoding="utf-8").write(h)
    print("content.py: index.html rewritten")
    if os.path.exists(about):
        a = io.open(about, encoding="utf-8").read()
        a = patch_about(a)
        io.open(about, "w", encoding="utf-8").write(a)
        print("content.py: about.html rewritten")


if __name__ == "__main__":
    main()
