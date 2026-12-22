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
