/* Выбор города: федеральные округа -> города */
(function(){
  var DATA = [
    { d: 'Центральный', c: [
      ['Москва и область','index.html',1], ['Воронеж'], ['Тула'], ['Ярославль'], ['Рязань'],
      ['Липецк'], ['Тверь'], ['Калуга'], ['Брянск'], ['Курск'], ['Орёл'], ['Владимир'],
      ['Иваново'], ['Кострома'], ['Смоленск'], ['Тамбов'], ['Белгород'], ['Балашиха'],
      ['Химки'], ['Мытищи'], ['Подольск']
    ]},
    { d: 'Северо-Западный', c: [
      ['Санкт-Петербург'], ['Калининград'], ['Мурманск'], ['Архангельск'], ['Вологда'],
      ['Псков'], ['Великий Новгород'], ['Петрозаводск'], ['Сыктывкар'], ['Череповец']
    ]},
    { d: 'Южный', c: [
      ['Ростов-на-Дону'], ['Краснодар'], ['Волгоград'], ['Астрахань'], ['Сочи'],
      ['Новороссийск'], ['Таганрог'], ['Шахты']
    ]},
    { d: 'Северо-Кавказский', c: [
      ['Ставрополь'], ['Пятигорск'], ['Махачкала'], ['Владикавказ'], ['Грозный'],
      ['Нальчик'], ['Черкесск'], ['Майкоп']
    ]},
    { d: 'Приволжский', c: [
      ['Казань'], ['Нижний Новгород'], ['Самара'], ['Уфа'], ['Пермь'], ['Саратов'],
      ['Ижевск'], ['Оренбург'], ['Пенза'], ['Киров'], ['Чебоксары'], ['Тольятти'],
      ['Ульяновск'], ['Набережные Челны']
    ]},
    { d: 'Уральский', c: [
      ['Екатеринбург'], ['Челябинск'], ['Тюмень'], ['Курган'], ['Магнитогорск'],
      ['Нижний Тагил'], ['Сургут']
    ]},
    { d: 'Сибирский', c: [
      ['Новосибирск'], ['Красноярск'], ['Омск'], ['Томск'], ['Кемерово'], ['Барнаул'],
      ['Иркутск'], ['Новокузнецк']
    ]},
    { d: 'Дальневосточный', c: [
      ['Владивосток'], ['Хабаровск'], ['Якутск'], ['Южно-Сахалинск'], ['Благовещенск'],
      ['Петропавловск-Камчатский'], ['Комсомольск-на-Амуре']
    ]}
  ];

  function url(name, direct){
    if (direct) return direct;
    return 'gorod.html?c=' + encodeURIComponent(name);
  }

  function openPicker(){
    if (document.getElementById('tsCities')) return;
    var bg = document.createElement('div');
    bg.className = 'modal-bg'; bg.id = 'tsCities';

    var m = document.createElement('div');
    m.className = 'modal city-modal';

    var html = '<h3>Выберите город</h3><p>Где есть машины — можно заказать сразу. Где нет — оставим заявку и откроем город, когда наберётся спрос.</p>';

    DATA.forEach(function(reg){
      html += '<details class="reg"><summary>' + reg.d + ' округ <span>' + reg.c.length + '</span></summary><div class="city-list">';
      reg.c.forEach(function(row){
        var name = row[0], direct = row[1];
        html += '<a href="' + url(name, direct) + '">' + name
             + (direct ? '<b>работает</b>' : '') + '</a>';
      });
      html += '</div></details>';
    });

    html += '<div class="acts" style="margin-top:16px"><button class="btn btn-ghost" id="tsCityClose" type="button" style="flex:1">Закрыть</button></div>';

    m.innerHTML = html;
    bg.appendChild(m);
    document.body.appendChild(bg);

    function close(){ bg.remove(); }
    document.getElementById('tsCityClose').addEventListener('click', close);
    bg.addEventListener('click', function(e){ if (e.target === bg) close(); });
  }

  document.querySelectorAll('.city-btn').forEach(function(b){
    b.addEventListener('click', openPicker);
  });
})();
