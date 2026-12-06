/**
 * Science Hub: "Report an issue / feedback" emailer (Google Apps Script web app).
 *
 * The hub's button sends the message here and this script emails it to REPORT_TO
 * (any address, including an Outlook mailbox). Set-up steps are in SETUP.md,
 * section "Report an issue / feedback emails".
 *
 * Only Science staff can use it: each request carries the sender's hub sign-in
 * token, and the script checks it by reading the staff-only hub settings with
 * that token. Students and anyone else are refused. Each person can send at most
 * 5 messages in 10 minutes.
 */

const REPORT_TO = "PUT-YOUR-EMAIL-HERE";   // <- your email address (Outlook is fine)

const PROJECT = "stp-science-hub";
const STAFF_CHECK = "https://firestore.googleapis.com/v1/projects/" + PROJECT + "/databases/(default)/documents/settings/report";

function doPost(e) {
  try {
    const d = JSON.parse((e && e.postData && e.postData.contents) || "{}");
    const email = staffEmail_(String(d.token || ""));
    if (!email) return out_({ ok: false, error: "not-staff" });

    const cache = CacheService.getScriptCache(), key = "n:" + email, n = Number(cache.get(key) || 0);
    if (n >= 5) return out_({ ok: false, error: "too-many" });
    cache.put(key, String(n + 1), 600);

    const msg = clip_(d.message, 3000);
    if (!msg) return out_({ ok: false, error: "empty" });
    const type = clip_(d.type, 60) || "Feedback", page = clip_(d.page, 60) || "Home";
    MailApp.sendEmail({
      to: REPORT_TO,
      replyTo: email,
      name: "Science Hub",
      subject: "Science Hub: " + type + " (" + page + " page)",
      body: msg + "\n\n---\nFrom: " + clip_(d.name, 100) + " <" + email + ">\nPage: " + page + " (" + clip_(d.url, 300) + ")\nBrowser: " + clip_(d.browser, 300) + "\nSent: " + new Date(),
    });
    return out_({ ok: true });
  } catch (err) {
    console.error(err);
    return out_({ ok: false, error: "server" });
  }
}

// Opening the web app URL in a browser shows this, so you can check it is deployed.
function doGet() {
  return out_({ ok: true, service: "Science Hub feedback emailer" });
}

// Run this once from the editor (Run > testEmail) to grant permission and check delivery.
function testEmail() {
  MailApp.sendEmail(REPORT_TO, "Science Hub: test", "The feedback emailer is working. Messages from the hub's Report an issue button will arrive like this.");
}

// Returns the sender's email if the token belongs to signed-in Science staff, else "".
function staffEmail_(token) {
  if (!/^[\w-]+\.[\w-]+\.[\w-]+$/.test(token)) return "";
  const r = UrlFetchApp.fetch(STAFF_CHECK, { headers: { Authorization: "Bearer " + token }, muteHttpExceptions: true });
  if (r.getResponseCode() !== 200) return "";           // hub rules only let staff read settings
  const payload = JSON.parse(Utilities.newBlob(Utilities.base64DecodeWebSafe(token.split(".")[1])).getDataAsString());
  return payload.email_verified ? String(payload.email || "").toLowerCase() : "";
}

function clip_(v, n) { return String(v == null ? "" : v).trim().slice(0, n); }
function out_(o) { return ContentService.createTextOutput(JSON.stringify(o)).setMimeType(ContentService.MimeType.JSON); }
