# Google Sheet editor: setup for the Olive Cafe (about 15 minutes, once)

The owner edits a Google Sheet (menu, prices, hours, phone, a banner message). They click
**Website > Update website now** and the live site rebuilds in about a minute. If the sheet can't be read
for any reason, the site just keeps its last saved content, so it never breaks.

Do this AFTER the owner says yes. Do it from the owner's own Google account if you can (see step 6).

## 1. Make the sheet
1. Go to sheets.google.com and make a new blank sheet named "Olive Cafe Website".
2. Make 3 tabs named exactly **Menu**, **Groups**, **Info** (capital first letter, no spaces).
3. In each tab: File > Import > Upload, pick the matching file from `sheet-template/`
   (`Menu.csv`, `Groups.csv`, `Info.csv`). Choose **Replace current sheet**, and **UNCHECK
   "Convert text to numbers, dates and formulas"**. (If you forget, prices may show as $9.00. The site
   cleans that up, but unchecking is cleaner.)
4. Delete the extra blank "Sheet1" tab if it is still there.
5. **Share** > General access > **Anyone with the link: Viewer**. The site reads the sheet with no login,
   so this is required. Add the owner as an **Editor** by email.
6. Copy the sheet ID: the long code in the sheet's web address between `/d/` and `/edit`.

## 2. Tell the site about the sheet
Create a file named `sheet.json` in the olive-cafe folder:
```
{"sheet_id": "PASTE-THE-ID-HERE"}
```
Test it on your computer first: `python3 build.py` should print "Info tab: read. Menu tab: read."
Then commit and push.

## 3. Netlify
The repo already has `netlify.toml` (build command `python3 build.py`, publish directory `.`).
1. Netlify > the site > Site configuration > Build & deploy > Continuous deployment > confirm the build
   command shows `python3 build.py` after the next deploy.
2. Build hooks > Add build hook > name "Sheet", branch `main`. Copy the link it gives you.

## 4. The "Update website now" button
1. In the sheet: Extensions > Apps Script. Delete the sample code, paste everything from
   `sheet-template/apps-script.gs`, click Save.
2. Reload the sheet. A **Website** menu appears. Click Website > One-time setup and paste the Netlify link.
   (Google asks to allow the script the first time: Advanced > Go to project > Allow.)

## 5. Test before you hand it over
1. Change a price in the Menu tab. Click Website > Update website now. Wait one minute. Refresh the site.
2. Type something in the Info tab's `announcement` row. Update. A green banner should appear on every page.
   Clear it again to remove the banner.
3. Hide an item by deleting its row, update, confirm it is gone.

## 6. Hand off
Send the owner the sheet link (Editor access) and `docs/OWNER-GUIDE.md`. The Netlify build-hook link is the
only secret and it lives inside the sheet's script. Do not share it anywhere else.

## Notes and limits
- The sheet controls: the whole menu, prices, descriptions, group notes, phone, address, hours, Facebook link, the banner message, and the home page About paragraph and quote. Photos and the About text are not in the sheet
  (changing those is a paid edit by you).
- Deleting a row removes the item. A row with a blank Item or blank Menu section is ignored.
- The menu tabs on the site follow the order the sections first appear in the Menu tab.
- The home page's About us paragraph and quote come from the `about_home`, `quote` and `quote_by` rows of the Info tab. If those rows are missing, the saved text is used.
- An older sheet may still have a "Show on home page (Y)" column in the Menu tab. It is ignored and can be left alone or deleted.
- Keep the first column of the Info tab and the three tab names exactly as they are.
- Hours rows look like `Monday | 7:00 am | 3:00 pm`. For a closed day write `Monday | |`.
- If an update does not show, open the Netlify Deploys page: it shows the build log, and a line like
  `could not read tab "Menu"` means the sheet is not shared or a tab was renamed.
