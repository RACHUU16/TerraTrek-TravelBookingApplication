(function () {
  var root = document.getElementById('my-bookings-root');
  if (!root || !window.BookingsStore) return;

  var listEl = document.getElementById('my-bookings-list');
  var emptyEl = document.getElementById('my-bookings-empty');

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

  function badgeClass(status) {
    if (status === 'Cancelled') return 'bg-red-100 text-red-800';
    return 'bg-yellow-100 text-yellow-900';
  }

  function render() {
    var bookings = BookingsStore.sortLatestFirst(BookingsStore.load());
    listEl.innerHTML = '';
    if (!bookings.length) {
      emptyEl.classList.remove('hidden');
      return;
    }
    emptyEl.classList.add('hidden');

    for (var i = 0; i < bookings.length; i++) {
      var b = bookings[i];
      var status = b.status || 'Pending';
      var travelRange =
        BookingsStore.formatDisplayDate(b.startDate) +
        ' - ' +
        BookingsStore.formatDisplayDate(b.endDate);
      var bookingWhen = BookingsStore.formatDisplayDate(b.bookingDate);

      var cancelBlock =
        status === 'Pending'
          ? '<div class="mt-8 flex justify-end"><button type="button" class="cancel-booking-btn inline-flex items-center rounded-md bg-red-600 px-4 py-2 text-sm font-semibold text-white shadow-sm transition hover:bg-red-700 focus:outline-none focus:ring-2 focus:ring-red-500 focus:ring-offset-2" data-id="' +
            escapeAttr(b.id) +
            '">Cancel Booking</button></div>'
          : '';

      var card = document.createElement('div');
      card.className =
        'overflow-hidden rounded-xl border border-gray-100 bg-white shadow-md';
      card.innerHTML =
        '<div class="p-6 sm:p-8">' +
        '<div class="flex flex-col gap-3 sm:flex-row sm:items-start sm:justify-between">' +
        '<h3 class="text-xl font-bold text-indigo-950">' +
        escapeHtml(b.tripName) +
        '</h3>' +
        '<span class="inline-flex w-fit shrink-0 rounded-full px-3 py-1 text-sm font-semibold ' +
        badgeClass(status) +
        '">' +
        escapeHtml(status) +
        '</span></div>' +
        '<p class="mt-2 text-sm text-gray-500">Booking Date: ' +
        escapeHtml(bookingWhen) +
        '</p>' +
        '<div class="mt-6 grid grid-cols-1 gap-8 md:grid-cols-2 md:gap-12">' +
        '<div class="space-y-5">' +
        '<div><p class="text-sm text-gray-500">Destination</p>' +
        '<p class="mt-1 text-sm font-medium leading-relaxed text-gray-900">' +
        escapeHtml(b.destination) +
        '</p></div>' +
        '<div><p class="text-sm text-gray-500">Number of Tickets</p>' +
        '<p class="mt-1 text-sm font-semibold text-gray-900">' +
        escapeHtml(String(b.tickets)) +
        '</p></div></div>' +
        '<div class="space-y-5">' +
        '<div><p class="text-sm text-gray-500">Travel Dates</p>' +
        '<p class="mt-1 text-sm font-medium text-gray-900">' +
        escapeHtml(travelRange) +
        '</p></div>' +
        '<div><p class="text-sm text-gray-500">Total Price</p>' +
        '<p class="mt-1 text-lg font-bold text-indigo-600">' +
        escapeHtml(BookingsStore.formatRupee(b.totalPrice)) +
        '</p></div></div></div>' +
        cancelBlock +
        '</div>';

      listEl.appendChild(card);
    }

    var cancelBtns = listEl.querySelectorAll('.cancel-booking-btn');
    for (var j = 0; j < cancelBtns.length; j++) {
      cancelBtns[j].addEventListener('click', function (ev) {
        var id = ev.currentTarget.getAttribute('data-id');
        if (id) BookingsStore.cancel(id);
        render();
      });
    }
  }

  render();
  window.addEventListener('storage', function (e) {
    if (e.key === BookingsStore.LS_KEY) render();
  });
})();
