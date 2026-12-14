'use strict';
const story = JSON.parse(document.getElementById('story-data').textContent);
const byId = id => document.getElementById(id);
const frames = story.frames;
const initial = Number(new URLSearchParams(location.search).get('frame'));
let current = Number.isInteger(initial) && initial >= 1 && initial <= frames.length ? initial - 1 : 0;
const dots = frames.map((frame, index) => {
  const button = document.createElement('button');
  button.type = 'button';
  button.textContent = '●';
  button.setAttribute('aria-label', `Frame ${index + 1}: ${frame.title}`);
  button.addEventListener('click', () => show(index));
  byId('progress').appendChild(button);
  return button;
});
function show(index) {
  current = Math.max(0, Math.min(frames.length - 1, index));
  const f = frames[current];
  byId('frame-title').textContent = f.title;
  byId('speaker').textContent = f.speaker;
  byId('speech-text').textContent = f.speech;
  const ai = f.speaker.startsWith('AI');
  byId('speech').className = 'speech' + (ai ? ' ai' : '');
  byId('human').className = 'actor' + (!ai ? ' speaking' : '');
  byId('human-name').textContent = ai ? story.human : f.speaker;
  byId('ai').className = 'actor ai' + (ai ? ' speaking' : '');
  f.nodes.forEach((label, i) => {
    byId(`node-label-${i}`).textContent = label;
    byId(`node-${i}`).className = 'object' + (f.active === i ? ` active ${f.tone}` : '');
  });
  byId('handoff-text').textContent = f.handoff;
  byId('counter').textContent = `${current + 1} / ${frames.length} · Fictional scenario`;
  byId('previous').disabled = current === 0;
  byId('next').disabled = current === frames.length - 1;
  byId('finish').hidden = current !== frames.length - 1;
  dots.forEach((button, i) => {
    if (i === current) button.setAttribute('aria-current', 'step');
    else button.removeAttribute('aria-current');
  });
}
byId('previous').addEventListener('click', () => show(current - 1));
byId('next').addEventListener('click', () => show(current + 1));
byId('restart').addEventListener('click', () => { show(0); byId('next').focus(); });
document.addEventListener('keydown', event => {
  if (event.altKey || event.ctrlKey || event.metaKey || /^(INPUT|TEXTAREA|SELECT)$/.test(event.target.tagName) || event.target.isContentEditable) return;
  if (event.key === 'ArrowRight') { event.preventDefault(); show(current + 1); }
  if (event.key === 'ArrowLeft') { event.preventDefault(); show(current - 1); }
});
show(current);
