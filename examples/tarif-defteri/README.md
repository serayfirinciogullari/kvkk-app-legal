# Example: Tarif Defteri (fictional app)

A made-up recipe app used to show what kvkk-app-legal produces. **Illustration only: the developer, e-mail and answers are invented, and these texts are not legal advice. Don't copy them for a real app.** `app/` and `api/` contain only the manifest files the scanner reads; there is no real app behind them.

- `scan-output.md`: what `scan_app.py --root app --root api` printed
- `legal/`: the documents Claude wrote by following the skill, after "confirming" the inventory with a fictional developer
- `legal/site/`: the static site `build_site.py` generated from them
