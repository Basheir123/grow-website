'use strict';
document.documentElement.classList.add('js');
const menu = document.querySelector('.menu-toggle');
const nav = document.getElementById('navigation');
if (menu && nav) {
  const closeMenu = () => { nav.classList.remove('open'); menu.setAttribute('aria-expanded','false'); };
  menu.addEventListener('click', () => { const open = nav.classList.toggle('open'); menu.setAttribute('aria-expanded', String(open)); });
  document.addEventListener('keydown', e => { if (e.key === 'Escape' && nav.classList.contains('open')) { closeMenu(); menu.focus(); } });
  window.matchMedia('(min-width: 901px)').addEventListener('change', closeMenu);
}
const ar = document.documentElement.lang.startsWith('ar');
for (const form of document.querySelectorAll('.demo-form')) {
  form.addEventListener('submit', e => {
    e.preventDefault();
    if (!form.reportValidity()) return;
    form.reset();
    form.querySelector('.status').textContent = ar ? 'نجح الاختبار. لم يتم إرسال أو حفظ أي بيانات.' : 'Test successful. No data was sent or saved.';
  });
  const submit = form.querySelector('button[type=submit]');
  if (submit) submit.disabled = false;
}
