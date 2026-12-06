/*
  MOVANA website configuration — the ONE place to edit.

  whatsappNumber : MOVANA's official WhatsApp number, international format, digits only
                   (India: 91 + 10 digits, e.g. "919XXXXXXXXX"). LEAVE EMPTY until the real number is known:
                   the enquiry forms then show a friendly "not connected yet" message and nothing is sent.
  contactEmail   : optional official email. Shows an Email link and is used as a prefilled-email fallback
                   if WhatsApp is not set. Leave empty if there is none.
  societyName / societyLocation / brandName : used to prefill the forms and text.

  Forms never submit to a server. With a number set they open WhatsApp with a prefilled message
  that the visitor reviews and sends. Do NOT add medical details to those messages.
  The health-screening page never sends, saves or uploads anything (Print / Save as PDF only).
*/
window.MOVANA_CONFIG = {
  whatsappNumber: "",
  contactEmail: "",
  societyName: "Corona Optus",
  societyLocation: "Sector 37C, Gurugram",
  brandName: "MOVANA"
};
