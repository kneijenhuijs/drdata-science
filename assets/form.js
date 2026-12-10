// Het enige punt waar het Kit-form-ID staat. Alle aanbodpagina's gebruiken dit ene formulier;
// de bron per pagina gaat mee in fields[ll_source].
const KIT_FORM_ID = "KIT_FORM_ID";

(function () {
  var params = new URLSearchParams(window.location.search);
  var forms = document.querySelectorAll("form[data-kit]");
  // Zolang het placeholder-ID er staat, posten we nergens naartoe.
  var configured = KIT_FORM_ID !== "KIT_FORM_ID";

  forms.forEach(function (form) {
    form.action = "https://app.kit.com/forms/" + encodeURIComponent(KIT_FORM_ID) + "/subscriptions";

    ["utm_campaign", "utm_content"].forEach(function (key) {
      var input = form.querySelector('input[name="fields[' + key + ']"]');
      if (input) input.value = (params.get(key) || "").slice(0, 200);
    });

    var button = form.querySelector('button[type="submit"]');
    if (button) button.disabled = !configured;
  });
})();
