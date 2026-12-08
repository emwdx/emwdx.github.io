# Sealed Note

Sealed Note is a browser vault for exchanging encrypted notes. Save someone's public key once, then choose them as a contact the next time you write. Write or paste formatted text, add inline images, and copy the encrypted block into an email. For larger notes, download the encrypted `.sealed` file and attach it. Encryption and decryption both happen in the browser.

## Run it

**Offline.** Open [sealed-note.html](sealed-note.html) in a current browser. The file bundles the interface, scripts, and word list. It needs no installation, account, or external libraries at runtime. Use a current Chrome release for the X-Wing recipient mode. [Chrome Web Crypto guide](https://developer.chrome.com/docs/modern-web-guidance/guides/security/client-side-encryption)

**With passkey storage.** Serve the same file from a dedicated HTTPS origin you trust. For local testing, run this from the directory containing the HTML, then open [localhost:8000/sealed-note.html](http://localhost:8000/sealed-note.html).

```sh
python3 -m http.server 8000 --bind 127.0.0.1
```

Passkey storage requires a browser and passkey provider that support WebAuthn PRF. Keep using the same URL origin and browser profile to find your saved keys. The downloaded HTML opened directly from disk supports portable key files. If **Set up passkey** is missing, look under **Encryption method**. The page identifies a local-file URL, missing browser support, or unavailable browser storage. [WebAuthn PRF](https://developer.mozilla.org/en-US/docs/Web/API/Web_Authentication_API/WebAuthn_extensions#prf)

### Publish the downloadable copy

For a directory URL such as `/post-quantum/`, place an exact copy of `sealed-note.html` at `/post-quantum/index.html` alongside [SHA256SUMS](SHA256SUMS). **Download this HTML file** points directly to that `index.html` and suggests the saved filename `sealed-note.html`. For a page served at an explicit HTML URL, the link downloads that file. If your browser opens the link instead, use **Save Link As** on the download link.

Serve the hosted page with this HTTP response header when your host or CDN supports it. `frame-ancestors` requires a response header. The single HTML file separately hides encryption and passkey controls when opened in an iframe and offers a link to the top-level page. For GitHub Pages, use a host or proxy that can set the header if you need browser-enforced framing protection. [MDN framing protection](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy/frame-ancestors)

```http
Content-Security-Policy: frame-ancestors 'none'
```

## A first note and reply

On a compatible HTTPS or localhost page, **Recipient key pair** is the default. Choose **Set up passkey** in **Write** or **My keys** to open the browser’s own passkey prompt and save your private key. Share your public key with anyone who will send you a note. **Send without setting up my passkey** lets you send a note before setting up your own key.

1. In **Contacts**, add the recipient’s name or email address, then paste their public key or open their public key file. Save the contact. Compare the displayed fingerprint with them over a trusted channel, then select **Mark fingerprint verified**.
2. In **Write**, choose them in **To**, encrypt your note, and send the encrypted text or file. **Use a public key once** is available for an exchange you don’t want to save.
3. On the other end, choose **Open**, paste or open the encrypted message, and select **Decrypt message**. If there’s one matching saved key, the app can open the passkey prompt to unlock it. With several saved keys, choose your private key under **Keys in this browser**. You can also open a portable private key file.
4. Choose **Write a reply**, then select the person in **To**. If they’re already in Contacts, their key is ready to use. If they’re new, choose **Add contact** and verify their fingerprint once.

If you already have a secret in common, use **Passphrase** or **Shared key file**. The page can generate six random words and displays them in a wrapping field. Share the passphrase or key file over a trusted channel separate from the encrypted message. Switching between **Write** and **Open** clears the typed passphrase. If you switch methods after encrypting, the last result remains available with a notice that it was produced with the earlier settings. Click **Encrypt message** again to apply the new method.

## Contacts and key changes

Search contacts by name or email. Entries keep the public key and the fingerprint you marked as verified. If someone sends you a replacement, add it on their existing contact. Compare both fingerprints, check the new one with them, and choose **Use verified replacement** to switch. Messages written while a replacement is awaiting review still use the current verified key.

On HTTPS or localhost, contacts are saved for that site in your browser profile. Contact names, email addresses, and public keys are stored locally in IndexedDB. A copy opened directly from disk keeps contacts for the current tab. A verified fingerprint records your comparison with a contact. To establish who wrote an incoming note, confirm the sender separately.

## Passkeys and recovery

Sealed Note stores encrypted private and shared key records in IndexedDB. A compatible passkey supplies a secret through WebAuthn PRF. Sealed Note derives a local encryption key from that secret, so you can protect your private key without choosing a password. Each passkey has its own secret. The recipient’s public key is what lets someone else encrypt a message to them. [WebAuthn PRF](https://developer.mozilla.org/en-US/docs/Web/API/Web_Authentication_API/WebAuthn_extensions#prf)

Use **My keys** to create, open, or lock your recipient and shared keys. For offline use, choose **My keys → Recipient key pairs → Generate key pair** and save a passphrase-protected private key file. The browser profile holds the encrypted records. Clearing site data removes them, even if your passkey syncs.

Keep a passphrase-protected backup outside the browser. For a recipient key, use **Save protected private key**. For a shared key, use **Download protected backup**. Keep the backup’s passphrase separately.

For a newly generated recipient key pair, **Download public key** becomes available once the private key is saved with a passkey or the protected private-key download starts. Check that the backup file arrived before sharing the public key.

## How the encryption works

| Mode | How it gets the message key |
| --- | --- |
| Recipient key pair | X-Wing combines ML-KEM-768 and X25519. HKDF-SHA-256 derives the message key from the resulting shared secret. |
| Passphrase | PBKDF2-HMAC-SHA-256 with 600,000 iterations derives the key. New messages normalize the passphrase to Unicode NFC. |
| Shared key file | HKDF-SHA-256 derives the message key from a randomly generated 256-bit shared key. |

All three modes encrypt the note using AES-256-GCM. Portable private and shared key backups use AES-256-GCM with a key derived from the file’s passphrase. Passkey storage uses the WebAuthn PRF result with HKDF-SHA-256 to derive its wrapping key. The page can also open earlier Sealed Note messages and key files, including standalone ML-KEM-768 messages in a compatible browser. [Chrome Web Crypto guide](https://developer.chrome.com/docs/modern-web-guidance/guides/security/client-side-encryption) · [WebAuthn PRF](https://www.w3.org/TR/webauthn-3/#prf-extension)

The page accepts PNG, JPEG, WebP, and GIF images up to 1 MiB each. The full formatted note, including encoded images, can be up to 2 MiB.

## Security and verification

- Email addresses, subject lines, and timestamps stay visible. Anyone with your public key can send you an encrypted note. Verify the sender separately when their identity matters.
- If someone obtains a usable private or shared key, they can decrypt previously captured messages that used that key as well as new messages sent with it. The app’s static keys provide no forward secrecy.
- A hosted copy can change on the next visit. The in-page checksum link is a convenience for verifying file integrity. To protect against a changed host, compare the downloaded file with a checksum obtained separately, such as one from a trusted release announcement or a known commit.
- The app clears retained JavaScript key buffers when replacing or locking a loaded key. This is best-effort memory cleanup. Native browser cryptographic objects and runtime copies are outside its control. A failed shared-key import while writing clears the loaded shared key so it can’t be reused by accident.
- This is a prototype. The independent review supplied for this update covered release 5. Release 8 regression tests cover the saved-contact reply flow, older messages, authentication and size limits, sanitizer rules, passphrase and key handling, and the simulated passkey vault. The live browser fetched the explicit download URL and showed the frame guard. Native passkey PRF and confirmation of a completed browser download are still pending.

### Release 8 SHA-256

```text
5f052abc6ac6ade6bd5ba23747bbb5e90d5a0993cfe422255a29f5ccf95a8a02
```

Run `shasum -a 256 -c SHA256SUMS` with both files in the same directory. To compare manually, use `shasum -a 256 sealed-note.html` or `Get-FileHash sealed-note.html -Algorithm SHA256` in PowerShell.

## Source notes

The HTML is the complete runnable app. Its Content Security Policy pins the inline script and stylesheet with hashes. If either block changes, update its hash in the HTML, then recompute SHA-256 over the finished file and update both the README and `SHA256SUMS`.

The file embeds [Bootstrap CSS](https://getbootstrap.com/docs/5.3/about/license/) under the MIT license and the [EFF long word list](https://www.eff.org/files/2016/07/18/eff_large_wordlist.txt) under [CC BY 4.0](https://www.eff.org/copyright).
