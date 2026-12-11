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
    var id = source && Object.prototype.hasOwnProperty.call(KIT_FORM_IDS, source.value) ? KIT_FORM_IDS[source.value] : "";
    // Zolang de ID van deze pagina een placeholder is, posten we nergens naartoe.
    var configured = id !== "" && id.indexOf("KIT_FORM_ID") !== 0;

    if (configured) {
      form.action = "https://app.kit.com/forms/" + encodeURIComponent(id) + "/subscriptions";
    }

    ["utm_campaign", "utm_content"].forEach(function (key) {
      var input = form.querySelector('input[name="fields[' + key + ']"]');
      if (input) input.value = (params.get(key) || "").slice(0, 200);
    });

    // Kit bewaart custom fields per persoon: een tweede aanmelding overschrijft de UTM's van de
    // eerste. De referrer bewaart Kit per formulier-aanmelding, dus geven we het volledige
    // pagina-adres (met UTM's) mee, als veld én via de referrer-policy in <head>.
    var referrer = form.querySelector('input[name="referrer"]');
    if (!referrer) {
      referrer = document.createElement("input");
      referrer.type = "hidden";
      referrer.name = "referrer";
      form.appendChild(referrer);
    }
    referrer.value = window.location.href.slice(0, 500);

    // Velden die alleen bij een bepaald antwoord horen. Zonder JS blijven ze gewoon zichtbaar.
    form.querySelectorAll("[data-show-if]").forEach(function (field) {
      var rule = field.getAttribute("data-show-if").split("=");
      var control = form.querySelector('[name="fields[' + rule[0] + ']"]');
      if (!control) return;
      // Verborgen velden sturen niets mee: uitgeschakelde controls worden niet gepost.
      var sync = function () {
        var hide = control.value !== rule[1];
        field.hidden = hide;
        field.querySelectorAll("input, select, textarea").forEach(function (el) {
          el.disabled = hide;
          if (hide) el.value = "";
        });
      };
      control.addEventListener("change", sync);
      sync();
    });

    var button = form.querySelector('button[type="submit"]');
    if (button) button.disabled = !configured;
  });
})();
