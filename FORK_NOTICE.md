# Fork Notice & AGPL-3.0 Compliance (`Ralle1976/rustdesk`)

This repository is an independent public community fork of [`rustdesk/rustdesk`](https://github.com/rustdesk/rustdesk), maintained by `@Ralle1976`.

## Branch Layout

- `master`: Clean mirror of upstream `rustdesk/rustdesk` (`master`), used to prepare small, independent, DCO-signed upstream pull requests.
- `wartungsclient/main`: Integration branch for extensions designed to interoperate with [`Ralle1976/rustdesk-wartungszentrale`](https://github.com/Ralle1976/rustdesk-wartungszentrale) (e.g., fail-closed crypto checks, >4 GiB transfer safety, desktop viewport drop-target UX, and resilient mobile file transfer).

## License & Repository Separation

- **Client License (`AGPL-3.0`):** All source files, modifications, and GitHub Actions build workflows in this repository remain licensed under the GNU Affero General Public License v3.0 (`LICENCE`). Any distributed binary build from this fork carries full public source availability under AGPL-3.0.
- **Management Console Separation (`Apache-2.0`):** The self-hosted management console, PostgreSQL hash-chained audit ledger, Passkey/OIDC SSO, and native Windows 1-Click wrappers live separately in [`Ralle1976/rustdesk-wartungszentrale`](https://github.com/Ralle1976/rustdesk-wartungszentrale) under Apache-2.0 and communicate strictly via public protocol/CLI/URI contracts.

## Trademark & Branding Notice

"RustDesk" is a trademark of its respective owner. Builds produced from `wartungsclient/main` are independent community builds by `@Ralle1976` and are **not** official RustDesk releases and are not affiliated with or endorsed by RustDesk.

## Contributing

1. Every commit must include a Developer Certificate of Origin sign-off (`git commit -s`).
2. Keep upstream bugfix commits small, self-contained, and off `master`.
3. Never commit secrets, local workstation paths, private hostnames, or private infrastructure config.