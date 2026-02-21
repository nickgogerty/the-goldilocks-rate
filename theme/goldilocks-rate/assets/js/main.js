/**
 * The Goldilocks Rate — Theme JavaScript
 * Navigation, reading progress, shareable graphics (PNG/embed/link)
 */

(function () {
  'use strict';

  // ============================================
  // MOBILE MENU
  // ============================================

  var toggle = document.querySelector('.menu-toggle');
  var nav = document.querySelector('.main-nav');

  if (toggle && nav) {
    toggle.addEventListener('click', function () {
      var expanded = this.getAttribute('aria-expanded') === 'true';
      this.setAttribute('aria-expanded', !expanded);
      nav.classList.toggle('active');
    });
  }

  // ============================================
  // READING PROGRESS BAR
  // ============================================

  var progressBar = document.getElementById('reading-progress');

  if (progressBar) {
    window.addEventListener('scroll', function () {
      var scrollTop = window.scrollY;
      var docHeight = document.documentElement.scrollHeight - window.innerHeight;
      var progress = docHeight > 0 ? (scrollTop / docHeight) * 100 : 0;
      progressBar.style.width = Math.min(progress, 100) + '%';
    }, { passive: true });
  }

  // ============================================
  // AUTO-RESIZE IFRAMES
  // ============================================

  document.querySelectorAll('.graphic-embed iframe').forEach(function (iframe) {
    iframe.addEventListener('load', function () {
      try {
        var doc = this.contentDocument || this.contentWindow.document;
        var height = doc.documentElement.scrollHeight;
        if (height > 100) {
          this.style.minHeight = height + 'px';
        }
      } catch (e) {
        // Cross-origin; keep default height
      }
    });
  });

  // ============================================
  // TOAST NOTIFICATION
  // ============================================

  var toastEl = null;
  var toastTimer = null;

  function showToast(message) {
    if (!toastEl) {
      toastEl = document.createElement('div');
      toastEl.className = 'graphic-toast';
      document.body.appendChild(toastEl);
    }
    clearTimeout(toastTimer);
    toastEl.textContent = message;
    toastEl.classList.add('visible');
    toastTimer = setTimeout(function () {
      toastEl.classList.remove('visible');
    }, 2200);
  }

  // ============================================
  // GRAPHIC SHARING TOOLBAR
  // ============================================

  document.addEventListener('click', function (e) {
    var btn = e.target.closest('.graphic-btn');
    if (!btn) return;

    var action = btn.dataset.action;
    if (!action) return; // It's the fullscreen link, let it navigate

    e.preventDefault();

    // --- COPY EMBED CODE ---
    if (action === 'embed') {
      var embed = btn.dataset.embed;
      navigator.clipboard.writeText(embed).then(function () {
        showToast('Embed code copied');
        btn.classList.add('copied');
        setTimeout(function () { btn.classList.remove('copied'); }, 2000);
      });
    }

    // --- COPY LINK ---
    if (action === 'link') {
      var url = btn.dataset.url;
      navigator.clipboard.writeText(url).then(function () {
        showToast('Link copied');
        btn.classList.add('copied');
        setTimeout(function () { btn.classList.remove('copied'); }, 2000);
      });
    }

    // --- SAVE AS PNG ---
    if (action === 'png') {
      var targetId = btn.dataset.target;
      var figure = document.getElementById(targetId);
      if (!figure) return;

      var iframe = figure.querySelector('iframe');
      if (!iframe) return;

      btn.textContent = 'Capturing…';

      // Use html2canvas on the iframe content
      try {
        var iframeDoc = iframe.contentDocument || iframe.contentWindow.document;
        var body = iframeDoc.body || iframeDoc.documentElement;

        // Dynamically load html2canvas if needed
        var captureWithCanvas = function () {
          var h2c = iframe.contentWindow.html2canvas || window.html2canvas;

          if (!h2c) {
            // Load html2canvas into the iframe
            var script = iframeDoc.createElement('script');
            script.src = 'https://cdnjs.cloudflare.com/ajax/libs/html2canvas/1.4.1/html2canvas.min.js';
            script.onload = function () {
              doCapture(iframe.contentWindow.html2canvas, body, targetId, btn);
            };
            script.onerror = function () {
              // Fallback: open in new tab for manual save
              window.open(iframe.src, '_blank');
              btn.innerHTML = '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M21 15v4a2 2 0 01-2 2H5a2 2 0 01-2-2v-4"/><polyline points="7 10 12 15 17 10"/><line x1="12" y1="15" x2="12" y2="3"/></svg> PNG';
              showToast('Opened in new tab — right-click to save');
            };
            iframeDoc.head.appendChild(script);
          } else {
            doCapture(h2c, body, targetId, btn);
          }
        };

        captureWithCanvas();
      } catch (crossOriginError) {
        // Cross-origin fallback
        window.open(iframe.src, '_blank');
        btn.innerHTML = '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M21 15v4a2 2 0 01-2 2H5a2 2 0 01-2-2v-4"/><polyline points="7 10 12 15 17 10"/><line x1="12" y1="15" x2="12" y2="3"/></svg> PNG';
        showToast('Opened in new tab — right-click to save as image');
      }
    }
  });

  function doCapture(h2c, element, targetId, btn) {
    h2c(element, {
      backgroundColor: '#fafaf8',
      scale: 2,
      useCORS: true,
      logging: false
    }).then(function (canvas) {
      var link = document.createElement('a');
      var file = targetId.replace('graphic-', '').replace(/-html$/, '');
      link.download = 'goldilocks-rate-' + file + '.png';
      link.href = canvas.toDataURL('image/png');
      link.click();
      btn.innerHTML = '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M21 15v4a2 2 0 01-2 2H5a2 2 0 01-2-2v-4"/><polyline points="7 10 12 15 17 10"/><line x1="12" y1="15" x2="12" y2="3"/></svg> PNG';
      showToast('PNG saved');
    }).catch(function () {
      window.open(document.getElementById(targetId).querySelector('iframe').src, '_blank');
      btn.innerHTML = '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M21 15v4a2 2 0 01-2 2H5a2 2 0 01-2-2v-4"/><polyline points="7 10 12 15 17 10"/><line x1="12" y1="15" x2="12" y2="3"/></svg> PNG';
      showToast('Opened in new tab');
    });
  }

  // ============================================
  // SMOOTH SCROLL
  // ============================================

  document.querySelectorAll('a[href^="#"]').forEach(function (anchor) {
    anchor.addEventListener('click', function (e) {
      var target = document.querySelector(this.getAttribute('href'));
      if (target) {
        e.preventDefault();
        target.scrollIntoView({ behavior: 'smooth', block: 'start' });
      }
    });
  });

  // ============================================
  // NEWSLETTER
  // ============================================

  var form = document.getElementById('newsletter-form');
  var msg = document.getElementById('newsletter-message');

  if (form) {
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var email = this.querySelector('input[name="email"]').value;
      if (msg) {
        msg.style.display = 'block';
        msg.style.color = '#a0d0a0';
        msg.textContent = 'Thanks — we\'ll be in touch at ' + email;
      }
    });
  }

})();
