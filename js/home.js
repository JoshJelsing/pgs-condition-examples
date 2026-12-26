(function () {
  function ready(fn) {
    if (document.readyState === "loading") {
      document.addEventListener("DOMContentLoaded", fn);
    } else {
      fn();
    }
  }

  function escapeHtml(text) {
    return String(text || "")
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  }

  function partyLabel(parties, id) {
    var match = parties.find(function (party) {
      return party.id === id;
    });
    return match ? match.label : id;
  }

  function matchesQuery(condition, query) {
    if (!query) return true;
    var number = condition.number != null ? String(condition.number) : "";
    var haystack = [
      condition.title,
      condition.shortTitle,
      condition.summary,
      condition.wording,
      condition.notes,
      condition.timing,
      number,
      number ? "#" + number : "",
      (condition.keywords || []).join(" "),
    ]
      .join(" ")
      .toLowerCase();
    return haystack.indexOf(query) !== -1;
  }

  function partyCount(conditions, partyId) {
    return conditions.filter(function (condition) {
      return (condition.parties || []).indexOf(partyId) !== -1;
    }).length;
  }

  function copyWithFallback(text) {
    return new Promise(function (resolve, reject) {
      var area = document.createElement("textarea");
      area.value = text;
      area.setAttribute("readonly", "");
      area.style.position = "fixed";
      area.style.top = "0";
      area.style.left = "0";
      area.style.opacity = "0";
      document.body.appendChild(area);
      area.focus();
      area.select();
      area.setSelectionRange(0, area.value.length);
      var ok = false;
      try {
        ok = document.execCommand("copy");
      } catch (err) {
        ok = false;
      }
      document.body.removeChild(area);
      if (ok) resolve();
      else reject(new Error("copy failed"));
    });
  }

  function copyText(text) {
    if (navigator.clipboard && navigator.clipboard.writeText) {
      return navigator.clipboard.writeText(text).catch(function () {
        return copyWithFallback(text);
      });
    }
    return copyWithFallback(text);
  }

  ready(function () {
    var searchInput = document.getElementById("condition-search");
    var tabs = Array.prototype.slice.call(document.querySelectorAll("[data-party]"));
    var grid = document.getElementById("condition-grid");
    var empty = document.getElementById("empty-state");
    var meta = document.getElementById("results-meta");
    var banner = document.getElementById("title-escrow-rule");
    var activeParty = "borrower";

    fetch(window.PGS.url("data/conditions.json"))
      .then(function (response) {
        if (!response.ok) {
          throw new Error("Could not load condition list");
        }
        return response.json();
      })
      .then(function (data) {
        tabs.forEach(function (tab) {
          var partyId = tab.getAttribute("data-party");
          var party = data.parties.find(function (item) {
            return item.id === partyId;
          });
          var count = partyCount(data.conditions, partyId);
          tab.innerHTML =
            escapeHtml(party ? party.label : partyId) +
            ' <span class="tab-count">' +
            count +
            "</span>";
        });

        if (banner && data.titleEscrowSendingRule) {
          banner.textContent = data.titleEscrowSendingRule;
        }

        function renderBorrowerCard(condition) {
          var card = document.createElement("article");
          card.className = "card";
          var pills = (condition.parties || [])
            .map(function (id) {
              return '<span class="pill">' + escapeHtml(partyLabel(data.parties, id)) + "</span>";
            })
            .join("");
          card.innerHTML =
            '<div class="pill-row">' +
            pills +
            "</div>" +
            "<h2>" +
            escapeHtml(condition.title) +
            "</h2>" +
            "<p>" +
            escapeHtml(condition.summary) +
            "</p>" +
            '<a class="button" href="' +
            window.PGS.url(condition.page) +
            '">Open example</a>';
          return card;
        }

        function renderEscrowCard(condition) {
          var card = document.createElement("article");
          card.className = "card escrow-card";
          var timing = condition.timing
            ? '<span class="pill timing-pill">' + escapeHtml(condition.timing) + "</span>"
            : "";
          var notes = condition.notes
            ? '<p class="processor-note"><strong>Processor note:</strong> ' +
              escapeHtml(condition.notes) +
              "</p>"
            : "";
          card.innerHTML =
            '<div class="pill-row">' +
            '<span class="pill number-pill">#' +
            escapeHtml(condition.number) +
            "</span>" +
            timing +
            "</div>" +
            "<h2>" +
            escapeHtml(condition.title) +
            "</h2>" +
            '<p class="approved-wording">' +
            escapeHtml(condition.wording) +
            "</p>" +
            notes +
            '<button class="button copy-wording" type="button" data-copy-id="' +
            escapeHtml(condition.id) +
            '">Copy wording</button>';
          return card;
        }

        function render() {
          var query = (searchInput.value || "").trim().toLowerCase();
          var items = data.conditions.filter(function (condition) {
            var partyOk = (condition.parties || []).indexOf(activeParty) !== -1;
            return partyOk && matchesQuery(condition, query);
          });

          if (activeParty === "title-escrow") {
            items.sort(function (a, b) {
              return (a.number || 0) - (b.number || 0);
            });
            grid.classList.add("escrow-list");
          } else {
            grid.classList.remove("escrow-list");
          }

          if (banner) {
            banner.hidden = activeParty !== "title-escrow";
          }

          grid.innerHTML = "";
          items.forEach(function (condition) {
            if (activeParty === "title-escrow") {
              grid.appendChild(renderEscrowCard(condition));
            } else {
              grid.appendChild(renderBorrowerCard(condition));
            }
          });

          var party = data.parties.find(function (item) {
            return item.id === activeParty;
          });
          if (items.length === 0) {
            empty.hidden = false;
            if (query) {
              empty.textContent =
                "No examples match that search. Try a shorter word, like bank, tax, vesting, or #8.";
            } else if (party) {
              empty.textContent =
                "No " +
                party.label +
                " examples are posted yet. Check back soon, or email Josh if you need help with a loan condition.";
            } else {
              empty.textContent = "No examples are posted yet.";
            }
          } else {
            empty.hidden = true;
          }

          meta.textContent = items.length === 1 ? "1 example" : items.length + " examples";
        }

        grid.addEventListener("click", function (event) {
          var button = event.target.closest(".copy-wording");
          if (!button) return;
          var condition = data.conditions.find(function (item) {
            return item.id === button.getAttribute("data-copy-id");
          });
          if (!condition) return;
          copyText(condition.wording).then(
            function () {
              button.textContent = "Copied";
              window.setTimeout(function () {
                button.textContent = "Copy wording";
              }, 1600);
            },
            function () {
              button.textContent = "Copy failed";
            }
          );
        });

        tabs.forEach(function (tab) {
          tab.addEventListener("click", function () {
            activeParty = tab.getAttribute("data-party");
            tabs.forEach(function (other) {
              other.setAttribute("aria-selected", other === tab ? "true" : "false");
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
