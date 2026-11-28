const el = id => document.getElementById(id);
const response = await fetch('./results.json');
if (!response.ok) throw new Error('Could not load the basket analysis.');
const data = await response.json();
const percent = value => (100 * value).toFixed(1) + '%';
const picker = el('item');
for (const name of Object.keys(data.counts).sort()) picker.add(new Option(name, name));
picker.value = 'Audio recorder';
function render() {
  const anchor = picker.value;
  const metric = el('sort').value;
  const matches = data.rules.filter(rule => rule.anchor === anchor && rule.count >= 10);
  matches.sort((a,b) => b[metric]-a[metric] || a.companion.localeCompare(b.companion));
  el('title').textContent = anchor + ' companions';
  el('base').textContent = data.counts[anchor]+' rentals included this item. Showing companions in at least 10 shared rentals.';
  el('body').replaceChildren();
  for (const rule of matches) {
    const row = el('body').insertRow();
    for (const value of [rule.companion,rule.count,percent(rule.confidence),rule.lift.toFixed(2)+'×']) {
      row.insertCell().textContent = value;
    }
  }
  const top = matches[0];
  el('detail').textContent = top ? top.companion+' appeared in '+top.count+' of '+data.counts[anchor]+' matching rentals ('+percent(top.confidence)+'). Its rate across all rentals was '+percent(data.counts[top.companion]/data.baskets)+'. Dividing those rates gives '+top.lift.toFixed(2)+'× lift.' : 'No pair meets the minimum count.';
}
picker.onchange=render;
el('sort').onchange=render;
render();
