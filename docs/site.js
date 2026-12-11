'use strict';

const labelDate = new Intl.DateTimeFormat('en', { dateStyle: 'medium', timeZone: 'UTC' });
const monthName = new Intl.DateTimeFormat('en', { month: 'short', timeZone: 'UTC' });
const motion = document.querySelector('.motion');
motion.hidden = false;
motion.addEventListener('click', () => {
  const paused = document.body.classList.toggle('motion-paused');
  motion.setAttribute('aria-pressed', String(paused));
  motion.textContent = paused ? 'Resume motion' : 'Pause motion';
});

function displayDate(iso) {
  return labelDate.format(new Date(iso));
}

function showActivity(snapshot) {
  const chart = document.querySelector('#chart');
  const scroll = document.querySelector('#chart-scroll');
  const detail = document.querySelector('#day-detail');
  const days = snapshot.days;
  const dayOffset = new Date(days[0].date).getUTCDay();
  const tiles = [];
  let active = days.length - 1;

  const choose = (index, focus) => {
    const tile = tiles[index];
    if (!tile) return;
    tiles[active].tabIndex = -1;
    tiles[active].setAttribute('aria-pressed', 'false');
    active = index;
    tile.tabIndex = 0;
    tile.setAttribute('aria-pressed', 'true');
    detail.textContent = tile.getAttribute('aria-label');
    if (focus) tile.focus();
  };

  let previousMonth = -1;
  const cells = document.createDocumentFragment();
  days.forEach(({ date, count, level }, index) => {
    const when = new Date(date);
    const column = 1 + Math.floor((dayOffset + index) / 7);
    const row = 2 + (dayOffset + index) % 7;
    if (when.getUTCMonth() !== previousMonth) {
      const month = document.createElement('span');
      month.className = 'month';
      month.textContent = monthName.format(when);
      month.style.gridArea = `1 / ${column}`;
      cells.append(month);
      previousMonth = when.getUTCMonth();
    }
    const cell = document.createElement('button');
    cell.className = 'day';
    cell.type = 'button';
    cell.dataset.level = level;
    cell.style.gridArea = `${row} / ${column}`;
    cell.tabIndex = -1;
    const description = `${displayDate(date)} · ${count.toLocaleString('en')} ${count === 1 ? 'contribution' : 'contributions'}`;
    cell.setAttribute('aria-label', description);
    cell.setAttribute('aria-pressed', 'false');
    cell.title = description;
    cell.addEventListener('click', () => choose(index, false));
    cell.addEventListener('keydown', event => {
      const offset = { ArrowLeft: -7, ArrowRight: 7, ArrowUp: -1, ArrowDown: 1 }[event.key];
      if (offset === undefined) return;
      event.preventDefault();
      choose(index + offset, true);
    });
    tiles.push(cell);
    cells.append(cell);
  });
  chart.append(cells);
  choose(active, false);
  scroll.scrollLeft = scroll.scrollWidth;

  const count = days.reduce((sum, day) => sum + day.count, 0);
  document.querySelector('#calendar-total').textContent = `${count.toLocaleString('en')} contributions`;
  document.querySelector('#activity-note').textContent = `Public GitHub snapshot through ${displayDate(snapshot.through)} · includes demo commits.`;

  const recent = document.querySelector('#recent-list');
  for (const entry of snapshot.recent) {
    const item = document.createElement('li');
    const link = document.createElement('a');
    link.href = `https://github.com/facingshootingstar/${encodeURIComponent(entry.repo)}/commit/${encodeURIComponent(entry.sha)}`;
    const name = document.createElement('span');
    name.textContent = `${entry.repo} · ${entry.sha.slice(0, 7)}`;
    const timestamp = document.createElement('time');
    timestamp.dateTime = entry.date;
    timestamp.textContent = displayDate(entry.date);
    link.append(name, timestamp);
    item.append(link);
    recent.append(item);
  }
}

if (window.deltaActivity?.days.length) showActivity(window.deltaActivity);
