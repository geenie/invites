/**
 * RSVP backend for the wedding site (Google Apps Script, bound to a Google Sheet).
 * Setup steps are in README.md. Run setup() once, then deploy as a Web app.
 *
 * Sheets used:
 *   Responses  one row per guest or family (updated in place when they change their reply)
 *   Guests     optional invite list: token | name | version | party   (see tools/make_links.py)
 *   Summary    totals for the wedding team (created by setup())
 */

const RSVP_CLOSES = new Date('2027-01-10T23:59:59+05:30');   // keep in sync with CONFIG.rsvpCloses in js/config.js
const MAX_GUESTS = 15;
const VERSIONS = ['bride', 'groom', 'colleagues'];
// Text columns are stored as literal text so a message like "=1+1" is never run as a formula.
// guests is a number and day1/day2 are TRUE/FALSE so the Summary formulas can add them up.
const FORMATS = ['@', '@', '@', '@', '@', '@', '@', '0', 'General', 'General', '@'];
const HEADERS = ['id', 'submittedAt', 'updatedAt', 'version', 'token', 'name', 'attending', 'guests', 'day1', 'day2', 'message'];

/* ---------- pure helpers (unit-tested in test.js) ---------- */

function clean_(v, max) {
  return String(v == null ? '' : v).replace(/[\u0000-\u0008\u000B\u000C\u000E-\u001F]/g, '').trim().slice(0, max);
}

/** Returns {ok:true, rec} or {ok:false, error}. Never trusts the browser. */
function validate_(p) {
  if (!p || typeof p !== 'object') return { ok: false, error: 'Invalid request' };
  if (p.website) return { ok: false, error: 'Rejected' };                       // honeypot field filled in by bots
  const id = clean_(p.id, 40);
  if (!/^[A-Za-z0-9]{6,40}$/.test(id)) return { ok: false, error: 'Invalid request' };
  const name = clean_(p.name, 80);
  if (!name) return { ok: false, error: 'Please enter your name' };
  const attending = p.attending === 'Yes' ? 'Yes' : p.attending === 'No' ? 'No' : null;
  if (!attending) return { ok: false, error: 'Please choose whether you will attend' };
  const day1 = attending === 'Yes' && p.day1 === true;
  const day2 = attending === 'Yes' && p.day2 === true;
  if (attending === 'Yes' && !day1 && !day2) return { ok: false, error: 'Please pick at least one day' };
  let guests = 0;
  if (attending === 'Yes') {
    guests = parseInt(p.guests, 10);
    if (!(guests >= 1 && guests <= MAX_GUESTS)) return { ok: false, error: 'Guests must be between 1 and ' + MAX_GUESTS };
  }
  const version = VERSIONS.indexOf(p.version) >= 0 ? p.version : '';
  return {
    ok: true,
    rec: {
      id: id,
      token: /^[A-Za-z0-9]{1,24}$/.test(p.token || '') ? p.token : '',
      version: version,
      name: name,
      attending: attending,
      guests: guests,
      day1: day1,
      day2: day2,
      message: clean_(p.message, 500)
    }
  };
}

function json_(obj) {
  return ContentService.createTextOutput(JSON.stringify(obj)).setMimeType(ContentService.MimeType.JSON);
}

function now_() {
  return Utilities.formatDate(new Date(), 'Asia/Kolkata', 'yyyy-MM-dd HH:mm:ss') + ' IST';
}

/* ---------- web app entry points ---------- */

function doPost(e) {
  try {
    if (new Date() > RSVP_CLOSES) return json_({ ok: false, error: 'closed' });
    let body;
    try { body = JSON.parse(e.postData.contents); } catch (err) { return json_({ ok: false, error: 'Invalid request' }); }
    const v = validate_(body);
    if (!v.ok) return json_(v);
    const lock = LockService.getScriptLock();
    lock.waitLock(15000);
    try {
      saveRsvp_(v.rec);
    } finally {
      lock.releaseLock();
    }
    return json_({ ok: true });
  } catch (err) {
    console.error('doPost failed: ' + err + ' ' + (err && err.stack));
    return json_({ ok: false, error: 'Something went wrong. Please try again.' });
  }
}

function doGet(e) {
  try {
    const a = (e && e.parameter) || {};
    if (a.action !== 'lookup') return json_({ ok: false, error: 'Unknown action' });
    const id = clean_(a.id, 40);
    if (!/^[A-Za-z0-9]{6,40}$/.test(id)) return json_({ ok: false, error: 'Invalid request' });
    return json_({ ok: true, guest: findGuest_(id), rsvp: findRsvp_(id) });
  } catch (err) {
    console.error(err);
    return json_({ ok: false, error: 'Something went wrong' });
  }
}

/* ---------- sheet access ---------- */

function sheet_(name) {
  return SpreadsheetApp.getActive().getSheetByName(name);
}

/** Creates the Responses sheet (headers and column formats) if it does not exist yet. */
function ensureResponses_() {
  const ss = SpreadsheetApp.getActive();
  let sh = ss.getSheetByName('Responses');
  if (!sh) sh = ss.insertSheet('Responses');
  if (sh.getLastRow() === 0) {
    sh.getRange(1, 1, 1, HEADERS.length).setValues([HEADERS]).setFontWeight('bold');
    sh.setFrozenRows(1);
  }
  FORMATS.forEach(function (f, i) { sh.getRange(2, i + 1, sh.getMaxRows() - 1, 1).setNumberFormat(f); });
  return sh;
}

function saveRsvp_(r) {
  const sh = sheet_('Responses') || ensureResponses_();
  const last = sh.getLastRow();
  const ids = last > 1 ? sh.getRange(2, 1, last - 1, 1).getValues().map(function (x) { return x[0]; }) : [];
  const idx = ids.indexOf(r.id);
  const guest = findGuest_(r.id);
  const ts = now_();
  const submitted = idx >= 0 ? sh.getRange(idx + 2, 2).getValue() : ts;
  const row = [r.id, submitted, ts, r.version || (guest && guest.version) || '', guest ? r.token : '', r.name,
               r.attending, r.guests, r.day1, r.day2, r.message];
  const rowNum = idx >= 0 ? idx + 2 : last + 1;
  const range = sh.getRange(rowNum, 1, 1, HEADERS.length);
  range.setNumberFormats([FORMATS]);               // formats first, then values
  range.setValues([row]);
}

function findGuest_(token) {
  const sh = sheet_('Guests');
  if (!sh || sh.getLastRow() < 2) return null;
  const rows = sh.getRange(2, 1, sh.getLastRow() - 1, 4).getValues();
  for (let i = 0; i < rows.length; i++) {
    if (String(rows[i][0]) === token) return { name: String(rows[i][1]), version: String(rows[i][2]), party: Number(rows[i][3]) || 0 };
  }
  return null;
}

function findRsvp_(id) {
  const sh = sheet_('Responses');
  if (!sh || sh.getLastRow() < 2) return null;
  const rows = sh.getRange(2, 1, sh.getLastRow() - 1, HEADERS.length).getValues();
  for (let i = 0; i < rows.length; i++) {
    if (String(rows[i][0]) === id) {
      const r = rows[i];
      return { name: String(r[5]), attending: String(r[6]), guests: Number(r[7]) || 0,
               day1: r[8] === true || r[8] === 'TRUE', day2: r[9] === true || r[9] === 'TRUE', message: String(r[10]) };
    }
  }
  return null;
}

/* ---------- one-time setup ---------- */

function setup() {
  const ss = SpreadsheetApp.getActive();
  ensureResponses_();

  let g = ss.getSheetByName('Guests') || ss.insertSheet('Guests');
  if (g.getLastRow() === 0) {
    g.getRange(1, 1, 1, 5).setValues([['token', 'name', 'version', 'party', 'link']]).setFontWeight('bold');
    g.setFrozenRows(1);
  }

  let s = ss.getSheetByName('Summary') || ss.insertSheet('Summary');
  s.clear();
  const R = 'Responses!';
  const rows = [
    ['Wedding RSVP summary', ''],
    ['Replies received', '=COUNTA(' + R + 'A2:A)'],
    ['Attending (replies)', '=COUNTIF(' + R + 'G2:G,"Yes")'],
    ['Declined (replies)', '=COUNTIF(' + R + 'G2:G,"No")'],
    ['Total guests attending', '=SUMIFS(' + R + 'H2:H,' + R + 'G2:G,"Yes")'],
    ['Guests on Day 1', '=SUMIFS(' + R + 'H2:H,' + R + 'G2:G,"Yes",' + R + 'I2:I,TRUE)'],
    ['Guests on Day 2', '=SUMIFS(' + R + 'H2:H,' + R + 'G2:G,"Yes",' + R + 'J2:J,TRUE)'],
    ['Guests on both days', '=SUMIFS(' + R + 'H2:H,' + R + 'G2:G,"Yes",' + R + 'I2:I,TRUE,' + R + 'J2:J,TRUE)'],
    ['Invited on the Guests sheet', '=COUNTA(Guests!A2:A)'],
    ['', ''],
    ['By version', 'Replies / Attending / Guests / Day 1 / Day 2']
  ];
  VERSIONS.forEach(function (v) {
    rows.push([v,
      '=COUNTIF(' + R + 'D2:D,"' + v + '")&" / "&COUNTIFS(' + R + 'D2:D,"' + v + '",' + R + 'G2:G,"Yes")&" / "&SUMIFS(' + R + 'H2:H,' + R + 'D2:D,"' + v + '",' + R + 'G2:G,"Yes")' +
      '&" / "&SUMIFS(' + R + 'H2:H,' + R + 'D2:D,"' + v + '",' + R + 'I2:I,TRUE)&" / "&SUMIFS(' + R + 'H2:H,' + R + 'D2:D,"' + v + '",' + R + 'J2:J,TRUE)']);
  });
  s.getRange(1, 1, rows.length, 2).setValues(rows.map(function (r) { return r; }));
  s.getRange(1, 1).setFontWeight('bold').setFontSize(14);
  s.getRange(11, 1, 1, 2).setFontWeight('bold');
  s.getRange('D1').setValue('Invited but not replied yet').setFontWeight('bold');
  s.getRange('D2').setFormula('=IFERROR(FILTER(Guests!B2:B, Guests!A2:A<>"", ISNA(MATCH(Guests!A2:A, Responses!E2:E, 0))),"")');
  s.setColumnWidth(1, 240); s.setColumnWidth(2, 320); s.setColumnWidth(4, 260);
}
