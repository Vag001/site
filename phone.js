/* Маска телефона: +7 подставляется автоматически.
   Принимает 8..., 7..., +7... — всё приводит к +7 (999) 123-45-67 */
(function(){
  function digits(v){ return (v || '').replace(/\D/g, ''); }

  function format(v){
    var d = digits(v);
    if (!d) return '';
    if (d.charAt(0) === '8') d = '7' + d.slice(1);
    if (d.charAt(0) !== '7') d = '7' + d;
    d = d.slice(0, 11);

    var out = '+7';
    if (d.length > 1) out += ' (' + d.slice(1, 4);
    if (d.length >= 5) out += ') ' + d.slice(4, 7);
    if (d.length >= 8) out += '-' + d.slice(7, 9);
    if (d.length >= 10) out += '-' + d.slice(9, 11);
    return out;
  }

  function attach(el){
    if (el.dataset.maskReady) return;
    el.dataset.maskReady = '1';

    el.addEventListener('focus', function(){
      if (!digits(el.value)) el.value = '+7 ';
      el.setSelectionRange(el.value.length, el.value.length);
    });

    el.addEventListener('input', function(){
      var v = format(el.value);
      el.value = v;
      el.setSelectionRange(v.length, v.length);
    });

    el.addEventListener('blur', function(){
      if (digits(el.value).length <= 1) el.value = '';
    });
  }

  function init(){
    document.querySelectorAll('input[type="tel"]').forEach(attach);
  }

  if (document.readyState === 'loading'){
    document.addEventListener('DOMContentLoaded', init);
  } else {
    init();
  }
})();
