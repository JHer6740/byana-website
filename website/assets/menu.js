const button = document.querySelector('button[aria-controls="links"]');
const narrow = matchMedia('(max-width: 48rem)');

function showMenu(open) {
  button.hidden = !narrow.matches;
  button.setAttribute('aria-expanded', String(open));
  button.textContent = open ? 'Close' : 'Menu';
  document.querySelector('#links').hidden = narrow.matches && !open;
}

button.addEventListener('click', () => showMenu(button.getAttribute('aria-expanded') !== 'true'));
narrow.addEventListener('change', () => showMenu(false));
document.addEventListener('keydown', event => {
  if (event.key === 'Escape' && button.getAttribute('aria-expanded') === 'true') {
    showMenu(false);
    button.focus();
  }
});
showMenu(false);
