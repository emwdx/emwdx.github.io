// The whole index is available before enhancement.
const search = document.getElementById("search");
if (search) {
  document.getElementById("filter").hidden = false;
  const normalize = text => text.toLowerCase().normalize("NFD").replace(/[\u0300-\u036f’']/g,"");
  const groups = Array.from(document.querySelectorAll(".collection"), group => ({
    group, items: Array.from(group.querySelectorAll("li"), item => ({
      item, text: normalize([group.querySelector("h2").textContent, item.textContent, item.dataset.match].join(" "))
    }))
  }));
  search.addEventListener("input", () => {
    const terms = normalize(search.value.trim()).split(/\s+/);
    let count = 0;
    for (const {group,items} of groups) {
      for (const {item,text} of items) {
        item.hidden = !terms.every(word => text.includes(word));
        if (!item.hidden) count++;
      }
      group.hidden = items.every(row => row.item.hidden);
    }
    document.getElementById("feedback").textContent = !count ? "No matches. Try another word." :
      search.value ? count + (count === 1 ? " result" : " results") : "";
  });
}

// Old URLs pasted onto a review homepage open the matching article.
// Without JavaScript the :target link leads to the same story.
function openStoryFragment() {
  let id;
  try { id = decodeURIComponent(location.hash.slice(1)); } catch { return; }
  const alias = document.getElementById(id);
  if (alias?.classList.contains('alias')) location.replace(alias.querySelector('a').href);
}
window.addEventListener('hashchange', openStoryFragment);
openStoryFragment();
