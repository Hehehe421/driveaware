# DriveAware
**Ambient temperature awareness for active navigation**

An independent proof of concept for an unobtrusive, location-specific outside-air temperature indicator beneath the speed limit. It shows a temperature only when connectivity and data validation pass, and hides it when they do not.

**Demonstration only.** This project does not provide real navigation, weather, vehicle telemetry, road-surface temperature, or ice detection. Do not use it while driving. All temperatures, speed limits, sample metadata, and route progression are illustrative. DriveAware is not affiliated with Apple, Google, or their mapping services.

## Try it
Open `index.html` in a modern browser. No install, API key, account, internet, or build step is required. Choose any of seven scenarios or play the 30-second simulated drive. Toggle Celsius/Fahrenheit.

| Scenario | Expected navigation indicator |
|---|---|
| Departure, 8°C | Visible |
| Cooling, 3°C | Visible with cold cue |
| Freezing, 0°C | Visible with cold cue |
| Stale sample | Hidden |
| Offline (cached data present) | Hidden |
| Reconnected, no new sample | Hidden |
| Recovered, 2°C | Restored with cold cue |

The adjacent diagnostics are for reviewers only and would not be present in a production driving interface.

## Test
```sh
node test.mjs
```
No package installation is required. The tests exercise the pure validation function and unit conversion.

## Suggested production architecture
1. Obtain a permitted current location from the navigation engine; do not request a second interaction from the driver.
2. Retrieve current outside-air temperature from a weather provider. Apple WeatherKit and Google Maps Platform Weather API are examples of available services; the consumer Maps apps' internal implementation is not assumed.
3. Validate connection, fetch success, weather observation timestamp (not just the HTTP response time), location relevance, valid numeric values and expected units. Fail closed when a required field is missing, unknown or stale. A new validated sample is required after reconnect.
4. Display a compact temperature indicator below the speed limit, with an optional subdued near-freezing cue. Never display a "safe road" status.
5. Revalidate whenever the location changes materially, the provider changes, the sample expires, or a network/request failure occurs. No stale cache should be shown; require a successful new request after reconnect. Avoid location or route logging unless necessary and consented to.

The mock gates (maximum sample age 10 minutes, maximum distance 5 km; cold cue at or below 3°C) are **prototype assumptions**, not validated specifications for production. Actual thresholds must be assessed against data semantics, geographic coverage, provider uncertainty, driving context, update cadence, privacy, and human-factors testing. An internet connection is necessary under the proposed design but does not alone establish weather-data availability or accuracy. No air temperature, including a value above freezing, guarantees ice-free roads.

## Project files
- `index.html`: single-file browser prototype, including deterministic scenarios and validation logic.
- `test.mjs`: standalone validation tests.
- `PRODUCT_BRIEF.md`: problem, scope, acceptance criteria and evaluation plan.
- `SUBMISSION_KIT.md`: feedback text, channels, and a small user-validation guide.

## Publishing to GitHub Pages
1. Sign into your personal GitHub account and create a repository (suggested: `driveaware`). Choose public only if you intend to share it openly.
2. Unzip the package and upload the files inside the `driveaware` folder (not the folder itself), or initialize and push a Git repository from that folder.
3. In GitHub, enable Pages from the main branch, root directory. Verify that `index.html` opens, the sequence advances, and temperature disappears in offline/stale states.
4. Replace the prototype link placeholder in the Google submission with your actual published URL. Review the Apple feedback instructions before sending.
5. Choose a license if you want others to reuse the code. No license is selected here; public viewing and permission to reuse are separate decisions.

The repository and Pages site have not been created or published on your behalf.

## References
- Federal Highway Administration, weather-related crashes, 2019–2023 average: https://ops.fhwa.dot.gov/weather/roadimpact.htm
- National Weather Service, winter driving: https://www.weather.gov/media/aly/Safety/WinterDrivingSafety.pdf
- Apple Maps current weather in regular map view: https://support.apple.com/guide/iphone/get-weather-info-iphbe0a968ca/ios
- Apple WeatherKit: https://developer.apple.com/weatherkit/
- Google Weather API: https://developers.google.com/maps/documentation/weather/current-conditions
- Google Maps product feedback: https://support.google.com/maps/answer/3094045
- Apple Maps product feedback: https://www.apple.com/feedback/maps-ios-ipados/
- Apple idea/feedback policy: https://www.apple.com/legal/intellectual-property/policies/ideas.html

### Test status at delivery
Pure validation: 12 tests pass. A lightweight simulated-DOM interaction smoke test also passes: `node test-ui.mjs`. Full visual browser QA could not run because a compatible local browser binary was unavailable. Please run the manual checks after opening the HTML in your browser. The accompanying video is an independently drawn concept animation, not a screen recording of the HTML.

The included PDF is a one-page shareable product brief. The included 30-second silent concept film (`DriveAware_Demo.mp4`) is generated by `render_demo.py` (Pillow, FFmpeg, and DejaVu Sans fonts; adjust font paths for other operating systems). The source package deliberately has no analytics, live data collection, API credentials, or branding of consumer Maps apps.
