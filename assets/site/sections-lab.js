/* Sections lab, version B: the list on the left picks which zoomed screen the stage shows. */
document.querySelectorAll("[data-tabs]").forEach((stage) => {
  const tabs = stage.querySelectorAll(".sl-tab"), frames = stage.querySelectorAll(".sl-frame");
  tabs.forEach((t) => t.addEventListener("click", () => {
    const i = +t.dataset.i;
    tabs.forEach((x, j) => { x.classList.toggle("on", j === i); x.setAttribute("aria-pressed", String(j === i)); });
    frames.forEach((f, j) => f.classList.toggle("on", j === i));
    const v = stage.querySelector(".sl-view"), r = v.getBoundingClientRect();
    if (r.top < 0 || r.bottom > innerHeight) v.scrollIntoView({ block: "nearest", behavior: "smooth" });
  }));
});
