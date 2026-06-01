/**
 * localStorage-backed bookings (key: myBookings).
 */
(function (global) {
  var LS_KEY = 'myBookings';

  function load() {
    try {
      var raw = localStorage.getItem(LS_KEY);
      if (!raw) return [];
      var data = JSON.parse(raw);
      return Array.isArray(data) ? data : [];
    } catch (e) {
      return [];
    }
  }

  function save(bookings) {
    localStorage.setItem(LS_KEY, JSON.stringify(bookings));
  }

  function sortLatestFirst(bookings) {
    return bookings.slice().sort(function (a, b) {
      return new Date(b.bookingDate) - new Date(a.bookingDate);
    });
  }

  function formatRupee(n) {
    var x = Number(n);
    if (isNaN(x)) x = 0;
    return (
      '₹' +
      x.toLocaleString('en-IN', {
        minimumFractionDigits: 2,
        maximumFractionDigits: 2,
      })
    );
  }

  function formatDisplayDate(iso) {
    if (!iso) return '';
    var d = new Date(iso);
    if (isNaN(d.getTime())) return iso;
    return d.toLocaleDateString('en-US', {
      year: 'numeric',
      month: 'long',
      day: 'numeric',
    });
  }

  function addBooking(b) {
    var bookings = load();
    var row = {
      id:
        b.id ||
        (typeof global.crypto !== 'undefined' && global.crypto.randomUUID
          ? global.crypto.randomUUID()
          : String(Date.now()) + Math.random().toString(16).slice(2)),
      tripId: b.tripId,
      tripName: b.tripName,
      destination: b.destination,
      startDate: b.startDate,
      endDate: b.endDate,
      pricePerPerson: Number(b.pricePerPerson),
      tickets: Number(b.tickets),
      totalPrice: Number(b.totalPrice),
      bookingDate: b.bookingDate || new Date().toISOString(),
      status: 'Pending',
      image: b.image || '',
    };
    bookings.push(row);
    save(sortLatestFirst(bookings));
    return row;
  }

  function cancel(id) {
    var bookings = load().map(function (x) {
      if (x.id === id && x.status === 'Pending') {
        return Object.assign({}, x, { status: 'Cancelled' });
      }
      return x;
    });
    save(sortLatestFirst(bookings));
  }

  global.BookingsStore = {
    LS_KEY: LS_KEY,
    load: load,
    save: save,
    addBooking: addBooking,
    cancel: cancel,
    formatRupee: formatRupee,
    formatDisplayDate: formatDisplayDate,
    sortLatestFirst: sortLatestFirst,
  };
})(window);
