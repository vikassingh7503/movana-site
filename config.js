/* MOVANA — the ONE place to switch on contact channels.
   Leave a value as "" until you have it: the site then shows a friendly "coming soon" state
   instead of a broken button. Nothing else needs editing.

   WHATSAPP_NUMBER : digits with country code, no + or spaces, e.g. "91XXXXXXXXXX"
   CONTACT_EMAIL   : the inbox that should receive enquiries
   FORM_ENDPOINT   : a form service URL that accepts a POST (e.g. Formspree "https://formspree.io/f/xxxx").
                     If set, the forms submit there. If empty, the forms fall back to WhatsApp, then email.
*/
window.MOVANA_CONFIG = {
  WHATSAPP_NUMBER: "",
  CONTACT_EMAIL: "",
  FORM_ENDPOINT: ""
};
