// Coach pages: play YouTube thumbnails in place, name new playlists, confirm deletions.
document.addEventListener('click', (event) => {
  const thumb = event.target.closest('.coach-thumb');
  if (!thumb || thumb.querySelector('iframe')) return;
  const id = thumb.dataset.yt;
  if (!/^[\w-]{11}$/.test(id)) return;
  const frame = document.createElement('iframe');
  frame.src = `https://www.youtube-nocookie.com/embed/${id}?autoplay=1&rel=0`;
  frame.allow = 'autoplay; encrypted-media; picture-in-picture; fullscreen';
  frame.allowFullscreen = true;
  frame.title = 'YouTube';
  thumb.replaceChildren(frame);
});

document.addEventListener('submit', (event) => {
  const form = event.target;
  if (form.dataset.confirm && !window.confirm(form.dataset.confirm)) {
    event.preventDefault();
    return;
  }
  const select = form.querySelector('select[name="playlist"]');
  if (select && select.value === 'new') {
    const name = window.prompt(select.options[select.options.length - 1].text, '');
    if (name === null) { event.preventDefault(); return; }
    form.querySelector('input[name="new_name"]').value = name.trim();
  }
});
