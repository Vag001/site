/* Указание местоположения: город в шапке + точка на карте */
(function(){
  var KEY = 'ts_point';

  function get(){
    try { return JSON.parse(localStorage.getItem(KEY) || 'null'); } catch(e){ return null; }
  }
  function set(v){
    try { localStorage.setItem(KEY, JSON.stringify(v)); } catch(e){}
  }

  function label(){
    var p = get();
    if (!p) return 'Укажите адрес объекта';
    if (p.addr) return p.addr.length > 22 ? p.addr.slice(0, 22) + '…' : p.addr;
    return 'Адрес объекта указан';
  }

  function paint(btn){
    btn.querySelector('span').textContent = label();
    btn.classList.toggle('has-point', !!get());
  }

  function modal(btn){
    if (document.getElementById('locModal')) return;

    var bg = document.createElement('div');
    bg.className = 'modal-bg';
    bg.id = 'locModal';

    var m = document.createElement('div');
    m.className = 'modal modal-loc';
    m.innerHTML =
      '<h3>Где вы или объект?</h3>' +
      '<p>Укажите адрес — будем показывать технику и оборудование рядом.</p>' +
      '<div class="field"><label for="locAddr">Адрес</label>' +
        '<input class="inp2" id="locAddr" type="text" style="margin-top:0" autocomplete="off"></div>' +
      '<div class="loc-map" id="locMap">' +
        '<div class="loc-grid"></div>' +
        '<div class="loc-pin" id="locPin" hidden>' +
          '<svg width="18" height="18" viewBox="0 0 24 24" fill="#fff"><path d="M12 2a7 7 0 00-7 7c0 5.25 7 13 7 13s7-7.75 7-13a7 7 0 00-7-7zm0 9.5A2.5 2.5 0 1112 6.5a2.5 2.5 0 010 5z"/></svg>' +
        '</div>' +
        '<div class="loc-hint" id="locHint">Нажмите на карту, чтобы поставить точку</div>' +
      '</div>' +
      '<div class="acts">' +
        '<button class="btn btn-ghost" type="button" id="locGeo">Определить меня</button>' +
        '<button class="btn btn-primary" type="button" id="locSave">Сохранить</button>' +
      '</div>';

    bg.appendChild(m);
    document.body.appendChild(bg);

    var pin = document.getElementById('locPin');
    var map = document.getElementById('locMap');
    var hint = document.getElementById('locHint');
    var addr = document.getElementById('locAddr');
    var pt = get();
    if (pt && pt.addr) addr.value = pt.addr;

    function place(x, y){
      pin.hidden = false;
      pin.style.left = x + 'px';
      pin.style.top = y + 'px';
      hint.textContent = 'Точка поставлена';
      map.dataset.x = x; map.dataset.y = y;
    }

    if (pt && typeof pt.x === 'number'){ set(place, pt.x, pt.y); }

    map.addEventListener('click', function(e){
      var r = map.getBoundingClientRect();
      place(e.clientX - r.left, e.clientY - r.top);
    });

    document.getElementById('locGeo').addEventListener('click', function(){
      if (!navigator.geolocation){ hint.textContent = 'Браузер не поддерживает геолокацию'; return; }
      hint.textContent = 'Определяем…';
      navigator.geolocation.getCurrentPosition(function(pos){
        hint.textContent = 'Определено: ' + pos.coords.latitude.toFixed(4) + ', ' + pos.coords.longitude.toFixed(4);
        var r = map.getBoundingClientRect();
        place(r.width / 2, r.height / 2);
        map.dataset.geo = pos.coords.latitude + ',' + pos.coords.longitude;
      }, function(){
        hint.textContent = 'Не получилось. Разрешите доступ или поставьте точку вручную.';
      });
    });

    document.getElementById('locSave').addEventListener('click', function(){
      set({
        addr: addr.value.trim(),
        x: Number(map.dataset.x || 0),
        y: Number(map.dataset.y || 0),
        geo: map.dataset.geo || ''
      });
      paint(btn);
      bg.remove();
    });

    bg.addEventListener('click', function(e){ if (e.target === bg) bg.remove(); });
  }

  function bind(){
    var bar = document.querySelector('.bar');
    if (!bar) return;
    var city = bar.querySelector('.city-btn');
    if (!city) return;

    var btn = document.createElement('button');
    btn.type = 'button';
    btn.className = 'loc-btn';
    btn.innerHTML = '<svg width="14" height="14" viewBox="0 0 24 24" fill="currentColor"><path d="M12 2a7 7 0 00-7 7c0 5.25 7 13 7 13s7-7.75 7-13a7 7 0 00-7-7zm0 9.5A2.5 2.5 0 1112 6.5a2.5 2.5 0 010 5z"/></svg><span></span>';
    btn.addEventListener('click', function(){ modal(btn); });
    city.parentNode.insertBefore(btn, city.nextSibling);
    paint(btn);
  }

  function bindAll(){
    bind();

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

  logoTop();
  topButton();
  }

  if (document.readyState === 'loading'){
    document.addEventListener('DOMContentLoaded', bindAll);
  } else {
    bindAll();
  }
})();
