# Recover the fictional fair upload

Audience: a person practicing the fair desk. This local-only example sends and stores nothing. Start with `fair-checkin.html` in Edge and a new session; the example is not a production service. Authority: operate this fictional fixture only. Dependencies: a browser able to open local HTML. The demonstration revision is the checkout containing this file.

1. Enter **Example Guest** and select **Check in**. Expected: the page confirms the check-in and opens Ticket upload. If the confirmation is absent, stop and check the name; do not claim a saved check-in.
2. Select **Upload ticket**. Expected: the simulated failure states that check-in is saved. The initial success state is captured in `03-upload.png`; the failed state appears in `04-retry.png`.
3. Select **Retry upload**. Expected: **Ticket uploaded** appears and the check-in remains visible. The observed result is `05-success.png`. If the status does not appear, stop and preserve the message; report the fixture revision and steps to the example maintainer.
4. To reset the example, reload the page. Expected: the initial empty form returns. This clears the demonstration session; no customer data is involved.

Walkthrough: Support agent, December 20, 2026, local Windows, Playwright-driven Microsoft Edge 1280 × 800. Steps 1–3 were observed with the browser test; the reset step is documented but not yet independently tested. The example uses invented data, so the captured pixels contain no customer data to redact. The full screenshots and editable manifest accompany the rendered procedure. Independent reader rehearsal and production recovery remain unverified.
