/* Workbench: builds the hero specimen from the project cards already in the
   page. No project data is retyped here. */
(function () {
  'use strict';
  var root = document.documentElement;
  var hero = document.getElementById('hero');
  var work = document.getElementById('work');
  if (!hero || !work) return;

  var cards = [].slice.call(work.querySelectorAll('.project'));
  if (cards.length < 2) return;

  var projects = cards.map(function (card) {
    var a = card.querySelector('a.project__link');
    var img = card.querySelector('.project__media img');
    var h3 = card.querySelector('.project__body h3');
    var p = card.querySelector('.project__body p');
    var tags = [].slice.call(card.querySelectorAll('.tags li')).map(function (li) { return li.textContent.trim(); });
    var index = card.querySelector('.project__index');
    return {
      href: a ? a.getAttribute('href') : '#',
      src: img ? img.getAttribute('src') : '',
      alt: img ? img.getAttribute('alt') || '' : '',
      title: h3 ? h3.textContent.trim() : 'Project',
      desc: p ? p.textContent.replace(/\s+/g, ' ').trim() : '',
      tags: tags,
      num: index ? index.textContent.trim() : ''
    };
  });

  var spec = document.createElement('div');
  spec.className = 'wb-spec';
  spec.setAttribute('role', 'group');
  spec.setAttribute('aria-label', 'Selected work preview');
  var tabs = projects.map(function (p, i) {
    return '<button type="button" class="wb-spec__tab" role="tab" aria-selected="' + (i === 0 ? 'true' : 'false') +
      '" data-i="' + i + '" id="wb-tab-' + i + '">' + p.title + '</button>';
  }).join('');
  var imgs = projects.map(function (p, i) {
    return '<img src="' + p.src + '" alt="' + p.alt.replace(/"/g, '&quot;') + '" data-i="' + i + '"' + (i === 0 ? ' data-on="1"' : '') + ' loading="eager" />';
  }).join('');
  spec.innerHTML =
    '<div class="wb-spec__head"><p class="wb-spec__title">Selected work</p>' +
    '<span class="wb-spec__count" data-count>01 / ' + String(projects.length).padStart(2, '0') + '</span></div>' +
    '<div class="wb-spec__tabs" role="tablist">' + tabs + '</div>' +
    '<div class="wb-spec__view">' + imgs + '</div>' +
    '<div class="wb-spec__foot"><span class="wb-spec__note" data-note></span>' +
    '<a class="wb-spec__open" data-open href="' + projects[0].href + '" target="_blank" rel="noopener">Open live site &#8599;</a></div>';

  var visual = hero.querySelector('.hero__visual');
  var inner = hero.querySelector('.hero__inner') || hero;
  var visualUsable = visual && getComputedStyle(visual).display !== 'none';
  if (visualUsable) visual.insertBefore(spec, visual.firstChild);
  else inner.appendChild(spec);

  var tabEls = [].slice.call(spec.querySelectorAll('.wb-spec__tab'));
  var imgEls = [].slice.call(spec.querySelectorAll('.wb-spec__view img'));
  var noteEl = spec.querySelector('[data-note]');
  var openEl = spec.querySelector('[data-open]');
  var countEl = spec.querySelector('[data-count]');

  function select(i, focus) {
    tabEls.forEach(function (b, j) { b.setAttribute('aria-selected', j === i ? 'true' : 'false'); });
    imgEls.forEach(function (im, j) { im.setAttribute('data-on', j === i ? '1' : '0'); });
    var p = projects[i];
    var idx = String(i + 1).padStart(2, '0') + ' / ' + String(projects.length).padStart(2, '0');
    noteEl.textContent = idx + '  \u00b7  ' + (p.desc.length > 66 ? p.desc.slice(0, 64).replace(/[,;:\s]+$/, '') + '\u2026' : p.desc);
    openEl.href = p.href;
    countEl.textContent = idx;
    if (focus) tabEls[i].focus();
  }
  tabEls.forEach(function (b, i) {
    b.addEventListener('click', function () { select(i); });
    b.addEventListener('keydown', function (e) {
      if (e.key === 'ArrowRight' || e.key === 'ArrowLeft') {
        e.preventDefault();
        var n = (i + (e.key === 'ArrowRight' ? 1 : -1) + projects.length) % projects.length;
        select(n, true);
      }
    });
  });
  select(0);

  [].slice.call(hero.querySelectorAll('div,aside,figure')).forEach(function (el) {
    if (el.contains(spec) || spec.contains(el)) return;
    var cs = getComputedStyle(el);
    if ((cs.position === 'absolute' || cs.position === 'fixed') &&
        /front-end developer/i.test(el.textContent || '')) {
      el.style.display = 'none';
    }
  });
})();
