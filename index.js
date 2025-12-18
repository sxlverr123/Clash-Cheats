let counter;
let cells = [];
let lastNewTroopsTs = 0;

document.addEventListener('DOMContentLoaded', () => {
  cells = Array.from(document.querySelectorAll('#ElixirBar ol li'));
  cells.forEach(c => c.classList.add('elixir-cell'));

  counter = document.getElementById('elixirCounter');

  const cycleOl = document.querySelector('#Cycle ol');
  curHand = Array.from(cycleOl.querySelectorAll('img')).slice(0, 4).map(img => img.src.split('/').pop());


  setInterval(updateElixir, 100);
  setInterval(updateHand, 1000);      
});

async function updateElixir() {
  
  if (!counter) return;
  try {
    const response = await fetch('http://127.0.0.1:5000/state', { cache: 'no-store' });
    if (!response.ok) return;
    const state = await response.json();

    const elixirFloat = Number(state.elixir);
    const whole = Math.floor(elixirFloat);
    const frac = Math.max(0, Math.min(1, elixirFloat - whole));

    counter.textContent = whole;

    const maxCells = cells.length;
    for (let i = 0; i < maxCells; i++) {
      const cell = cells[i];
      cell.classList.remove('filled');
      cell.style.background = '';
    }
    for (let i = 0; i < Math.min(whole, maxCells); i++) {
      cells[i].classList.add('filled');
    }
    if (whole < maxCells) {
      const pct = Math.round(frac * 100);
      if (pct > 0) {
        cells[whole].style.background = `linear-gradient(to right, #ab1ba5 ${pct}%, transparent ${pct}%)`;
      }
    }
    console.log("test1")
  }
  catch (err) {
    console.error('Failed to fetch or parse state.json:', err);
  }
}

function troopToImage(troopName) {
  const map = {
    'ECannon': 'cannon.webp',
    'EHog': 'hog.webp',
    'Egolem': 'iceGolem.webp',
    'OLog': 'log.webp',
    'EMusk': 'musk.webp',
    'ESkeleton': 'skeletons.jpeg',
    'EFireball': 'fireball.webp',
    'ESpirit': 'iceSpirit.webp',
  };
  return `images/${map[troopName] ?? troopName + '.webp'}`;
}
async function updateHand() {
  try {
    const response = await fetch('http://127.0.0.1:5000/state', { cache: 'no-store' });
    if (!response.ok) return;

    const state = await response.json();
    const hand = state.hand; 

    if (!Array.isArray(hand) || hand.length === 0) return;

    const cycleOl = document.querySelector('#Cycle ol');
    const handImgs = Array.from(cycleOl.querySelectorAll('img')).slice(0, 4);

    for (let i = 0; i < handImgs.length; i++) {
      const troopName = hand[i];
      if (!troopName) continue;  

      const imgPath = troopToImage(troopName);
      handImgs[i].src = imgPath;
    }
  }
  catch (err) {
    console.error("Error updating hand:", err);
  }
}
