# EGM Retro Audit — rustdesk-client (Ralle1976/rustdesk) — 2026-12-11

**Typ:** Zero-Code Retro-Audit (Reverse Grill-Me + Google EGM, kontextunabhängig)
**Basis:** Fork `master` `c8fcee54` („1.5.5") · Upstream `rustdesk/rustdesk` master `8a941723`
**Modus:** Keine Code-Edits, kein master-Merge, keine Upstream-PRs/Tags, keine Secrets/absoluten Pfade.
Alle Befunde sind Primärquellen-belegt (GitHub-API: PR-Status/-Kommentare/-Checks, `git`-Metadaten, Zero-Leak-Grep über alle Fork-Diffs, Datei-Overlap-Analyse). Ein frischer kontextblinder Goldfish-Critic hat den Bericht gegrillt; Ergebnis und Triage in Abschnitt 11.

---

## 0. Verdikt

**GELB (AMBER), korrigierte Lesart: Delivery-Seite tiefrot, Code-Seite gelb (unverifiziert).**

| Dimension | Ampel | Befund |
|---|---|---|
| Code-Substanz der 4 Themes | 🟡 | Plausibel, aber **unabhängig unbestätigt**: Greptile-Confidence 4–5/5 ist die Selbstkonfidenz des Review-Tools, kein Qualitätsurteil über den Code; Testzähler sind Autor-Angaben; **2 PRs mit offenen P1-Findings** |
| Upstream-Acceptance | 🔴 | **0 von 4 Client-PRs gemerged — alle 4 am 2026-12-09 geschlossen** (Label `needs-evidence`); `hbb_common#653` offen, aber ohne jegliches CI-Signal |
| Fork-Hygiene (master) | 🟢 | 0 Fork-Commits auf master (reines Mirror), 11 Commits hinter Upstream |
| Fork-CI | 🔴 | **0 Workflow-Runs seit Fork-Erstellung** (GitHub Actions inaktiv) |
| Zero-Leak | 🟢 | Secret-/Pfad-Scan über alle 24 Fork-Diffs: keine Treffer |
| Doku/Roadmap | 🟡 | Roadmap-Note vom 2026-12-08 („5 clean PRs submitted") war veraltet — durch dieses Audit korrigiert |

**Ehrlicher Reifegrad: 30 % (unverändert).** Baseline: 30 % wurde am 2026-12-08 in `fleet_roadmap` gesetzt, vor den Closures. Kein Bump: kein verifiziertes End-User-Feature shipped, Upstream-Acceptance 0/4 (EGM-Regel „No Unverified Maturity Bump"). Keine Abwertung: Branches, Regression-Tests und Phase-1-Docs existieren und sind re-submission-fähig.

**Kern-Satz (durch Goldfish-Kritik präzisiert):** Die Gate-Blockade ist **primär prozessual** (PR-Template, fehlende `Fixes #`-Issue-Links, fehlende Real-Device-E2E-Evidence). Der Maintainer-Vorwurf „low quality" ist damit **nicht entkräftet, sondern partiell belegt**: 2 der 4 PRs tragen offene P1-Findings (blockierter Overwrite-Pfad, duplizierte Transfer-Fenster). Ein Re-Submit muss beides liefern: Template-Compliance **und** die Findings-Fixes.

---

## 1. Bestandsaufnahme & Fork-Diff

### 1.1 Fork vs. Upstream
- `master` ist ein **reines Upstream-Mirror** (0 Fork-Commits), **11 Commits behind** (`8a941723` Head; u. a. macOS-Multi-Display, Windows Portable-Service-Mappings, Wayland-Portal-Stream-Placement, `docs(agents)`: Runner-E2E-Regeln getrimmt + PR-Screenshots über einen privaten Gist-Mechanismus des Upstream-Workflows).
- **Datei-Overlap-Analyse (Primärquelle):** die 11 Upstream-Commits berühren 18 Dateien (`src/server/portable_service*`, `src/platform/windows*`, `src/keyboard.rs`, `src/clipboard.rs`, `libs/scrap/.../pipewire.rs`, u. a.) — **0 Dateien überlappen mit den 4 PR-Branch-Diffs**. Rebase-Risiko für die PR-Themes: niedrig (nur generische Merge-Base-Friktion).
- 24 Fork-Branches, **alle unmerged**. Die 4 PR-Head-Branches matchen SHA-exakt die PR-Heads (kein lokaler Drift):
  - `fix/fs-resume-no-truncate` → PR #17494 (`96c8e03`)
  - `fix/android-saf-resume-guard` → PR #17496 (`5fa08438`)
  - `feat/remote-viewport-drop-target` → PR #17497 (`a164e6af`)
  - `fix/file-transfer-4gib-offset-guard` → PR #17498 (`0650dc21`)

### 1.2 wartungsclient/main („Phase-1 CI")
- 3 Commits, **rein docs/infra** (+32 Zeilen): `.github/CODEOWNERS`, `FORK_NOTICE.md` (AGPL-3.0-Notice, Branding-Disclaimer, DCO-Regeln), `SECURITY.md` (Fork-Security-Reporting-Policy inkl. explizitem Zero-Leak-Gebot).
- **Niemals ausgeführt/verifiziert** (s. Fork-CI-Befund). „Phase-1 CI" ist als Milestone damit **unbelegt**.

### 1.3 Workflows (auf master vorhanden)
`ci.yml`, `flutter-ci.yml`, `flutter-build.yml`, `pr-evidence-check.yml` (der Evidence-Bot, dessen Reminder die Closures begleitete), `bridge.yml`, `fdroid.yml`, u. a. — 12 Workflows, auf dem Fork **nie gelaufen** (0 Runs, Actions-Default bei Forks: aus).

---

## 2. PR-Status-Matrix (Stand 2026-12-11)

| PR | Thema | Status | Greptile | Offene Findings / Gates |
|---|---|---|---|---|
| [rustdesk#17494](https://github.com/rustdesk/rustdesk/pull/17494) | fix(fs): Resume-Truncate-Schutz + Staging-Symlink-Hardening | **CLOSED** (unmerged) 2026-12-09 03:21 UTC, `needs-evidence` | 4/5 | P1: `OffsetBlk(0)` räumt `pending_resume_offset` nicht auf → Overwrite bleibt blockiert; P2: Test liest ohne Flush |
| [rustdesk#17496](https://github.com/rustdesk/rustdesk/pull/17496) | fix(android): SAF-Resume-Refusal vor Schreiben | **CLOSED** (unmerged) 03:20 UTC, `needs-evidence` | 4/5 | P2: versprochener Multi-File-Refusal-Test fehlt |
| [rustdesk#17497](https://github.com/rustdesk/rustdesk/pull/17497) | feat(flutter): Drop-Target öffnet File-Transfer | **CLOSED** (unmerged) 03:20 UTC, `needs-evidence` | 4/5 | P1: Drop dupliziert Transfer-Fenster (kein Reuse); P2: connToken/loginMethod nicht durchgereicht → Passwort-Reprompt |
| [rustdesk#17498](https://github.com/rustdesk/rustdesk/pull/17498) | fix(file-transfer): 4-GiB-`offset_blk`-Guard | **CLOSED** (unmerged) 03:18 UTC, `needs-evidence` | **5/5, keine Findings** | — |
| [hbb_common#653](https://github.com/rustdesk/hbb_common/pull/653) | fix(websocket): TLS-Fallback nur bei Cert-Errors | **OPEN**, `blocked`, Combined-Status `pending` mit **0 registrierten Checks** | — | Kein CI-Signal |

**Closure-Ursache (Primärquelle):** OWNER-Kommentar auf #17494 (2026-12-09 03:21 UTC): *„low quality and does not follow the PR template"* + `pr-evidence-check`-Bot-Reminder. Der Bot verlangt die Pflicht-Sektionen aus `.github/pull_request_template.md` (Type-Checkboxen, **`Fixes #<issue>`** für Bugfixes, What-and-why/Root-Cause, **E2E on real devices**, Screenshots, **AI cross-review mit Model-Output**, Regression surface, Checklist) gemäß Discussions [#17223](https://github.com/rustdesk/rustdesk/discussions/17223) (Feature-Approval) und [#17225](https://github.com/rustdesk/rustdesk/discussions/17225) (E2E auf echten Geräten; Unit-Tests + CI sind **kein** Ersatz).

**Strukturelle Extra-Gates (aus dem Template):**
1. Keiner der 3 Bugfix-PRs verlinkt ein Upstream-Issue (`Fixes #`) → Re-Submission braucht zuerst einen Duplikat-Check bestehender Upstream-Issues, dann Issue-Links oder neue Issues.
2. #17497 ist ein **Feature-PR** → braucht **vorheriges Maintainer-Approval** via Discussion #17223, sonst Schließung ohne Review.
3. ℹ️ Annahme: dass `hbb_common` eine vergleichbare Triage-Policy wie `rustdesk/rustdesk` hat, ist eine Cross-Repo-Extrapolation — in `hbb_common` nicht belegt; #653s Risiko ergibt sich primär aus dem fehlenden CI-Signal.

---

## 3. Elephant in the Room

1. **„5 clean PRs submitted" ist falsch.** Alle 4 Client-PRs wurden ~12 h nach Submission im Maintainer-Sweep geschlossen. Der Roadmap-Stand vom 2026-12-08 war zum Audit-Zeitpunkt driftend — in `fleet_roadmap` korrigiert.
2. **Die Fork-CI ist inert.** Der dokumentierte E2E-Test-Weg (push-getriggerte Workflows auf dem Fork, Runner-Accounts, Throwaway-Credentials) kann auf `Ralle1976/rustdesk` nicht greifen, solange GitHub Actions deaktiviert ist. Phase-1-CI-Milestone ist unbelegt; auch `pr-evidence-check` läuft fork-seitig nie.
3. **Re-Submission ohne Gate-Reparatur = absehbare zweite Schließung.** Die Closure war Muster-erkannt (alle 4 im selben 3-Minuten-Fenster, gleiche Begründung). Prozess-Fixes allein reichen aber nicht: die 2 P1-Findings sind echte Funktionslücken und müssen vor jedem Re-Submit gefixt sein.
4. **Test-Evidenz ist Single-Source.** Alle PR-Body-Testzähler (`cargo test` 29/29, 25/25, 22 passed) sind Autor-Angaben des Fork-Owners. Upstream verlangt explizit: kompilieren/Unit-Tests/CI ≠ Real-Device-Test.

---

## 4. Zero-Leak-Audit

- **Scan-Umfang:** alle 24 Fork-Branch-Diffs (`git diff origin/master...<branch>`) auf Secret-Muster (API-Keys, Tokens, Private-Keys, Bearer/Basic, `ghp_`/`github_pat_`/`sk-`…) und Pfad-Muster (`/home/<user>`, `C:\Users`, private Hostnamen/IPs).
- **Ergebnis:** keine Leaks. Benign-Treffer: E2E-Script erzeugt Throwaway-`RD_PASSWORD` per `openssl rand` + Env-Var (korrektes Preskript), UI-Strings „password", Rust-Typen `sign::SecretKey` (Runtime-Werte), Policy-Text in `SECURITY.md`.
- Arbeitsverzeichnis sauber; dieses Dokument enthält keine absoluten Pfade/Secrets.
- `SECURITY.md`/`FORK_NOTICE.md` auf `wartungsclient/main` kodifizieren die Zero-Leak-Regeln fork-seitig — positiv.

---

## 5. Verifikationsstand (Build/Tests/CI)

- **Dieser Audit-Node:** kein `cargo`/`rustc`/`flutter`/`dart` verfügbar (nur Node.js) → keine lokale Build-/Test-Reproduktion möglich. Im Zero-Code-Modus wurde nichts gebaut oder mutiert.
- **Fork-CI:** 0 Runs (Actions inaktiv) → **keine** unabhängige Test-Evidenz auf Fork-Seite.
- **Upstream-PR-CI:** für die 4 PRs war `mergeable_state: clean` dokumentiert — gültig nur gegen die alte Basis `c8fcee54`; **nach AT-2 (Sync) neu zu verifizieren**. `hbb_common#653`: Combined-Status `pending` mit 0 Checks — **CI hat nicht einmal gestartet**.

---

## 6. Offene Risiken (priorisiert)

| # | Risiko | Wahrsch. | Konsequenz | Gegenmaßnahme |
|---|---|---|---|---|
| R1 | Re-Submit ohne Template + `Fixes #` + Findings-Fixes + Real-Device-E2E | hoch | Sofort-Schließung im Sweep-Muster | AT-2 → AT-3 → AT-1 → AT-4 komplett vor Re-Submit |
| R2 | `hbb_common#653` ohne CI-Signal | hoch | Verfällt still oder fällt in einen Triage-Sweep | AT-5: CI-Anstoß + Test-Nachweis |
| R3 | Rebase-Friktion durch Upstream-Drift | **niedrig** (evidenzbasiert: 0 Datei-Overlap der 11 Upstream-Commits mit den 4 PR-Diffs) | Nur generische Merge-Base-Aktualisierung | AT-2: Sync + Rebase; `mergeable_state` danach neu prüfen |
| R4 | Fork-Actions inaktiv | mittel | AGENTS.md-E2E-Strategie inert; Phase-1-CI-Meilenstein unbelegt | AT-6 (owner-zustimmungspflichtig, s. u.) |
| R5 | Branch-Sprawl (24 unmerged Branches, 4 alte `fleet/*`-Branches auf origin) | niedrig | Fehlgriffe/Verwirrung bei künftigen Jobs; Provenienz-Verlust bei unreflektierter Löschung | AT-7 (mit Schutzregeln) |
| R6 | Doku-Drift Roadmap↔Realität | niedrig | Falsche Planungsbasis | AT-8 (hier erledigt; Sync-Fixpoint: `fleet_roadmap`) |

---

## 7. Acceptance-Test-Plan (priorisiert)

**Reihenfolge der Konvergenz-Welle: AT-2 → AT-3 → AT-1 → AT-4 → Re-Submission (neue PRs); AT-5/AT-6 parallel möglich. #17497 läuft parallel fork-only weiter, bis das Feature-Approval vorliegt (kein Blocker für die 3 Bugfix-PRs).**

| AT | Titel | Prüfkriterium (objektiv) | Prio |
|---|---|---|---|
| AT-1 | Template-Compliance + Issue-Verknüpfung | Duplikat-Check bestehender Upstream-Issues zuerst (Treffer → `Fixes #<bestehend>`); sonst 3 neue Issues mit Repro-Details; PR-Beschreibungen exakt nach `.github/pull_request_template.md`; **AI-cross-review-Output erst nach AT-3 neu erzeugen** (Output vor den Fixes referenziert nicht mehr existierenden Code — „template non-compliance"-Falle); Screenshots = „No UI impact" wo zutreffend; `pr-evidence-check`-Bot hinterlässt keinen Reminder mehr | P0 |
| AT-2 | Master-Sync + Regel-Refresh + Rebase | `master` fast-forward auf `8a941723`; Template/Discussions #17223/#17225 + getrimmte AGENTS.md-E2E-Regeln (Commit `3f009d16`) neu gelesen; 4 Branches rebased; `mergeable_state` gegen die neue Basis verifiziert. **Kein Force-Push auf die historischen PR-Head-Branches** — Rebase auf neuen Feature-Branches (neue PRs, s. AT-8-Entscheidung) | P0 |
| AT-3 | Greptile-Findings fixen | #17494: `OffsetBlk(0)` cleared `pending_resume_offset` + Test-Flush; #17496: echter Multi-File-Refusal-Test; #17497: Fenster-Reuse über `connect(..., isFileTransfer: true)` + connToken/loginMethod-Passthrough. Je 1 Regression-Test; Tests auf Host/Runner mit Toolchain (dieser Node hat keine) | P0 |
| AT-4 | Real-Device-E2E-Evidence — mit Akzeptanz-Risiko | Push-getriggerte Workflows (Throwaway-Branch, Throwaway-Creds, `RustDesk.toml`/`RustDesk2.toml` Direct-Server-Preskript): Resume-Truncate-Repro master vs. fix (#17494/#17498). **Grenzen explizit behandeln:** (a) Android-Emulator ≠ „real device" für SAF-Verhalten (#17496) → echte Android-Hardware oder Maintainer-Rückfrage; (b) OS-Drag-and-Drop (#17497) ist auf headless Runnern nicht automatisierbar → manueller Test auf realer Hardware + Screenshots/Video; (c) **im Re-Submit offen mit Maintainer klären**, ob Runner-Evidenz nach einer `needs-evidence`-Schließung akzeptiert wird (Fallback: echte Fleet-Hardware). Commit/Runner/Result in PR dokumentiert | P0 |
| AT-5 | hbb_common#653 CI + Evidence | Combined-Status ≠ `pending/0`; TLS-Fallback-Negativtest (Non-Cert-Failure fällt NICHT zurück) als Test-Nachweis; Template-Felder ergänzt | P1 |
| AT-6 | Fork-CI aktivieren + Phase-1 belegen — **Owner-Entscheid nötig** | ⚠️ Zustimmungspflichtig (Settings-Change): Aktivierung von Actions feuert Workflows auf **allen 24 Branches** und jedem Sync-Push; `ci.yml`/`flutter-ci.yml` brauchen ohne Fork-Secrets ggf. angepasste Trigger (z. B. `workflow_dispatch`/Branch-Filter statt `push:*`). Prüfkriterium: Actions aktiv; `ci.yml`/`flutter-ci.yml` auf `wartungsclient/main` grün; CODEOWNERS/FORK_NOTICE/SECURITY sichtbar | P1 |
| AT-7 | Branch-Hygiene — mit Schutzregeln | **PR-Head-Branches (`fix/fs-resume-no-truncate`, `fix/android-saf-resume-guard`, `feat/remote-viewport-drop-target`, `fix/file-transfer-4gib-offset-guard`) NICHT löschen**, solange der Re-Open-Pfad offen ist (geschlossener PR ohne Head-Branch ist auf GitHub nicht re-openierbar). `fleet/*`-Branches nur löschen nach Provenienz-Check (Job archiviert, Roadmap-Notiz vorhanden); Side-Branches (`dxgi-reuse-staging-texture`, `fix-texture-lifetime`, `fix-unzoomed-cursor-dpi`, `udp-seal`, `sciterjs`, `svt-av1`, `mobile-ime-refactor`, `e2e/*`, `fix/hardening-*`, `fix/macos-file-paste-*`, `fix/17462-*`, `fix-wayland-inhibit-*`) mit Status-Note versehen | P2 |
| AT-8 | Doku-Sync-Fixpoint + Re-Submit-Entscheidung | `fleet_roadmap` reflektiert den realen PR-Stand (hier umgesetzt). **Entscheidung (getroffen): Neue PRs statt Re-Open** — die geschlossenen PRs tragen den „low quality"-Stempel und veraltete Bot-/Review-Kontexte; neue PRs mit sauberem Template referenzieren die geschlossenen Threads. Re-Open nur auf ausdrücklichen Maintainer-Wunsch | P2 |

**Neue Upstream-Kommunikation (vor Re-Submit):** Duplikat-Check → Issues → (für #17497) Feature-Approval-Post in Discussion #17223. Tonale Empfehlung nach der Sweep-Schließung: im ersten Kommentar kurz kontextualisieren („previous attempt #1749x closed as needs-evidence; this one addresses template + findings + device evidence") und Maintainer-Präferenz erfragen.

---

## 8. Konvergenz-Welle (nächste Schritte)

1. **AT-2** Master-Sync + Rebase auf neue Feature-Branches (kleinster riskoarmer Schritt).
2. **AT-3** Findings fixen (2× P1 + 2× P2) mit Regression-Tests.
3. **AT-1** Duplikat-Check + Issues + PR-Bodies nach Template — AI-cross-review-Output **nach** den Fixes frisch erzeugen.
4. **AT-4** Real-Device-E2E-Evidence (mit den genannten Akzeptanz-Grenzen; Maintainer-Präferenz zu Runner-Evidenz im ersten Kommentar erfragen).
5. Re-Submission als **neue PRs** (AT-8-Entscheidung); **#17497 unabhängig davon** parallel fork-only weiterverfolgen, bis das Feature-Approval vorliegt.
6. Parallel: **AT-5** (hbb_common#653 CI) und **AT-6** (Fork-Actions, nach Owner-Freigabe).

## 9. Roadmap-Sync (umgesetzt in diesem Job)

- `fleet_roadmap(rustdesk-client)`: `egmRetroStatus=passed`, `egmRetroAuditAt=2026-12-11`, Reifegrad 30 % (ehrlich, unverändert — Begründung in §0), `phase=branch_ready`, `nextMilestone`/`blockers` auf die AT-Welle gesetzt.
- **Abgrenzung zur Selbstzertifizierung:** `passed` bezieht sich auf den Retro-Act selbst (Befundlage komplett, Elephants dokumentiert, AT-Plan und Konvergenz-Welle stehen) — NICHT auf die Produktreife; die bleibt über die AT-Welle und Mess-Evidenz gebunden.
- Audit-Artefakt: `docs/EGM_RETRO_AUDIT_2026_12_11.md` (Commit nur unter `docs/` auf `fleet/<jobId>`).

## 10. Methodik & Limitationen

- Kontextunabhängig: Befunde ausschließlich aus Primärquellen dieses Runs (GitHub-API-Reads, `git`-Metadaten, Grep-Scans, Datei-Overlap-Analyse); keine Übernahme von Vorwissen oder anderen Auditor-Outputs.
- Nicht durchgeführt (per Auftrag): Builds/Tests, Code-Edits, Upstream-Kommunikation, Settings-Änderungen (z. B. Fork-Actions-Aktivierung — bewusst nur als owner-zustimmungspflichtiger AT-6 dokumentiert).
- Die Greptile-/coderabbit-Findings sind als upstream-seitige Review-Signale zitiert; ihre technische Güte wurde hier nicht neu bewertet (das ist Teil von AT-3).
- Cross-Modell-Zweitmeinung (Minimax/Qwen) war auf dem Audit-Node nicht verfügbar (Provider-Registry ohne diese Provider); der EGM-Goldfish-Review lief daher als frischer kontextblinder Subagent derselben Modellfamilie — Befunde und Triage in Abschnitt 11.

## 11. Goldfish-Critic-Review (kontextblind, Triage)

Der frische Subagent las nur dieses Dokument und grillte es mit 4 Linsen. Triage des Auditor-Teams:

| # | Severity | Befund | Triage |
|---|---|---|---|
| 1 | BLOCKER | Kern-Satz blendet „low quality" aus dem OWNER-Zitat weg (Cherry-Picking) | **Übernommen** — §0-Kern-Satz präzisiert: Prozess dominiert, Quality-Vorwurf durch 2× P1 partiell belegt |
| 2 | BLOCKER | „Code-Substanz 🟢" = Evidenz-Kategorienfehler (Greptile-Confidence ≠ Qualitätsurteil; Tests unverifiziert) | **Übernommen** — Ampel auf 🟡 „plausibel, unabhängig unbestätigt"; Verdikt-Lesart „Delivery tiefrot / Code gelb" |
| 3 | MAJOR | AT-4 unterläuft das Real-Device-Gate (Emulator≠real device, headless DnD nicht automatisierbar, Maintainer-Akzeptanz ungeklärt) | **Übernommen** — AT-4 mit expliziten Grenzen + Fallback (echte Hardware, Maintainer-Rückfrage) |
| 4 | MAJOR | AT-6 ohne Consent-Markierung + Nebenwirkungen (24 Branches feuern, Secrets-Abhängigkeit) | **Übernommen** — AT-6 als owner-zustimmungspflichtig markiert, Trigger-Anpassung als Prüfkriterium |
| 5 | MAJOR | AT-7 Branch-Löschung ohne Schutzregeln (PR-Head-Branches = Re-Open-Pfad) | **Übernommen** — PR-Heads explizit ausgenommen, Provenienz-Check für `fleet/*` |
| 6 | MAJOR | Upstream-Issues ohne Duplikat-Check/Beziehungsstrategie | **Übernommen** — AT-1: Duplikat-Check zuerst, tonale Kontextualisierung empfohlen |
| 7 | MAJOR | Feature-Approval-Latenz blockiert die ganze Welle | **Übernommen** — #17497 parallel fork-only; Bugfix-PRs entkoppelt |
| 8 | MAJOR | R3 ohne Datei-Overlap-Evidenz | **Übernommen + widerlegt-verbessert:** Overlap-Analyse nachgezogen → **0 überlappende Dateien**, R3 auf niedrig mit Primärquelle |
| 9 | MAJOR | Veralteter AI-cross-review-Output als Template-Falle | **Übernommen** — AT-1: Cross-Review erst nach AT-3 neu erzeugen |
| 10 | MINOR | Spaltenkopf „W." unklar | **Übernommen** („Wahrsch.") |
| 11 | MINOR | Reifegrad-Baseline undokumentiert | **Übernommen** (Baseline 2026-12-08 ergänzt) |
| 12 | MINOR | `egmRetroStatus=passed` wirkt als Selbstzertifizierung | **Übernommen** (Abgrenzung in §9: Retro-Act ≠ Produktreife) |
| 13 | MINOR | „0/5 PRs" mischt Zustände | **Übernommen** („0 von 4 gemerged, 4 geschlossen; #653 offen ohne CI-Signal") |
| 14 | MINOR | „Secret-Gist"-Formulierung missverständlich | **Übernommen** („privater Gist-Mechanismus des Upstream-Workflows") |
| 15 | MINOR | hbb_common-Sweep-Gefahr = Cross-Repo-Extrapolation | **Übernommen** (als ℹ️ Annahme markiert) |
| 16 | MINOR | Re-Open vs. neuer PR unentschieden | **Übernommen** (Entscheidung: neue PRs, Begründung in AT-8) |

**Goldfish-Counter-Verdikt:** „GELB bleibt richtig — Delivery-Seite tiefrot, Code-Seite höchstens gelb; weder ROT (keine Leaks, keine Datenverluste, re-submission-fähig) noch GRÜN." — wird übernommen.
