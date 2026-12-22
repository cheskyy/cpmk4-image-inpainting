const gallery = document.querySelector("#galeri");
const photo = document.querySelector("#photo");
const panels = [...gallery.querySelectorAll("article")];
const buttons = [...gallery.querySelectorAll("[data-mask]")];
let mask = "25";

function show(id, percent) {
  const target = document.getElementById(`foto-${id}-${percent}`);
  if (!target) return;
  photo.value = id;
  mask = percent;
  for (const panel of panels) panel.hidden = panel !== target;
  for (const button of buttons) {
    button.setAttribute("aria-pressed", String(button.dataset.mask === mask));
  }
  document.querySelector("#status").textContent = target.querySelector("h3").textContent;
}

function followLink() {
  const match = location.hash.match(/^#foto-(\d\d)-(10|25|40)$/);
  if (!match) return;
  show(match[1], match[2]);
  gallery.scrollIntoView();
}

function update(percent) {
  show(photo.value, percent);
  history.replaceState(null, "", `#foto-${photo.value}-${mask}`);
}

photo.addEventListener("change", () => update(mask));
buttons.forEach(button => button.addEventListener("click", () => update(button.dataset.mask)));
window.addEventListener("hashchange", followLink);
gallery.querySelector(".controls").hidden = false;
show(photo.value, mask);
followLink();

// Tampilkan satu tabel sekaligus. Tanpa JavaScript, semua tabel tetap tersedia.
const dataSection = document.querySelector("#data");
const datasets = [...dataSection.querySelectorAll(".dataset")];
const choices = dataSection.querySelectorAll("nav a");

function selectDataset() {
  const active = datasets.find(panel => "#" + panel.id === location.hash);
  if (!active && location.hash !== "#data") return;
  const current = active || datasets[0];
  for (const panel of datasets) panel.hidden = panel !== current;
  for (const link of choices) {
    if (link.hash === "#" + current.id) link.setAttribute("aria-current", "true");
    else link.removeAttribute("aria-current");
  }
  dataSection.scrollIntoView();
}

for (const panel of datasets) {
  panel.hidden = panel !== datasets[0];
  const input = panel.querySelector("input");
  const counter = panel.querySelector("[role=status]");
  const rows = [...panel.querySelectorAll("tbody tr")];
  input.parentElement.hidden = false;
  input.addEventListener("input", () => {
    const terms = input.value.toLowerCase().trim().split(/\s+/);
    let visible = 0;
    for (const row of rows) {
      const text = [...row.cells].map(cell => cell.textContent).join(" ").toLowerCase();
      row.hidden = !terms.every(term => text.includes(term));
      if (!row.hidden) visible++;
    }
    counter.textContent = visible === rows.length ? visible + " baris" : visible + " dari " + rows.length + " baris";
    panel.querySelector(".scroll").scrollTop = 0;
  });
}
choices[0].setAttribute("aria-current", "true");
window.addEventListener("hashchange", selectDataset);
selectDataset();
