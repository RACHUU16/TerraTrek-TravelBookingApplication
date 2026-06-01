(function () {
  function init() {
    var payloadEl = document.getElementById('trip-detail-payload');
    if (!payloadEl || !window.BookingsStore) return;

    var trip = JSON.parse(payloadEl.textContent);
    var qtyInput = document.getElementById('ticket-qty');
    var btnMinus = document.getElementById('ticket-minus');
    var btnPlus = document.getElementById('ticket-plus');
    var totalEl = document.getElementById('booking-total-price');
    var bookBtn = document.getElementById('book-now-btn');
    var confirmEl = document.getElementById('booking-confirmation');
    var authModal = document.getElementById('auth-modal');
    var closeAuthModalBtn = document.getElementById('close-auth-modal');

    var maxP = Math.max(1, parseInt(trip.maxParticipants, 10) || 1);
    var price = Number(trip.pricePerPerson);
    var lockUntil = 0;

    // Authentication check
    function isUserAuthenticated() {
      return window.userIsAuthenticated === true;
    }

    function showAuthModal() {
      if (authModal) {
        authModal.classList.remove('hidden');
        document.body.style.overflow = 'hidden';
      }
    }

    function hideAuthModal() {
      if (authModal) {
        authModal.classList.add('hidden');
        document.body.style.overflow = 'auto';
      }
    }

    function getQty() {
      var n = parseInt(qtyInput.value, 10);
      if (isNaN(n) || n < 1) return 1;
      if (n > maxP) return maxP;
      return n;
    }

    function setQty(n) {
      qtyInput.value = String(n);
      syncUi();
    }

    function syncUi() {
      var q = getQty();
      qtyInput.value = String(q);
      btnMinus.disabled = q <= 1;
      btnPlus.disabled = q >= maxP;
      var total = price * q;
      totalEl.textContent = BookingsStore.formatRupee(total);
      bookBtn.disabled = q < 1 || Date.now() < lockUntil;
    }

    btnMinus.addEventListener('click', function () {
      setQty(getQty() - 1);
    });
    btnPlus.addEventListener('click', function () {
      setQty(getQty() + 1);
    });
    qtyInput.addEventListener('input', function () {
      var raw = parseInt(qtyInput.value, 10);
      if (isNaN(raw) || raw < 1) {
        qtyInput.value = '1';
      } else if (raw > maxP) {
        qtyInput.value = String(maxP);
      }
      syncUi();
    });

    bookBtn.addEventListener('click', function () {
      // Check if user is authenticated
      if (!isUserAuthenticated()) {
        showAuthModal();
        return;
      }

      if (Date.now() < lockUntil) return;
      var q = getQty();
      if (q < 1) return;
      bookBtn.disabled = true;
      try {
        BookingsStore.addBooking({
          tripId: trip.tripId,
          tripName: trip.tripName,
          destination:
            trip.destinationNumbered ||
            trip.destinationPlaces ||
            trip.destination,
          startDate: trip.startDate,
          endDate: trip.endDate,
          pricePerPerson: price,
          tickets: q,
          totalPrice: price * q,
          image: trip.image,
        });
        lockUntil = Date.now() + 1200;
        if (confirmEl) {
          confirmEl.classList.remove('hidden');
          confirmEl.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
        }
      } finally {
        setTimeout(function () {
          syncUi();
        }, 400);
      }
    });

    // Close modal functionality
    if (closeAuthModalBtn) {
      closeAuthModalBtn.addEventListener('click', hideAuthModal);
    }

    // Close modal when clicking outside (on the backdrop)
    if (authModal) {
      authModal.addEventListener('click', function (e) {
        if (e.target === authModal) {
          hideAuthModal();
        }
      });
    }

    // Close modal with Escape key
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && authModal && !authModal.classList.contains('hidden')) {
        hideAuthModal();
      }
    });

    syncUi();
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', init);
  } else {
    init();
  }
})();
