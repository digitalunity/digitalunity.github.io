(() => {
  'use strict';
  const planIds = ['starter', 'professional', 'business', 'founding'];
  const periods = ['monthly', 'annual'];
  const checkoutConfig = Object.create(null);
  let billing = 'monthly';
  const toggle = document.querySelector('.billing-toggle');
  const notice = document.getElementById('checkout-notice');
  const checkouts = Array.from(document.querySelectorAll('[data-checkout]'));
  function approvedURL(value) {
    if (typeof value !== 'string' || !value.trim()) return null;
    try {
      const url = new URL(value);
      if (url.protocol !== 'https:' || url.hostname !== 'pay.gocardless.com' ||
          url.username || url.password || url.port || url.hash ||
          url.pathname === '/' || url.pathname === '/preview') return null;
      return url.href;
    } catch (_) { return null; }
  }
  function render() {
    for (const period of periods) {
      document.querySelectorAll('[data-price-' + period + '], [data-billing-' + period + ']').forEach(el => {
        el.hidden = period !== billing;
      });
    }
    let active = 0;
    for (const block of checkouts) {
      const plan = block.dataset.checkout;
      const url = planIds.includes(plan) ? approvedURL(checkoutConfig[plan]?.[billing]) : null;
      const link = block.querySelector('.checkout-link');
      const button = block.querySelector('.checkout-disabled');
      const status = block.querySelector('.checkout-status');
      link.hidden = !url;
      button.hidden = !!url;
      if (url) {
        link.href = url;
        link.setAttribute('aria-label', link.textContent + ' (' + billing + '), GoCardless');
        status.textContent = 'Continue to GoCardless for payment authorisation.';
        active++;
      } else {
        link.removeAttribute('href');
        link.removeAttribute('aria-label');
        status.textContent = 'Online checkout not configured for ' + billing + ' billing.';
      }
    }
    notice.hidden = active === checkouts.length;
    notice.textContent = active === 0
      ? 'Online checkout is not configured for ' + billing + ' billing. Prices and subscription details are available for comparison.'
      : 'Some ' + billing + ' checkout options are not configured.';
  }
  if (!toggle || !notice || !checkouts.length) return;
  toggle.hidden = false;
  toggle.addEventListener('change', event => {
    if (event.target.name === 'billing' && periods.includes(event.target.value)) {
      billing = event.target.value;
      render();
    }
  });
  for (const block of checkouts) {
    block.querySelector('.checkout-link').addEventListener('click', () => {
      if (typeof window.gtag === 'function') window.gtag('event', 'begin_checkout', {
        product: 'hexjack-cvi', plan: block.dataset.checkout, billing
      });
    });
  }
  render();
  fetch('/assets/cvi-checkout-links.json', {cache: 'no-store', credentials: 'same-origin'})
    .then(response => { if (!response.ok) throw new Error('Configuration unavailable'); return response.json(); })
    .then(config => {
      if (!config || typeof config !== 'object') return;
      for (const plan of planIds) {
        checkoutConfig[plan] = Object.create(null);
        for (const period of periods) checkoutConfig[plan][period] = approvedURL(config[plan]?.[period]);
      }
      // A single hosted subscription must never be used for two distinct offers.
      const counts = new Map();
      for (const plan of planIds) for (const period of periods) {
        const url = checkoutConfig[plan][period];
        if (url) counts.set(url, (counts.get(url) || 0) + 1);
      }
      for (const plan of planIds) for (const period of periods) {
        if (counts.get(checkoutConfig[plan][period]) > 1) checkoutConfig[plan][period] = null;
      }
      render();
    }).catch(() => { /* Fail closed: pricing remains visible, purchase controls disabled. */ });
})();
