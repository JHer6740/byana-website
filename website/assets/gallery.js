const photos = [...document.querySelectorAll('.photos a')];
const viewer = document.querySelector('#gallery dialog');
const currentPhoto = viewer.querySelector('img');
let position = 0;

function displayPhoto(index) {
  position = (index + photos.length) % photos.length;
  const link = photos[position];
  currentPhoto.src = link.href;
  currentPhoto.alt = link.querySelector('img').alt;
  viewer.querySelector('span').textContent = (position + 1) + ' / ' + photos.length;
}

photos.forEach((link, index) => {
  link.addEventListener('click', event => {
    if (event.ctrlKey || event.metaKey || event.shiftKey || !viewer.showModal) return;
    event.preventDefault();
    displayPhoto(index);
    viewer.showModal();
  });
});

viewer.querySelectorAll('[data-step]').forEach(control => {
  control.onclick = () => displayPhoto(position + Number(control.dataset.step));
});
viewer.querySelector('[autofocus]').onclick = () => viewer.close();
viewer.addEventListener('keydown', event => {
  if (event.key === 'ArrowLeft') displayPhoto(position - 1);
  if (event.key === 'ArrowRight') displayPhoto(position + 1);
});

const expand = document.querySelector('#gallery .expand');
const previewCount = 9;
if (photos.length > previewCount) {
  const extra = photos.slice(previewCount);
  extra.forEach(photo => { photo.hidden = true; });
  expand.hidden = false;
  expand.textContent = 'Show all ' + photos.length + ' photos';
  expand.onclick = () => {
    extra.forEach(photo => { photo.hidden = false; });
    expand.hidden = true;
    extra[0].focus({ preventScroll: true });
  };
}

