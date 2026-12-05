# Route evidence and migration checks

## Inventory one route

Record the service and owner, asset or data class, secrecy or verification lifetime, public exposure, every encryption or verification leg, protocol and implementation version, and the peer or provider that could change it. For each protection, record the algorithm or exact unknown, the security property, the evidence, and the next decision.

| Evidence | Claim it supports |
| --- | --- |
| Standard, vendor support statement or release notes | The algorithm or feature is defined or supported in a stated release, product, plan or endpoint class. |
| Provider setting, client option, or config readback | This option is configured on the named component. Verify the current meaning, including legacy settings and defaults. |
| Supported diagnostics or attributable logs | A named client and peer completed an authenticated session using the observed group and protocol. Record time and intended hostname or peer separately from any proxy. An offered group or failed handshake only describes the attempt. |
| Compatibility, actual verification or restore test | The tested client group, signer/verifier chain, backup restore or workflow works under the stated build and configuration. |

## Choose the right seam

- **TLS, tunnels and proxies.** Record visitor-to-edge and edge-to-origin separately. Include tunnels or later hops that handle the data. Separate key agreement from server or client certificate authentication. Compare a representative current client against an affected legacy client or network using approved diagnostics.
- **SSH, VPN and mail.** Identify the client and peer, actual protocol or provider, and the distinct authentication and key establishment settings. For mail, separate each transport leg, mailbox storage and message-level encryption or signatures. Keep mail routing, identity and availability checks in scope before changing a transport setting.
- **Backups and stored data.** Identify bulk encryption, key wrapping or delivery, duration, version retention, recovery authority and independently evidenced restoration. Historic archives and long-lived sensitive data can have different priorities from new short-lived transfers.
- **Signing and PKI.** Trace issuance or signing, distribution, trust store, verification and replacement across all required consumers. Cover long-lived credentials, software update roots, recovery images or build signatures when the product relies on them. Identify when old artifacts must still verify.

## Move a bounded slice

1. Rank confidentiality risks using data lifetime, present exposure and time to upgrade. Separately rank signature and identity dependencies using lifetime, replacement effort and the impact of losing trust. Capture ordinary patching and account protection alongside migration where they are actual prerequisites.
2. Verify a supported configuration for both ends, any middleboxes and necessary clients. Test in a fixture, preview or limited authorized canary. Compare normal behavior, known legacy clients, connection failures, performance where it matters, and an independently usable recovery route.
3. Define what shuts the rollout down. Typical decision evidence includes a required client failure, unexpected fallback, missing observation of a sensitive hop, or a recovery route that cannot be demonstrated for the change. Restore the approved last good state and record what cleared.
4. Report a scoped result with date, endpoint and versions, exact protocol group or verification operation, expected and observed result, what remains unknown, and the next owner. Claims of conformance or validation need evidence for the required implementation and scope.
