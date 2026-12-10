// Het enige punt waar de Kit-form-ID's staan: één formulier per aanbodpagina, zodat
// inschrijvingen per pagina apart geteld worden. De sleutel is de waarde van fields[ll_source].
const KIT_FORM_IDS = {
  advertentietest: "KIT_FORM_ID_ADVERTENTIETEST",
  klantenzoeker: "KIT_FORM_ID_KLANTENZOEKER",
  msp: "KIT_FORM_ID_MSP",
  bureaus: "KIT_FORM_ID_BUREAUS",
};

(function () {
  var params = new URLSearchParams(window.location.search);
  var forms = document.querySelectorAll("form[data-kit]");

  forms.forEach(function (form) {
    var source = form.querySelector('input[name="fields[ll_source]"]');
    var id = source && Object.hasOwn(KIT_FORM_IDS, source.value) ? KIT_FORM_IDS[source.value] : "";
    // Zolang de ID van deze pagina een placeholder is, posten we nergens naartoe.
    var configured = id !== "" && id.indexOf("KIT_FORM_ID") !== 0;

    if (configured) {
      form.action = "https://app.kit.com/forms/" + encodeURIComponent(id) + "/subscriptions";
    }

    ["utm_campaign", "utm_content"].forEach(function (key) {
      var input = form.querySelector('input[name="fields[' + key + ']"]');
      if (input) input.value = (params.get(key) || "").slice(0, 200);
    });

    var button = form.querySelector('button[type="submit"]');
    if (button) button.disabled = !configured;
  });
})();
