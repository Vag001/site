/* Вход нужен только для оформления заказа. Просмотр — свободный. */
(function(){
  var KEY = 'ts_auth';
  var logged = false;
  try { logged = localStorage.getItem(KEY) === '1'; } catch(e){}

  function showModal(){
    if (document.getElementById('tsModal')) return;

    var bg = document.createElement('div');
    bg.className = 'modal-bg';
    bg.id = 'tsModal';

    var m = document.createElement('div');
    m.className = 'modal';
    m.innerHTML =
      '<h3>Войдите, чтобы заказать</h3>' +
      '<p>Заказ оформляется на конкретного человека: по номеру телефона исполнитель свяжется с вами, а вы увидите статус и историю.</p>' +
      '<div class="acts">' +
        '<a class="btn btn-primary" href="vhod.html">Войти</a>' +
        '<button class="btn btn-ghost" type="button" id="tsClose">Позже</button>' +
      '</div>';

    bg.appendChild(m);
    document.body.appendChild(bg);

    function close(){ bg.remove(); }
    document.getElementById('tsClose').addEventListener('click', close);
    bg.addEventListener('click', function(e){ if (e.target === bg) close(); });
    document.addEventListener('keydown', function esc(e){
      if (e.key === 'Escape'){ close(); document.removeEventListener('keydown', esc); }
    });
  }

  function bind(){
    document.querySelectorAll('.confirm-btn').forEach(function(el){
      el.addEventListener('click', function(e){
        if (!logged){
          e.preventDefault();
          showModal();
        }
      });
    });

    document.querySelectorAll('.auth-out').forEach(function(el){ el.hidden = logged; });
    document.querySelectorAll('.auth-in').forEach(function(el){ el.hidden = !logged; });
  }

  if (document.readyState === 'loading'){
    document.addEventListener('DOMContentLoaded', bind);
  } else {
    bind();
  }

  function fillPhone(){
    var ph = '';
    try { ph = localStorage.getItem('ts_phone') || ''; } catch(e){}
    if (!ph) return;
    document.querySelectorAll('input[type="tel"]').forEach(function(el){
      if (!el.value.trim()) el.value = ph;
    });
  }

  if (document.readyState === 'loading'){
    document.addEventListener('DOMContentLoaded', fillPhone);
  } else {
    fillPhone();
  }

  window.tsLogin = function(){ try { localStorage.setItem(KEY,'1'); } catch(e){} };
  window.tsLogout = function(){ try { localStorage.removeItem(KEY); } catch(e){} location.href = 'index.html'; };
})();
