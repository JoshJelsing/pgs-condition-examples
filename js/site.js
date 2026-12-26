(function () {
  function siteBase() {
    var path = window.location.pathname;
    var marker = "/examples/";
    var idx = path.indexOf(marker);
    if (idx !== -1) {
      return path.slice(0, idx + 1);
    }
    if (path.endsWith("/")) {
      return path;
    }
    return path.replace(/\/[^/]*$/, "/");
  }

  window.PGS = {
    base: siteBase(),
    url: function (rel) {
      return window.PGS.base + String(rel || "").replace(/^\//, "");
    },
  };

  function ready(fn) {
    if (document.readyState === "loading") {
      document.addEventListener("DOMContentLoaded", fn);
    } else {
      fn();
    }
  }

  ready(function () {
    document.querySelectorAll("[data-year]").forEach(function (el) {
      el.textContent = String(new Date().getFullYear());
    });
  });
})();
