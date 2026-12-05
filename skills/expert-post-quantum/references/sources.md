# Standards and provider sources

Check the currently published text and status. A final publication or standards-track RFC, an individual Internet-Draft, a vendor rollout, an account setting and a measured connection provide different kinds of evidence. Record the date, version, scope, and replacement or errata when material.

| Question | Primary sources |
| --- | --- |
| Standardized key establishment | [NIST FIPS 203, ML-KEM](https://csrc.nist.gov/pubs/fips/203/final). |
| Standardized signatures | [NIST FIPS 204, ML-DSA](https://csrc.nist.gov/pubs/fips/204/final) and [NIST FIPS 205, SLH-DSA](https://csrc.nist.gov/pubs/fips/205/final). Verify which integration the actual product uses. |
| Transition priorities and inventories | [NIST IR 8547](https://csrc.nist.gov/pubs/ir/8547/final) and [NCCoE Migration to Post-Quantum Cryptography](https://pages.nist.gov/nccoe-migration-post-quantum-cryptography/). Check the population and authority behind any date. Federal requirements do not automatically apply to private systems or every jurisdiction. |
| Hybrid TLS terminology and current protocol groups | [IETF RFC 9954](https://datatracker.ietf.org/doc/rfc9954/) and [IETF RFC 10024](https://datatracker.ietf.org/doc/rfc10024/). Check supported versions and exact group at both peers. For SSH, VPN and mail, use the actual protocol’s current source and the specific client and server documentation. |
| Cloudflare TLS hops | [Cloudflare post-quantum documentation](https://developers.cloudflare.com/ssl/post-quantum-cryptography/) and [Cloudflare to origin](https://developers.cloudflare.com/ssl/post-quantum-cryptography/pqc-to-origin/). Check the target product, current enablement semantics, certificate authentication, and the environment’s actual observations. |
| New claims about quantum resource estimates | Start with the research paper, then check [NIST’s PQC program](https://www.nist.gov/pqc) and relevant standards and provider notes. Separate a cryptanalysis result, resource estimate, hardware demonstration, and change in deployment guidance. |
