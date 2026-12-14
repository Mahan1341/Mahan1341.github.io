"use strict";

const slides = Array.from(document.querySelectorAll(".print"));
const dots = Array.from(document.querySelectorAll(".dots i"));
let position = 0;
for (const button of document.querySelectorAll("[data-step]")) {
  button.addEventListener("click", () => {
    position = (position + Number(button.dataset.step) + slides.length) % slides.length;
    slides.forEach((card, i) => {
      card.hidden = i !== position;
      dots[i].classList.toggle("lit", i === position);
    });
  });
}

const filters = Array.from(document.querySelectorAll("[data-filter]"));
const cards = Array.from(document.querySelectorAll("[data-group]"));
const groupLinks = Array.from(document.querySelectorAll("[data-language]"));
function selectGroup(group) {
  if (!filters.length) return;
  if (!filters.some(button => button.dataset.filter === group)) group = "all";
  filters.forEach(button => button.setAttribute("aria-pressed", String(button.dataset.filter === group)));
  cards.forEach(card => { card.hidden = group !== "all" && group !== card.dataset.group; });
  document.getElementById("catalog").classList.toggle("filtered", group !== "all");
  groupLinks.forEach(link => {
    const target = new URL(link.href);
    target.search = group === "all" ? "" : "?field=" + group;
    target.hash = group === "all" ? "" : "#projects";
    link.href = target.href;
  });
}
filters.forEach(button => button.addEventListener("click", () => {
  const group = button.dataset.filter;
  selectGroup(group);
  const target = new URL(location.href);
  if (group === "all") target.searchParams.delete("field");
  else target.searchParams.set("field", group);
  target.hash = "projects";
  history.replaceState(null, "", target);
}));
selectGroup(new URL(location.href).searchParams.get("field"));
document.documentElement.classList.add("interactive");
