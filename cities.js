/* Выбор города: плоский список с поиском, данные из citydata.js */
(function(){
  function list(){
    if (window.CITIES && window.CITIES.length) return window.CITIES;
    if (window.CITY_LIST) return window.CITY_LIST.map(function(n){ return { n: n }; });
    return [];
  }

  function url(c){
    if (c.n === 'Москва') return 'index.html';
    return 'gorod.html?c=' + encodeURIComponent(c.n);
  }

  function remember(c){
    try { localStorage.setItem('ts_city', c.n); } catch(e){}
  }

  function cityCoords(name){
    var list = window.CITIES || [];
    for (var i = 0; i < list.length; i++){
      if (list[i].n === name) return list[i];
    }
    return null;
  }

  function paintCity(){
    var c = '';
    try { c = localStorage.getItem('ts_city') || ''; } catch(e){}
    if (!c){
      c = 'Москва';
      try { localStorage.setItem('ts_city', c); } catch(e){}
    }
    document.querySelectorAll('span[data-city]').forEach(function(el){ el.textContent = c; });

    // карта Яндекс на страницах услуг — центр по выбранному городу
    var co = cityCoords(c);
    if (co){
      document.querySelectorAll('iframe.ymap').forEach(function(f){
        var src = f.getAttribute('src') || '';
        if (src.indexOf('map-widget') === -1) return;
        f.src = 'https://yandex.ru/map-widget/v1/?ll=' + co.lon + '%2C' + co.lat + '&z=11';
      });
    }
  }

  function openPicker(){
    if (document.getElementById('tsCities')) return;
    var bg = document.createElement('div');
    bg.className = 'modal-bg'; bg.id = 'tsCities';

    var m = document.createElement('div');
    m.className = 'modal city-modal';

    m.innerHTML =
      '<h3>Выберите город</h3>' +
      '<p>Покажем технику и исполнителей в вашем городе.</p>' +
      '<input class="inp2 city-search" id="citySearch" type="text" placeholder="Начните вводить: Новосибирск, Омск…" autocomplete="off" autocorrect="off" autocapitalize="off" spellcheck="false" name="city_q" inputmode="search" style="margin-top:0">' +
      '<div class="city-list" id="cityListFlat"></div>' +
      '<div class="acts" style="margin-top:16px"><button class="btn btn-ghost" id="tsCityClose" type="button" style="flex:1">Закрыть</button></div>';

    bg.appendChild(m);
    document.body.appendChild(bg);

    var listEl = document.getElementById('cityListFlat');
    var inp = document.getElementById('citySearch');
    var all = list();

    function norm(x){ return (x || '').toLowerCase().replace(/ё/g, 'е'); }

    function render(){
      var q = norm(inp.value).trim();
      var items = all.filter(function(c){ return !q || norm(c.n).indexOf(q) > -1; });
      if (!items.length){
        listEl.innerHTML = '<div class="city-empty">Такого города нет в списке. Оставьте заявку — подберём технику и скажем, когда появится.</div>';
        return;
      }
      listEl.innerHTML = items.slice(0, 80).map(function(c){
        return '<a href="' + url(c) + '" data-city-pick="' + c.n + '">' + c.n + (c.r ? '<span>' + c.r + '</span>' : '') + '</a>';
      }).join('');
      listEl.querySelectorAll('[data-city-pick]').forEach(function(a){
        a.addEventListener('click', function(e){
          var name = a.getAttribute('data-city-pick');
          remember({ n: name });
          var path = location.pathname;
          var onCityPage = /gorod(-[a-z]+)?\.html$/.test(path);
          if (onCityPage && name !== 'Москва'){
            return; // перейдём на страницу города
          }
          e.preventDefault();
          if (onCityPage) location.href = 'index.html';
          else location.reload();
        });
      });
    }

    inp.addEventListener('input', render);
    render();
    inp.focus();

    function close(){ bg.remove(); }
    document.getElementById('tsCityClose').addEventListener('click', close);
    bg.addEventListener('click', function(e){ if (e.target === bg) close(); });
  }

  paintCity();

  document.querySelectorAll('.city-btn').forEach(function(b){
    b.addEventListener('click', openPicker);
  });
})();
