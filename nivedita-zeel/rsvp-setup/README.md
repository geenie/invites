# RSVP backend setup (Google Sheets + Apps Script)

Free. Takes about 15 minutes. Only the wedding team should have edit access to the Sheet.

## One-time setup
1. Open the Google Sheet that receives RSVPs (or create a new one).
2. **Extensions → Apps Script.** Replace the contents of `Code.gs` with `rsvp-setup/Code.gs` from this repository.
3. Check `RSVP_CLOSES` at the top (10 Jan 2027, 23:59 IST). Keep it equal to `rsvpCloses` in `js/config.js`.
4. Select the `setup` function and press **Run**. Approve the permissions. It creates the `Responses`, `Guests` and `Summary` sheets.
   - If you already have an older `Responses` sheet with different columns, rename it first so the new one starts clean.
5. **Deploy → Manage deployments → edit the existing deployment → Version: New version → Deploy.** Keep **Execute as: Me** and **Who has access: Anyone**. The `/exec` URL stays the same, so `CONFIG.sheetUrl` in `js/config.js` needs no change. For a brand new deployment, paste the new URL into `CONFIG.sheetUrl`.
6. Test: submit a reply on the site. A row must appear in `Responses` and the site must show the thank-you card. If you see "Couldn't send", the deployment is not the new version or access is not "Anyone".

## Guest list and personal links
1. Make `tools/guests.csv` with columns `name,version,party`. Do not commit it (it is in `.gitignore`).
2. `python3 tools/make_links.py tools/guests.csv https://YOUR-SITE`
3. Paste the rows of `tools/guests_with_links.csv` (no header) into the `Guests` sheet, columns A to E.
4. Send each guest their own link. A guest who opens it sees their name, the guest count pre-filled, and can change their reply until RSVPs close.

Guests without a personal link can still reply. Their reply is tied to the browser they used, so they can edit it only on that device.

## What the team sees
- `Responses`: one row per reply, updated in place when a guest changes it.
- `Summary`: totals, per-day headcount, per-version counts, and a list of invited guests who have not replied.
- Messages and replies are visible only to people who can open the Sheet. The website never shows anyone's reply to another guest.

## Behaviour
- After `RSVP_CLOSES` the server refuses new and changed replies. Add late replies by hand in `Responses`.
- Text is stored as literal text, so a message beginning with `=` cannot run as a formula.
- A hidden form field catches simple bots. Input is validated on the server (name, guest count 1 to 15, at least one day).

## Tests
`node rsvp-setup/test.js` checks the validation rules in `Code.gs`.
