
// small UI helpers: counter animation
window.addEventListener('load', () => {
  document.querySelectorAll('.animate-count').forEach(el => {
    const target = Number(el.dataset.target || 0);
    let current = 0;
    const step = Math.max(1, Math.floor(target / 60));
    const id = setInterval(() => {
      current += step;
      if (current >= target) {
        el.textContent = target;
        clearInterval(id);
      } else {
        el.textContent = current;
      }
    }, 12);
  });
});