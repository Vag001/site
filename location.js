/* Кнопка «наверх» и кликабельный логотип */
(function(){
  /* логотип ведёт наверх главной */
  function logoTop(){
    var logo = document.querySelector('.logo');
    if (!logo || logo.dataset.linked === '1') return;
    logo.dataset.linked = '1';
    logo.style.cursor = 'pointer';
    logo.setAttribute('role', 'link');
    logo.setAttribute('aria-label', 'Машрут — на главную');

    var isHome = location.pathname === '/' || /index\.html$/.test(location.pathname);
    if (isHome) logo.setAttribute('tabindex', '0');

    function go(e){
      if (e) e.preventDefault();
      if (isHome) window.scrollTo({ top: 0, behavior: 'smooth' });
      else location.href = 'index.html';
    }

    logo.addEventListener('click', go);
    logo.addEventListener('keydown', function(e){
      if (e.key === 'Enter' || e.key === ' '){ go(e); }
    });
  }

  /* кнопка «наверх» */
  function topButton(){
    if (document.getElementById('toTop')) return;
    var b = document.createElement('button');
    b.id = 'toTop';
    b.type = 'button';
    b.className = 'to-top';
    b.setAttribute('aria-label', 'Наверх');
    b.innerHTML = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M12 19V5M5 12l7-7 7 7"/></svg>';
    document.body.appendChild(b);

    b.addEventListener('click', function(){
      window.scrollTo({ top: 0, behavior: 'smooth' });
    });

    function upd(){
      b.classList.toggle('show', window.scrollY > 420);
    }
    window.addEventListener('scroll', upd, { passive: true });
    upd();
  }

  function bindAll(){
    logoTop();
    topButton();
  }

  if (document.readyState === 'loading'){
    document.addEventListener('DOMContentLoaded', bindAll);
  } else {
    bindAll();
  }
})();
