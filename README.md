# ScalyCam

A React Native / Expo app for tracking body weight, meals and estimated nutrition, with Bluetooth support for a compatible camera-equipped kitchen scale. The backend uses Supabase Auth, Postgres, Storage and Deno Edge Functions; meal recognition uses the Anthropic API.

[![ScalyCam R12 folded for travel and opened above a 300 mm dinner plate](docs/hardware/r12/previews/ScalyCam-R12-overview.png)](docs/hardware/r12/previews/ScalyCam-R12-overview.png?raw=1)

[Phone app](#phone-app) · [P0 tabletop prototype](#p0-tabletop-prototype) · [R12 portable scale](#r12-portable-scale) · [Earlier hardware](#earlier-hardware) · [App setup](#app-setup)

## Phone app

These screenshots show the Expo app running in a phone-sized browser with fictional meals and weights. The pairing screen shows the scan prompt. Connecting a physical scale requires a native build.

**Today and meal details.** The dashboard shows calories remaining, progress toward each nutrient target and the day's meals. Opening lunch shows its estimated weight and calories by ingredient.

<p>
  <a href="docs/previews/app/today.png?raw=1"><img src="docs/previews/app/today.png" width="300" alt="Today dashboard with calories remaining, protein, carbohydrate and fat bars, and two example meals"></a>
  <a href="docs/previews/app/meal-details.png?raw=1"><img src="docs/previews/app/meal-details.png" width="300" alt="Lunch details with a 395 g total and entries for salmon, brown rice and broccoli"></a>
</p>

**Weight and history.** The weight log combines a number pad with recent entries. History shows daily weights, the seven-day average and calorie intake over the selected period.

<p>
  <a href="docs/previews/app/weight.png?raw=1"><img src="docs/previews/app/weight.png" width="300" alt="Weight entry screen with 71.4 kg on the keypad, a previous entry of 71.3 kg and the seven-day average line"></a>
  <a href="docs/previews/app/history.png?raw=1"><img src="docs/previews/app/history.png" width="300" alt="Thirty-day history showing a weight trend, daily calorie intake and individual days"></a>
</p>

**First use and scale pairing.** The welcome screen introduces the camera scale. The pairing screen shows how to put a compatible scale into pairing mode and start a scan.

<p>
  <a href="docs/previews/app/welcome.png?raw=1"><img src="docs/previews/app/welcome.png" width="300" alt="Welcome screen with a camera-scale illustration and a Get started button"></a>
  <a href="docs/previews/app/pairing.png?raw=1"><img src="docs/previews/app/pairing.png" width="300" alt="Pair your scale screen showing the side-button instructions and Scan for scale button"></a>
</p>

## P0 tabletop prototype

The first bench build pairs a floating weighing deck with an overhead camera on a separate cardboard stand. The exploded view shows how the deck, support, load cell and fixed base stack together. [P0 build guide and CAD](docs/hardware/p0/)

[![P0 assembled on the left and exploded on the right, with the weighing deck lifted off the load cell and fixed base](docs/hardware/p0/ScalyCam-P0-overview.png)](docs/hardware/p0/ScalyCam-P0-overview.png?raw=1)

The bridge holds the lens 325 mm above the weighing surface. Assemble it separately so its feet and USB cable stay clear of the floating deck.

[![Front view and cutting dimensions for the cardboard camera bridge, with a 325 mm lens height marked above the deck](docs/hardware/p0/ScalyCam-P0-camera-guide.png)](docs/hardware/p0/ScalyCam-P0-camera-guide.png?raw=1)

**A1 print plates.** Plate 1 prints the fixed base. Plate 2 prints the deck support and the optional 0.8 mm shim. The project reuses the R12 weighing deck. [Two-plate Bambu Studio project](docs/hardware/p0/ScalyCam-P0-A1-PLA.3mf)

<p>
  <a href="docs/hardware/p0/previews/a1-plate-1-base.png?raw=1"><img src="docs/hardware/p0/previews/a1-plate-1-base.png" width="260" alt="A1 plate 1 with the P0 fixed base"></a>
  <a href="docs/hardware/p0/previews/a1-plate-2-support-shim.png?raw=1"><img src="docs/hardware/p0/previews/a1-plate-2-support-shim.png" width="260" alt="A1 plate 2 with the deck support and optional shim"></a>
</p>

## R12 portable scale

The camera folds under the attached cover for travel. In use, the weighing surface stands clear of the enclosure so a wider dish can overhang. The third view shows a 300 mm dinner plate. [R12 assembly guide, Blender model and CAD](docs/hardware/r12/)

[![R12 folded, deployed with an empty weighing deck, and deployed with a 300 mm dinner plate](docs/hardware/r12/previews/ScalyCam-R12-three-views.png)](docs/hardware/r12/previews/ScalyCam-R12-three-views.png?raw=1)

**Inside the scale.** The XIAO ESP32-S3 Sense camera board sits on the arm. The HX711 amplifier, load cell and CyberBrick battery sit below the deck.

[![Exploded R12 assembly with callouts for the camera board, HX711 amplifier, load cell and PC003 battery](docs/hardware/r12/previews/ScalyCam-R12-exploded-labeled.png)](docs/hardware/r12/previews/ScalyCam-R12-exploded-labeled.png?raw=1)

**Cover release.** The R12 cutout on the right gives a thumb access to the latch. Retention and carrying loads still need a physical test.

[![Close-up of the recessed R11 release and the wider R12 thumb opening](docs/hardware/r12/previews/ScalyCam-R12-release-comparison.png)](docs/hardware/r12/previews/ScalyCam-R12-release-comparison.png?raw=1)

**H2C print plates.** The eight-plate PLA layout shows the deck, chassis, folding arm, one-piece cover and fit samples. [Eight-plate Bambu Studio project](docs/hardware/r12/ScalyCam-R12-H2C-PLA.3mf)

[![Eight H2C plates labeled with their R12 printed parts and slicer estimates](docs/hardware/r12/previews/ScalyCam-R12-plates.png)](docs/hardware/r12/previews/ScalyCam-R12-plates.png?raw=1)

## Earlier hardware

<details>
<summary>Integrated Fold v3 and the separate-stand prototype</summary>

**Integrated Fold v3.** The camera head and arms fold into the enclosure. [Deployed STEP](docs/hardware/integrated-fold-h2c-v3/deployed.step) · [Closed STEP](docs/hardware/integrated-fold-h2c-v3/closed.step)

<p>
  <a href="docs/hardware/integrated-fold-h2c-v3/deployed-cad.png?raw=1"><img src="docs/hardware/integrated-fold-h2c-v3/deployed-cad.png" width="260" alt="Integrated Fold v3 with the camera arm deployed"></a>
  <a href="docs/hardware/integrated-fold-h2c-v3/closed-cad.png?raw=1"><img src="docs/hardware/integrated-fold-h2c-v3/closed-cad.png" width="260" alt="Integrated Fold v3 closed for transport"></a>
</p>

**Separate-stand prototype.** The assembly and load-path diagram show how the camera stand and scale are supported independently. [Assembly STEP](docs/hardware/prototype/assembly.step) · [Printable STL files](docs/hardware/prototype/stl/)

<p>
  <a href="docs/hardware/prototype/assembly-preview.png?raw=1"><img src="docs/hardware/prototype/assembly-preview.png" width="260" alt="Early scale assembly with the independent camera stand"></a>
  <a href="docs/hardware/prototype/load-path.png?raw=1"><img src="docs/hardware/prototype/load-path.png" width="320" alt="Top and cross-section diagrams showing the load path through the deck and beam"></a>
</p>

</details>

## Layout

This is a source-only public release with a fresh Git history. It contains no personal health records, deployed service credentials, device photos or original deployment configuration. Tests use explicitly synthetic inputs; bundled icons are newly generated geometric graphics.

- `app/` — Expo SDK 56 app, onboarding, meal history, weight charts and BLE integration.
- `backend/supabase/` — database schema, access policies and Edge Functions.
- `backend/prompts/` — recognition and nutrition prompts.
- `backend/DEPLOYMENT.md` — configuring your own backend.

Using a compatible scale requires separate firmware. BLE and native storage require a native development build; Expo Go and a browser do not provide the complete device workflow.

[Hardware documentation](docs/hardware/README.md) includes all model poses, editable CadQuery sources, and assembly instructions.

## App setup

Use Node.js 20.19 or later and npm. The release was checked with Node.js 25.

```sh
cd app
npm ci --ignore-scripts
cp .env.example .env.local
# Edit .env.local with your own Supabase URL and public anon key.
npm start
```

Set `EXPO_PUBLIC_SUPABASE_URL` and `EXPO_PUBLIC_SUPABASE_ANON_KEY` for your own project. Never put a service-role key or other server credential in an `EXPO_PUBLIC_*` variable: those values are bundled into the app. Optional `EXPO_PUBLIC_POSTHOG_KEY` enables analytics; leaving it unset disables analytics initialization.

`app.json` uses the placeholder identifier `org.example.scalycam`. Choose your own iOS bundle ID and Android package before making a native build. `eas.json` includes generic build profiles without an Apple account, team, App Store ID or EAS project ID. Configure your own signing and build account locally. The initial dependency install above skips lifecycle scripts; a particular native build tool may require its documented local setup.

## Checks

```sh
cd app
npm test
npm run typecheck
```

Backend normalization checks, with Deno installed:

```sh
cd backend
# Downloads the pinned public assertion library; no backend credentials required.
deno test supabase/functions/_shared/normalize_test.ts
```

Native device pairing, push notifications, real model calls, migrations against a live database and store signing require your own infrastructure and device testing. This source release does not deploy or configure them automatically. See `VALIDATION.md` for release checks and known limitations.

## Data and configuration

The app starts without seeded user records. Old design mockups, deployment-specific documents and data seeds are excluded. The nutrition tests contain invented arithmetic fixtures; they are not a diet recommendation or a record of a real person. The app's estimates require review before relying on them.

Do not commit populated environment files, personal exports, backups, uploads or device photos. Local exclusions are listed in `.gitignore`. Review staged files before every contribution; an ignore file alone cannot detect secrets embedded in source.

## License

Original ScalyCam application and backend code is available under the [MIT License](LICENSE), copyright 2026 zxhderifish. This replaces the earlier proprietary designation for the owner's code in this public release.

The [ScalyCam mechanical designs](docs/hardware/README.md#license) are licensed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

Third-party code and dependencies retain their own licenses. The Expo template's existing copyright and MIT notice is preserved in [app/LICENSE](app/LICENSE). See [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) and the dependency license inventory; the root MIT grant does not relicense those components.
