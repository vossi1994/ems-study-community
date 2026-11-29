# EMS Study — Community Edition

A small, German-language, self-hostable educational project for emergency medical services (EMS) trainees and instructors. This initial release provides transparent score calculations, formative questions and fictional case exercises. It is independent of any proprietary application or service.

**Education and simulation only.** Not clinically validated, not intended for actual patient assessment or treatment. Never enter real patient information.

## Features

- NEWS2 practice calculator with both oxygen saturation scales, explicit oxygen input, component scores, aggregate category and single-parameter warning; session-only practice history.
- qSOFA practice calculator; not a standalone sepsis screening or diagnostic tool.
- 12 questions (single or multiple selection) with immediate feedback and citations.
- Two fictional case exercises, three questions each.
- Responsive German interface; no login, tracking, database, external runtime dependencies or network API.

## Getting started

Requirements: a modern browser and any static web server (Python 3 is one convenient option). No build, package install or secrets needed.

```sh
python3 -m http.server 8000 --bind 127.0.0.1
```

Open http://127.0.0.1:8000. Do not open index.html via file://; the browser uses ES modules. For online hosting, serve the same static files over HTTPS. Use a separate hosting directory. Hosting providers may log access; review privacy and legal obligations before deployment.

## Tests

Requires Node.js 22 or later for the built-in test runner:

```sh
node --test tests/scores.test.mjs
```

Optional browser smoke test (Python 3, Playwright, Chromium):

```sh
python3 -m pip install playwright==1.51.0
python3 -m playwright install chromium
python3 tests/browser.py
```

Set `CHROMIUM_PATH` only if you have an approved local Chromium installation. The browser test needs permission to access a local test web server. Automated tests check technical behavior, not clinical validity.

## Architecture and contribution

- `index.html`: application shell and restrictive content security policy.
- `src/app.mjs`: accessible form controls, calculator rendering, quiz and case state.
- `src/scores.mjs`: pure, validated scoring functions.
- `src/content.mjs`: small educational dataset and source references.
- `src/quiz.mjs`: shuffled choices and exact-set answer grading.
- `src/style.css`: responsive layout using system fonts.
- `tests/`: repeatable score and browser checks.

See [CONTRIBUTING.md](CONTRIBUTING.md) for how to add tests or content. Potential next steps include accessibility testing, source verification, and more independently authored exercises. Adoption, user counts and external contributions are not claimed.

## Sources and limitations

NEWS2: Royal College of Physicians, 2017. [Official source and reproduction conditions](https://www.rcp.ac.uk/resources/national-early-warning-score-news-2/). Only the independently implemented numerical logic and original educational wording are included, not the original charts or report. The German educational interface is not endorsed by the RCP. See [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) and [DISCLAIMER.md](DISCLAIMER.md).

qSOFA: Singer et al., JAMA 2016, [DOI](https://doi.org/10.1001/jama.2016.0287). A low qSOFA does not exclude sepsis. NEWS2 is not a universal German resuscitation-room activation rule. Follow local protocols in real clinical settings.

## License

GNU GPL version 3 only, for the original code and independently authored content in this repository. The retained MIT notice applies to the small reused helper from the original project; see [ORIGINAL-MIT-NOTICE.txt](ORIGINAL-MIT-NOTICE.txt). No rights are granted to third-party marks or source publications. No affiliation with guideline publishers is implied. The GPL applies to this repository, not to separate works merely because they share an owner. See [LICENSE](LICENSE).
