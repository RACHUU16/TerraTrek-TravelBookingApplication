/**
 * Trips page: category-first browse, client-side search, filters, and ranking.
 */
(function () {
  const root = document.getElementById('trips-explorer');
  if (!root) return;

  const tripsDataEl = document.getElementById('trips-data');
  const categoriesDataEl = document.getElementById('trip-categories-data');
  if (!tripsDataEl || !categoriesDataEl) return;

  const ALL_TRIPS = JSON.parse(tripsDataEl.textContent);
  const CATEGORIES = JSON.parse(categoriesDataEl.textContent);

  const categoryStage = document.getElementById('category-stage');
  const browseStage = document.getElementById('browse-stage');
  const categoryTabRow = document.getElementById('category-tab-row');
  const backBtn = document.getElementById('back-to-categories');
  const browseHeading = document.getElementById('browse-heading');
  const searchInput = document.getElementById('trip-search');
  const dayFilter = document.getElementById('filter-days');
  const priceMin = document.getElementById('filter-price-min');
  const priceMax = document.getElementById('filter-price-max');
  const clearBtn = document.getElementById('clear-filters');
  const resultsEl = document.getElementById('trip-results');
  const emptyEl = document.getElementById('trips-empty-state');
  const resultCountEl = document.getElementById('trip-result-count');

  let selectedCategory = null;

  function tokenize(str) {
    return String(str || '')
      .toLowerCase()
      .split(/[\s,./|&+]+/)
      .filter(function (t) {
        return t.length >= 2;
      });
  }

  function destinationHints(destination) {
    return tokenize(destination);
  }

  function directSearchScore(trip, qRaw) {
    const q = String(qRaw || '')
      .trim()
      .toLowerCase();
    if (!q) return 0;
    const dest = (trip.destination || '').toLowerCase();
    const title = (trip.title || '').toLowerCase();
    const desc = (trip.description || '').toLowerCase();
    let score = 0;
    if (dest === q) score += 5000;
    else if (dest.startsWith(q)) score += 4200;
    else if (dest.includes(q)) score += 3600;
    else if (title === q) score += 3400;
    else if (title.includes(q)) score += 2800;
    else if (desc.includes(q)) score += 900;

    const qTokens = tokenize(qRaw);
    for (let i = 0; i < qTokens.length; i++) {
      const tok = qTokens[i];
      if (tok.length < 2) continue;
      const w = Math.min(tok.length, 12);
      if (dest.includes(tok)) score += 400 + w * 15;
      else if (title.includes(tok)) score += 280 + w * 10;
      else if (desc.includes(tok)) score += 80 + w * 4;
    }
    return score;
  }

  function collectRegionTokensFromTrips(tripsSubset) {
    const bag = Object.create(null);
    for (let i = 0; i < tripsSubset.length; i++) {
      const parts = tokenize(tripsSubset[i].destination || '');
      for (let j = 0; j < parts.length; j++) {
        const p = parts[j];
        if (p.length >= 3) bag[p] = true;
      }
    }
    return Object.keys(bag);
  }

  function relatedBoost(trip, regionTokens) {
    if (!regionTokens.length) return 0;
    const dest = (trip.destination || '').toLowerCase();
    const title = (trip.title || '').toLowerCase();
    let b = 0;
    for (let i = 0; i < regionTokens.length; i++) {
      const r = regionTokens[i];
      if (dest.includes(r)) b += 520;
      else if (title.includes(r)) b += 200;
    }
    return b;
  }

  function rankTrips(trips, qRaw) {
    const q = String(qRaw || '').trim();
    if (!q) {
      return trips
        .map(function (t) {
          return { trip: t, score: 0 };
        })
        .sort(function (a, b) {
          if (a.trip.price !== b.trip.price) return a.trip.price - b.trip.price;
          return a.trip.title.localeCompare(b.trip.title);
        })
        .map(function (x) {
          return x.trip;
        });
    }

    const scored = trips.map(function (t) {
      return { trip: t, score: directSearchScore(t, q) };
    });
    scored.sort(function (a, b) {
      return b.score - a.score;
    });
    const maxScore = scored.length ? scored[0].score : 0;
    if (maxScore === 0) {
      return scored
        .sort(function (a, b) {
          return a.trip.title.localeCompare(b.trip.title);
        })
        .map(function (x) {
          return x.trip;
        });
    }
    const threshold = maxScore * 0.35;
    const leaders = scored.filter(function (x) {
      return x.score >= threshold && x.score > 0;
    });
    const leadersTrips = leaders.map(function (x) {
      return x.trip;
    });
    const regionTokens = collectRegionTokensFromTrips(leadersTrips);

    for (let i = 0; i < scored.length; i++) {
      if (scored[i].score < threshold || scored[i].score === 0) {
        scored[i].score += relatedBoost(scored[i].trip, regionTokens);
      }
    }
    scored.sort(function (a, b) {
      if (b.score !== a.score) return b.score - a.score;
      return a.trip.title.localeCompare(b.trip.title);
    });
    return scored.map(function (x) {
      return x.trip;
    });
  }

  function matchesDayBucket(days, bucket) {
    if (!bucket) return true;
    if (bucket === '2-3') return days >= 2 && days <= 3;
    if (bucket === '4-5') return days >= 4 && days <= 5;
    if (bucket === '6+') return days >= 6;
    return true;
  }

  function matchesPrice(trip, minV, maxV) {
    const p = trip.price;
    if (minV !== '' && !isNaN(minV) && p < minV) return false;
    if (maxV !== '' && !isNaN(maxV) && p > maxV) return false;
    return true;
  }

  function matchesSearchFilter(trip, qRaw) {
    const raw = String(qRaw || '').trim();
    if (!raw) return true;
    const blob =
      (trip.title || '') +
      ' ' +
      (trip.destination || '') +
      ' ' +
      (trip.description || '');
    const lower = blob.toLowerCase();
    const q = raw.toLowerCase();
    if (lower.includes(q)) return true;
    const tokens = tokenize(raw).filter(function (t) {
      return t.length >= 2;
    });
    if (!tokens.length) return true;
    for (let i = 0; i < tokens.length; i++) {
      if (!lower.includes(tokens[i])) return false;
    }
    return true;
  }

  function tripsForCategory(catId) {
    return ALL_TRIPS.filter(function (t) {
      return t.seasons && t.seasons.indexOf(catId) !== -1;
    });
  }

  function formatPriceInr(n) {
    const x = Number(n);
    if (isNaN(x)) return '0.00';
    return x.toLocaleString('en-IN', {
      minimumFractionDigits: 2,
      maximumFractionDigits: 2,
    });
  }

  function renderTripCard(trip) {
    const desc = trip.description || '';
    const short =
      desc.length > 160 ? desc.slice(0, 157).trim() + '…' : desc;
    const priceLabel = '₹' + formatPriceInr(trip.price);
    const wrap = document.createElement('article');
    wrap.className =
      'group flex h-full flex-col overflow-hidden rounded-xl border border-gray-100 bg-white shadow-[0_4px_14px_rgba(0,0,0,0.08)] transition duration-300 hover:-translate-y-0.5 hover:shadow-[0_8px_24px_rgba(0,0,0,0.12)]';
    wrap.innerHTML =
      '<div class="relative aspect-[16/10] w-full overflow-hidden bg-gray-100">' +
      '<img src="' +
      escapeAttr(trip.image) +
      '" alt="" class="h-full w-full object-cover transition duration-500 group-hover:scale-[1.03]">' +
      '</div>' +
      '<div class="flex flex-1 flex-col px-5 pb-5 pt-4 sm:px-6 sm:pb-6 sm:pt-5">' +
      '<h2 class="text-xl font-bold tracking-tight text-slate-900">' +
      escapeHtml(trip.title) +
      '</h2>' +
      '<p class="mt-2 flex-1 text-sm leading-relaxed text-gray-600">' +
      escapeHtml(short) +
      '</p>' +
      '<div class="mt-5 flex items-center justify-between gap-3 border-t border-gray-100 pt-4">' +
      '<span class="text-xl font-bold text-indigo-600 sm:text-2xl">' +
      escapeHtml(priceLabel) +
      '</span>' +
      '<a href="' +
      escapeAttr(trip.detailUrl) +
      '" class="inline-flex flex-shrink-0 items-center rounded-lg bg-indigo-600 px-4 py-2.5 text-sm font-semibold text-white shadow-sm transition hover:bg-indigo-700 focus:outline-none focus:ring-2 focus:ring-indigo-500 focus:ring-offset-2">' +
      'View Details</a>' +
      '</div></div>';
    return wrap;
  }

  function escapeHtml(s) {
    return String(s)
      .replace(/&/g, '&amp;')
      .replace(/</g, '&lt;')
      .replace(/>/g, '&gt;')
      .replace(/"/g, '&quot;');
  }

  function escapeAttr(s) {
    return escapeHtml(s).replace(/'/g, '&#39;');
  }

  function applyFiltersAndRender() {
    if (!selectedCategory) return;
    let list = tripsForCategory(selectedCategory);

    const q = searchInput.value;
    const dBucket = dayFilter.value;
    const minP = priceMin.value === '' ? '' : parseFloat(priceMin.value);
    const maxP = priceMax.value === '' ? '' : parseFloat(priceMax.value);

    list = list.filter(function (t) {
      return (
        matchesDayBucket(t.days, dBucket) &&
        matchesPrice(t, minP, maxP) &&
        matchesSearchFilter(t, q)
      );
    });

    list = rankTrips(list, q);

    resultsEl.innerHTML = '';
    if (!list.length) {
      emptyEl.classList.remove('hidden');
      resultCountEl.textContent = '0 packages';
    } else {
      emptyEl.classList.add('hidden');
      resultCountEl.textContent =
        list.length + ' package' + (list.length === 1 ? '' : 's');
      const frag = document.createDocumentFragment();
      for (let i = 0; i < list.length; i++) {
        frag.appendChild(renderTripCard(list[i]));
      }
      resultsEl.appendChild(frag);
    }
  }

  function setCategoryTabStyles() {
    const tabs = categoryTabRow.querySelectorAll('[data-category-tab]');
    for (let i = 0; i < tabs.length; i++) {
      const el = tabs[i];
      const id = el.getAttribute('data-category-tab');
      const active = id === selectedCategory;
      el.classList.toggle('ring-2', active);
      el.classList.toggle('ring-indigo-500', active);
      el.classList.toggle('ring-offset-2', active);
      el.classList.toggle('bg-indigo-50', active);
      el.classList.toggle('border-indigo-300', active);
    }
  }

  function openBrowse(catId) {
    const switching = selectedCategory !== null && selectedCategory !== catId;
    selectedCategory = catId;
    if (switching) {
      searchInput.value = '';
      dayFilter.value = '';
      priceMin.value = '';
      priceMax.value = '';
    }
    const meta = CATEGORIES.find(function (c) {
      return c.id === catId;
    });
    browseHeading.textContent = meta ? meta.name + ' getaways' : 'Trips';
    categoryStage.classList.add('hidden');
    browseStage.classList.remove('hidden');
    requestAnimationFrame(function () {
      browseStage.classList.remove('opacity-0', 'translate-y-3');
    });
    setCategoryTabStyles();
    applyFiltersAndRender();
  }

  function closeBrowse() {
    selectedCategory = null;
    browseStage.classList.add('opacity-0', 'translate-y-3');
    setTimeout(function () {
      browseStage.classList.add('hidden');
      categoryStage.classList.remove('hidden');
    }, 220);
  }

  function clearFilters() {
    searchInput.value = '';
    dayFilter.value = '';
    priceMin.value = '';
    priceMax.value = '';
    applyFiltersAndRender();
  }

  /* Build category cards */
  const catGrid = document.getElementById('category-card-grid');
  if (catGrid) {
    CATEGORIES.forEach(function (cat) {
      const btn = document.createElement('button');
      btn.type = 'button';
      btn.className =
        'group relative text-left rounded-xl overflow-hidden shadow-lg focus:outline-none focus:ring-2 focus:ring-indigo-500 focus:ring-offset-2 transition transform hover:-translate-y-1 hover:shadow-xl';
      btn.setAttribute('aria-label', 'Browse ' + cat.name + ' trips');
      btn.innerHTML =
        '<span class="block aspect-[16/10] w-full bg-gray-200">' +
        '<img src="' +
        escapeAttr(cat.image) +
        '" alt="" class="h-full w-full object-cover transition duration-500 group-hover:scale-105">' +
        '</span>' +
        '<span class="absolute inset-0 bg-gradient-to-t from-black/75 via-black/20 to-transparent"></span>' +
        '<span class="absolute bottom-0 left-0 right-0 p-5 sm:p-6">' +
        '<span class="block text-2xl font-bold text-white">' +
        escapeHtml(cat.name) +
        '</span>' +
        '<span class="mt-1 block text-sm text-white/90">' +
        escapeHtml(cat.tagline) +
        '</span></span>';
      btn.addEventListener('click', function () {
        openBrowse(cat.id);
      });
      catGrid.appendChild(btn);
    });
  }

  /* Category tabs inside browse */
  if (categoryTabRow) {
    CATEGORIES.forEach(function (cat) {
      const tab = document.createElement('button');
      tab.type = 'button';
      tab.setAttribute('data-category-tab', cat.id);
      tab.className =
        'shrink-0 rounded-lg border border-gray-200 bg-white px-4 py-2 text-sm font-medium text-gray-700 transition hover:border-indigo-300 hover:bg-gray-50';
      tab.textContent = cat.name;
      tab.addEventListener('click', function () {
        openBrowse(cat.id);
      });
      categoryTabRow.appendChild(tab);
    });
  }

  if (backBtn) {
    backBtn.addEventListener('click', closeBrowse);
  }

  [searchInput, dayFilter, priceMin, priceMax].forEach(function (el) {
    if (!el) return;
    el.addEventListener('input', applyFiltersAndRender);
    el.addEventListener('change', applyFiltersAndRender);
  });

  if (clearBtn) {
    clearBtn.addEventListener('click', clearFilters);
  }

  browseStage.classList.add('opacity-0', 'translate-y-3', 'transition', 'duration-300', 'ease-out');
})();
