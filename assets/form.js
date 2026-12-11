// Het enige punt waar de Kit-form-ID's staan: één formulier per aanbodpagina, zodat
// inschrijvingen per pagina apart geteld worden. De sleutel is de waarde van fields[ll_source].
const KIT_FORM_IDS = {
  advertentietest: "KIT_FORM_ID_ADVERTENTIETEST",
  klantenzoeker: "KIT_FORM_ID_KLANTENZOEKER",
  msp: "KIT_FORM_ID_MSP",
  bureaus: "KIT_FORM_ID_BUREAUS",
};

(function () {
  // Alleen deze parameters mogen in het adres blijven staan. Andere parameters (fbclid, of per
  // ongeluk een e-mailadres of token in een link) halen we uit de adresbalk, zodat ze ook niet via
  // de Referer-header of het referrer-veld bij Kit terechtkomen.
  // Volgorde: campagne en advertentie eerst, zodat die altijd binnen de 500 tekens van het
  // referrer-veld vallen. Elke waarde is na encoderen hooguit 120 tekens.
  var TOEGESTAAN = ["utm_campaign", "utm_content", "utm_source", "utm_medium", "utm_term"];
  var params = new URLSearchParams(window.location.search);
  var schoon = new URLSearchParams();
  // Inkorten per hele Unicode-tekens (Array.from), zodat er nooit een halve emoji overblijft
  // waarop encodeURIComponent een fout gooit. Gaat er toch iets mis, dan laten we die
  // parameter weg: het formulier moet altijd blijven werken.
  TOEGESTAAN.forEach(function (key) {
    try {
      var tekens = Array.from(params.get(key) || "").slice(0, 200);
      while (tekens.length && encodeURIComponent(tekens.join("")).length > 120) tekens.pop();
      if (tekens.length) schoon.set(key, tekens.join(""));
    } catch (e) {
      /* parameter overslaan */
    }
  });
  var schoonAdres = window.location.origin + window.location.pathname + (schoon.toString() ? "?" + schoon.toString() : "");
  if (schoonAdres !== window.location.href.split("#")[0] && window.history && window.history.replaceState) {
    window.history.replaceState(null, "", schoonAdres + window.location.hash);
  }
  params = schoon;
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
    // eerste. De referrer bewaart Kit per formulier-aanmelding, dus geven we het pagina-adres mee
    // met alleen de toegestane UTM-parameters (zie hierboven), als veld én via de referrer-policy.
    var referrer = form.querySelector('input[name="referrer"]');
    if (!referrer) {
      referrer = document.createElement("input");
      referrer.type = "hidden";
      referrer.name = "referrer";
      form.appendChild(referrer);
    }
    referrer.value = schoonAdres.slice(0, 500);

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
