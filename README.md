# Fund T0 Dashboard

Public GitHub Pages report with a daily GitHub Actions refresh at 09:15 Asia/Shanghai.

The updater reads published unit NAVs from Eastmoney's fund history API. If a fund has not published a new NAV yet or a lookup fails, the report keeps the latest stored value and marks that status in the table.

To publish, enable GitHub Pages from **Settings → Pages → Deploy from a branch → main / root**.
