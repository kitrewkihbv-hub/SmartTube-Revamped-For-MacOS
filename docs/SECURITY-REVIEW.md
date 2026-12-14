# Security review notes

This is a source-code review record, **not a security certification or penetration test**. Passing a build, startup smoke test, or pattern scanner does not establish that an app is safe against every attack.

## Implemented hardening

- Active-session tokens and saved accounts on macOS use Keychain instead of the older Base64 JSON vault.
- Legacy vault entries are copied and read back before the legacy file is removed. If migration fails, the old file remains for retry. New credentials are not written back to plaintext.
- Authentication-category log messages and nonfatal errors are suppressed to avoid forwarding request details to local logs or Crashlytics.
- Reviewed explicit authentication logs no longer include activation codes, account names, account response bodies, or token-info responses.
- The HLS proxy filters manually supplied cookies by destination domain, path, secure transport, and expiration. Its request log no longer prints signed media URLs.
- The OAuthLogin cookie-exchange redirect is restricted to HTTPS on accounts.google.com.
- Sign-out removes the active account from the saved-account picker and schedules deletion of Google/YouTube cookies in the app's HTTP and WebKit cookie stores. Other deliberately saved accounts remain unless removed separately.
- Ignore rules and a CI scanner guard against known credential formats and sensitive filenames. Scanner diagnostics do not print matched credential values.

These are implemented changes, not a claim that all flows have received live runtime testing. Review commits and their build results before selecting a release.

## Open finding: Firebase configuration in Git history

A full reachable-history scan identified a historical file at:

`SmartTubeApp/Smart Tube/GoogleService-Info.plist`

The current tracked tree does not contain that file. The historical plist inspected contains Firebase application configuration, including an API key and project identifiers. It does not contain fields for a user access token, refresh token, password, or private key. This finding does not establish that all history is free of other sensitive information.

Firebase client configuration is normally distributed with client apps. Its API key is not equivalent to a Google account password or service-account private key. Nevertheless, the Firebase project owner should review API-key restrictions, Firebase Security Rules, enabled APIs, usage, and abuse protections. Rotate or restrict configuration as appropriate to that project's exposure. Do not paste actual configuration values into issues or logs.

**Reviewed classification:** the scanner permits only the historical filename finding
for the exact SHA-256 fingerprint
`fb7249e7b7ce1fb577d128c49234d4476fc038a2027f17ddbf8e5709844c2545`.
The inspected blob contains only the 12 standard Firebase client configuration fields
listed above, not server credentials. The Mac packaging script does not copy this
historical file into the app. This exception does not validate Firebase Security
Rules or API restrictions, which remain the project owner's responsibility.

The exception applies only to this historical path and exact content. Current
Firebase config files, changed historical blobs, and credential-pattern matches
remain blocked. The scanner prints a reviewed-finding notice rather than silently
ignoring it. No history was rewritten; old copies remain publicly reachable.

The earlier local history check used a shallow checkout and missed this finding. Fetching full history reproduced the CI failure. Future history verification must use a full checkout, as the security workflow does.

## Remaining limitations and review work

- Real Keychain permission prompts, denied-access recovery, and ad-hoc signature changes need device testing. Some storage APIs currently do not surface persistence failures to the UI.
- Removing a legacy vault file cannot erase old backups or filesystem snapshots. Keychain protects stored credentials, not tokens already retrieved into app memory.
- Sign-out is local cleanup, not server-side OAuth revocation. It does not invalidate a token copied by another party. In-flight authentication/cookie requests and account-switch ordering require further race-condition testing.
- Browser cookies are separate from the migrated token vault and may persist in WebKit/HTTP cookie storage while signed in.
- The cookie hardening needs playback regression tests and further redirect-chain review. It is not a comprehensive audit of every network request.
- Authentication logging is suppressed, but other diagnostics, third-party SDK behavior, and historical logs/releases still require review. Previously uploaded telemetry cannot be recalled by changing source code.
- Direct-download builds are ad-hoc signed, not Developer ID notarized. Public source does not independently prove that a downloaded binary matches it.
- The macOS release workflow now runs a full-history credential check directly before publication. Build artifacts can still be uploaded for testing, but release updates are blocked when that check fails. Older published assets were not protected by this gate, and a passing pattern scan is not a security certification.
- A credential-pattern scan cannot find every secret, prove absence of malicious behavior, or assess Firebase server-side permissions.

## Safer testing and reporting

Until comfortable with the remaining risks, use the app signed out or with a separate low-risk account. Enter Google passwords only on Google's genuine sign-in site. If compromise is suspected, review and revoke access through Google Account security settings; local sign-out alone is insufficient.

Do not share passwords, access/refresh tokens, cookie exports, activation codes, private keys, or unredacted authentication logs. Report a suspected exposure privately to the repository owner rather than opening a public issue containing credentials.
