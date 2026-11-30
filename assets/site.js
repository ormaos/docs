// The only client script of docs.ormaos.com: the theme switch, the copy
// buttons and search. Every page reads without it.
(function () {
  "use strict";
  var root = document.documentElement;

  // ---------------------------------------------------------- theme
  var themeButton = document.querySelector(".theme");
  var meta = document.querySelector('meta[name="theme-color"]');
  function current() {
    var t = root.getAttribute("data-theme");
    if (t) return t;
    return window.matchMedia && window.matchMedia("(prefers-color-scheme: dark)").matches ? "dark" : "light";
  }
  function apply(theme) {
    root.setAttribute("data-theme", theme);
    if (meta) meta.content = theme === "dark" ? "#0a0a0a" : "#ffffff";
  }
  apply(current());
  if (themeButton) {
    themeButton.hidden = false;
    themeButton.addEventListener("click", function () {
      var next = current() === "dark" ? "light" : "dark";
      apply(next);
      try { localStorage.setItem("theme", next); } catch (e) {}
    });
  }

  // ---------------------------------------------------------- copy
  function copyText(text, button, label) {
    function done() {
      button.textContent = "Copied";
      button.classList.add("done");
      setTimeout(function () { button.textContent = label; button.classList.remove("done"); }, 1600);
    }
    if (navigator.clipboard && window.isSecureContext) {
      navigator.clipboard.writeText(text).then(done, function () {});
    } else {
      var area = document.createElement("textarea");
      area.value = text;
      area.style.position = "fixed";
      area.style.opacity = "0";
      document.body.appendChild(area);
      area.select();
      try { document.execCommand("copy"); done(); } catch (e) {}
      document.body.removeChild(area);
    }
  }
  Array.prototype.forEach.call(document.querySelectorAll(".copy"), function (button) {
    button.hidden = false;
    button.addEventListener("click", function () {
      var text = button.getAttribute("data-copy");
      if (text === null) {
        var code = button.closest(".code").querySelector("pre code") || button.closest(".code").querySelector("pre");
        text = code.innerText.replace(/\n$/, "");
      }
      copyText(text, button, "Copy");
    });
  });
  var copyPage = document.querySelector(".copy-page");
  if (copyPage && window.fetch) {
    copyPage.hidden = false;
    copyPage.addEventListener("click", function () {
      fetch(copyPage.getAttribute("data-md")).then(function (r) { return r.text(); }).then(function (text) {
        copyText(text, copyPage, "Copy page as Markdown");
      });
    });
  }

  // ---------------------------------------------------------- onboard
  // "Onboard your agent" copies /onboard.txt; without the clipboard it stays a
  // link to the page that shows the prompt.
  var onboardText = null;
  function onboardFetch(url) {
    if (!onboardText) {
      onboardText = fetch(url).then(function (r) {
        if (!r.ok) throw new Error(r.status);
        return r.text();
      });
      onboardText.catch(function () { onboardText = null; });
    }
    return onboardText;
  }
  function onboardDone(link) {
    var status = link.querySelector(".onboard-status");
    if (!status) {
      status = document.createElement("span");
      status.className = "onboard-status";
      status.setAttribute("role", "status");
      link.appendChild(status);
    }
    status.textContent = "Copied: paste it into your coding agent";
    status.classList.add("shown");
    link.classList.add("done");
    clearTimeout(status.timer);
    status.timer = setTimeout(function () {
      status.classList.remove("shown");
      link.classList.remove("done");
    }, 2600);
  }
  if (window.fetch && navigator.clipboard && window.isSecureContext) {
    Array.prototype.forEach.call(document.querySelectorAll("[data-onboard]"), function (link) {
      var url = link.getAttribute("data-onboard");
      link.setAttribute("role", "button");
      link.addEventListener("pointerenter", function () { onboardFetch(url).catch(function () {}); });
      link.addEventListener("focus", function () { onboardFetch(url).catch(function () {}); });
      link.addEventListener("click", function (e) {
        if (e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;
        e.preventDefault();
        var text = onboardFetch(url);
        var write;
        try {
          // A promise in the ClipboardItem keeps the click's permission in Safari.
          write = window.ClipboardItem && navigator.clipboard.write
            ? navigator.clipboard.write([new ClipboardItem({ "text/plain": text.then(function (t) { return new Blob([t], { type: "text/plain" }); }) })])
            : Promise.reject();
        } catch (err) {
          write = Promise.reject(err);
        }
        write
          .catch(function () { return text.then(function (t) { return navigator.clipboard.writeText(t); }); })
          .then(function () { onboardDone(link); }, function () { location.href = link.href; });
      });
    });
  }

  // ---------------------------------------------------------- drawer
  var drawer = document.getElementById("drawer");
  if (drawer) {
    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape" && drawer.checked) drawer.checked = false;
    });
  }

  // ---------------------------------------------------------- search
  var box = document.querySelector(".search");
  if (!box || !window.fetch) return;
  box.hidden = false;
  var input = box.querySelector("input");
  var list = box.querySelector(".search-results");
  var pagefind = null;
  var selected = -1;
  var serial = 0;

  function load() {
    if (!pagefind) {
      pagefind = import("/pagefind/pagefind.js").then(function (pf) {
        return pf.init().then(function () { return pf; });
      });
    }
    return pagefind;
  }
  function esc(s) {
    return String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");
  }
  function close() {
    list.hidden = true;
    input.setAttribute("aria-expanded", "false");
    selected = -1;
  }
  function mark(i) {
    var items = list.querySelectorAll("a");
    Array.prototype.forEach.call(items, function (a, k) { a.setAttribute("aria-selected", k === i ? "true" : "false"); });
    if (items[i]) items[i].scrollIntoView({ block: "nearest" });
    selected = i;
  }
  function search(q) {
    var mine = ++serial;
    if (!q.trim()) { close(); return; }
    load().then(function (pf) { return pf.debouncedSearch(q, {}, 120); }).then(function (res) {
      if (!res || mine !== serial) return null;
      return Promise.all(res.results.slice(0, 8).map(function (r) { return r.data(); }));
    }).then(function (items) {
      if (!items || mine !== serial) return;
      if (!items.length) {
        list.innerHTML = '<p class="r-none">No page matches “' + esc(q) + '”.</p>';
      } else {
        list.innerHTML = items.map(function (d) {
          var url = d.url.replace(/index\.html$/, "");
          return '<a role="option" href="' + esc(url) + '"><span class="r-title">' + esc(d.meta.title || url) +
            '</span><span class="r-path">' + esc(url) + '</span><span class="r-text">' + d.excerpt + "</span></a>";
        }).join("");
      }
      list.hidden = false;
      input.setAttribute("aria-expanded", "true");
      selected = -1;
    }).catch(function () {
      list.innerHTML = '<p class="r-none">Search works when the site is served over HTTP.</p>';
      list.hidden = false;
    });
  }

  input.addEventListener("focus", load);
  input.addEventListener("input", function () { search(input.value); });
  input.addEventListener("keydown", function (e) {
    var items = list.querySelectorAll("a");
    if (e.key === "ArrowDown") { e.preventDefault(); mark(Math.min(selected + 1, items.length - 1)); }
    else if (e.key === "ArrowUp") { e.preventDefault(); mark(Math.max(selected - 1, 0)); }
    else if (e.key === "Enter" && items.length) { e.preventDefault(); location.href = items[Math.max(selected, 0)].href; }
    else if (e.key === "Escape") { close(); input.blur(); }
  });
  document.addEventListener("click", function (e) { if (!box.contains(e.target)) close(); });
  document.addEventListener("keydown", function (e) {
    var tag = (e.target && e.target.tagName) || "";
    if ((e.key === "/" || ((e.metaKey || e.ctrlKey) && e.key === "k")) && !/INPUT|TEXTAREA|SELECT/.test(tag)) {
      e.preventDefault();
      input.focus();
      input.select();
    }
  });
})();
