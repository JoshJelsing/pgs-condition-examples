(function () {
  function ready(fn) {
    if (document.readyState === "loading") {
      document.addEventListener("DOMContentLoaded", fn);
    } else {
      fn();
    }
  }

  function partyLabel(parties, id) {
    var match = parties.find(function (party) {
      return party.id === id;
    });
    return match ? match.label : id;
  }

  function matchesQuery(condition, query) {
    if (!query) return true;
    var haystack = [
      condition.title,
      condition.shortTitle,
      condition.summary,
      (condition.keywords || []).join(" "),
    ]
      .join(" ")
      .toLowerCase();
    return haystack.indexOf(query) !== -1;
  }

  ready(function () {
    var searchInput = document.getElementById("condition-search");
    var tabs = Array.prototype.slice.call(document.querySelectorAll("[data-party]"));
    var grid = document.getElementById("condition-grid");
    var empty = document.getElementById("empty-state");
    var meta = document.getElementById("results-meta");
    var activeParty = "borrower";

    fetch(window.PGS.url("data/conditions.json"))
      .then(function (response) {
        if (!response.ok) {
          throw new Error("Could not load condition list");
        }
        return response.json();
      })
      .then(function (data) {
        function render() {
          var query = (searchInput.value || "").trim().toLowerCase();
          var items = data.conditions.filter(function (condition) {
            var partyOk =
              activeParty === "all" ||
              (condition.parties || []).indexOf(activeParty) !== -1;
            return partyOk && matchesQuery(condition, query);
          });

          grid.innerHTML = "";
          items.forEach(function (condition) {
            var card = document.createElement("article");
            card.className = "card";
            var pills = (condition.parties || [])
              .map(function (id) {
                return '<span class="pill">' + partyLabel(data.parties, id) + "</span>";
              })
              .join("");
            card.innerHTML =
              '<div class="pill-row">' +
              pills +
              "</div>" +
              "<h2>" +
              condition.title +
              "</h2>" +
              "<p>" +
              condition.summary +
              "</p>" +
              '<a class="button" href="' +
              window.PGS.url(condition.page) +
              '">Open example</a>';
            grid.appendChild(card);
          });

          var party = data.parties.find(function (item) {
            return item.id === activeParty;
          });
          if (items.length === 0) {
            empty.hidden = false;
            if (query) {
              empty.textContent = "No examples match that search. Try a shorter word, like bank, tax, or vesting.";
            } else if (party) {
              empty.textContent =
                "No " + party.label + " examples are posted yet. Check back soon, or email Josh if you need help with a loan condition.";
            } else {
              empty.textContent = "No examples are posted yet.";
            }
          } else {
            empty.hidden = true;
          }

          meta.textContent =
            items.length === 1
              ? "1 example"
              : items.length + " examples";
        }

        tabs.forEach(function (tab) {
          tab.addEventListener("click", function () {
            activeParty = tab.getAttribute("data-party");
            tabs.forEach(function (other) {
              other.setAttribute(
                "aria-selected",
                other === tab ? "true" : "false"
              );
            });
            render();
          });
        });

        searchInput.addEventListener("input", render);
        render();
      })
      .catch(function () {
        empty.hidden = false;
        empty.textContent =
          "The example list could not be loaded. Please refresh the page or email josh@pgshomeloans.com.";
      });
  });
})();
