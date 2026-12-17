(function () {
  var header = document.querySelector(".site-header");
  var toggle = document.querySelector(".menu-toggle");
  var nav = document.querySelector(".nav");

  if (header) {
    var onScroll = function () {
      header.classList.toggle("scrolled", window.scrollY > 4);
    };
    onScroll();
    window.addEventListener("scroll", onScroll, { passive: true });
  }

  if (toggle && nav) {
    toggle.addEventListener("click", function () {
      var open = nav.classList.toggle("open");
      toggle.setAttribute("aria-expanded", open ? "true" : "false");
    });
  }

  var mini = document.querySelector("[data-rotator]");
  if (mini) {
    var items = JSON.parse(mini.getAttribute("data-rotator"));
    var index = 0;
    var tech = mini.querySelector("[data-tech]");
    var plain = mini.querySelector("[data-plain]");
    var count = mini.querySelector("[data-count]");
    window.setInterval(function () {
      index = (index + 1) % items.length;
      tech.textContent = items[index].tecnico;
      plain.textContent = items[index].traducao;
      count.textContent = String(index + 1).padStart(2, "0") + " / 0" + items.length;
    }, 5000);
  }

  document.querySelectorAll("[data-tabs]").forEach(function (root) {
    var buttons = root.querySelectorAll("[data-tab]");
    var panel = root.querySelector("[data-panel]");
    buttons.forEach(function (button) {
      button.addEventListener("click", function () {
        buttons.forEach(function (item) {
          item.setAttribute("aria-selected", item === button ? "true" : "false");
        });
        panel.querySelector("h3").textContent = button.getAttribute("data-term");
        panel.querySelector("p").textContent = button.getAttribute("data-plain");
        panel.querySelector("[data-index]").textContent = button.getAttribute("data-index");
      });
    });
  });

  var heroForm = document.querySelector("#hero-lead");
  if (heroForm) {
    heroForm.addEventListener("submit", function (event) {
      event.preventDefault();
      var data = {
        nome: heroForm.nome.value.trim(),
        whatsapp: heroForm.whatsapp.value.trim(),
        email: heroForm.email.value.trim()
      };
      if (!data.nome || !data.whatsapp || !data.email) return;
      sessionStorage.setItem("fiscare-lead", JSON.stringify(data));
      window.location.href = "contato.html";
    });
  }

  var wizard = document.querySelector("form#diagnostico");
  if (!wizard) return;

  var saved = sessionStorage.getItem("fiscare-lead");
  if (saved) {
    try {
      var lead = JSON.parse(saved);
      if (lead.nome) wizard.nome.value = lead.nome;
      if (lead.whatsapp) wizard.whatsapp.value = lead.whatsapp;
      if (lead.email) wizard.email.value = lead.email;
    } catch (error) {
      sessionStorage.removeItem("fiscare-lead");
    }
  }

  var steps = Array.prototype.slice.call(wizard.querySelectorAll("[data-step]"));
  var bars = Array.prototype.slice.call(document.querySelectorAll(".wizard-steps span"));
  var label = document.querySelector("[data-step-label]");
  var current = 0;
  var error = wizard.querySelector(".error");

  function show(index) {
    current = index;
    steps.forEach(function (step, stepIndex) {
      step.hidden = stepIndex !== index;
    });
    bars.forEach(function (bar, barIndex) {
      bar.classList.toggle("on", barIndex <= index);
    });
    if (label) label.textContent = "0" + (index + 1) + " / 03";
    error.style.display = "none";
  }

  function maskPhone(value) {
    var digits = value.replace(/\D/g, "").slice(0, 11);
    if (digits.length < 3) return digits;
    if (digits.length < 7) return "(" + digits.slice(0, 2) + ") " + digits.slice(2);
    if (digits.length < 11) return "(" + digits.slice(0, 2) + ") " + digits.slice(2, 6) + "-" + digits.slice(6);
    return "(" + digits.slice(0, 2) + ") " + digits.slice(2, 7) + "-" + digits.slice(7);
  }

  wizard.whatsapp.addEventListener("input", function () {
    wizard.whatsapp.value = maskPhone(wizard.whatsapp.value);
  });

  function fail(message) {
    error.textContent = message;
    error.style.display = "block";
  }

  function validEmail(value) {
    return /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(value);
  }

  wizard.addEventListener("click", function (event) {
    var next = event.target.closest("[data-next]");
    var prev = event.target.closest("[data-prev]");
    if (!next && !prev) return;
    event.preventDefault();
    if (prev) {
      show(current - 1);
      return;
    }
    if (current === 0) {
      if (wizard.nome.value.trim().split(/\s+/).length < 2) return fail("Informe nome e sobrenome.");
      if (wizard.whatsapp.value.replace(/\D/g, "").length < 10) return fail("Informe um WhatsApp com DDD.");
      if (!validEmail(wizard.email.value.trim())) return fail("Informe um e-mail válido.");
    }
    if (current === 1) {
      if (!wizard.empresa.value.trim()) return fail("Informe o nome da empresa ou do projeto.");
      if (!wizard.ramo.value.trim()) return fail("Conte o ramo de atuação.");
    }
    show(current + 1);
  });

  wizard.addEventListener("submit", function (event) {
    event.preventDefault();
    if (wizard.empresa_extra && wizard.empresa_extra.value) return;
    var areas = Array.prototype.slice.call(wizard.querySelectorAll('input[name="area"]:checked')).map(function (input) {
      return input.value;
    });
    if (!areas.length) return fail("Escolha pelo menos uma área.");
    if (!wizard.consent.checked) return fail("Autorize o contato para enviar o diagnóstico.");

    var cnpj = wizard.cnpj.value.trim();
    var lines = [
      "Olá! Vim pelo site da Fiscare e quero conversar sobre a minha empresa.",
      "",
      "Nome: " + wizard.nome.value.trim(),
      "WhatsApp: " + wizard.whatsapp.value.trim(),
      "E-mail: " + wizard.email.value.trim(),
      "Empresa: " + wizard.empresa.value.trim(),
      "CNPJ: " + (cnpj || "ainda não tenho"),
      "Ramo: " + wizard.ramo.value.trim(),
      "Áreas: " + areas.join(", ")
    ];
    var url = "https://wa.me/5551986165920?text=" + encodeURIComponent(lines.join("\n"));
    sessionStorage.removeItem("fiscare-lead");
    window.location.href = url;
  });

  show(0);
})();
