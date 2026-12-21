# Recover the fictional fair upload

Audience: a person practicing the fair desk. This local-only example sends and stores nothing. Start with `fair-checkin.html` in Edge and a new session; the example is not a production service. Authority: operate this fictional fixture only. Dependencies: a browser able to open local HTML. The demonstration revision is the checkout containing this file.

1. Enter **Example Guest** and select **Check in**. The page confirms the check-in and opens Ticket upload. If **Enter a guest name.** appears and Ticket upload stays hidden, fill in Guest name and select **Check in** again. The empty submission is pictured in `06-blank-name.png`.
2. Select **Upload ticket**. Expected: the simulated failure states that check-in is saved. The initial success state is captured in `03-upload.png`; the failed state appears in `04-retry.png`.
3. Select **Retry upload**. Expected: **Ticket uploaded** appears and the check-in remains visible. The observed result is `05-success.png`. If the status does not appear, stop and preserve the message; report the fixture revision and steps to the example maintainer.
4. To reset the example, reload the page. Expected: the initial empty form returns. This clears the demonstration session; no customer data is involved.

The December 20, 2026 browser self-check on local Windows used Microsoft Edge at 1280 × 800. It observed the empty-name rejection, successful check-in after entering a name, the upload failure, retry and return to the empty form on reload. The full screenshots and editable manifest accompany the numbered procedure. Independent reader rehearsal and production recovery remain unverified.
