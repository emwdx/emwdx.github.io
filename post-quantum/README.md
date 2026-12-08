# Sealed Note

Sealed Note is a single HTML page for encrypting a note before you send it by email. Write or paste formatted text, add inline images, and copy the encrypted block into a message. For larger notes, download the encrypted `.sealed` file and attach it. Encryption and decryption both happen in the browser.

## Run it

**Offline.** Open [sealed-note.html](sealed-note.html) in a current browser. The file bundles the interface, scripts, and word list. It needs no installation, account, or external libraries at runtime. Use a current Chrome release for the X-Wing recipient mode. [Chrome Web Crypto guide](https://developer.chrome.com/docs/modern-web-guidance/guides/security/client-side-encryption)

**With passkey storage.** Serve the same file from a dedicated HTTPS origin you trust. For local testing, run this from the directory containing the HTML, then open [localhost:8000/sealed-note.html](http://localhost:8000/sealed-note.html).

```sh
python3 -m http.server 8000 --bind 127.0.0.1
```

Passkey storage requires a browser and passkey provider that support WebAuthn PRF. Keep using the same URL origin and browser profile to find your saved keys. The downloaded HTML opened directly from disk supports portable key files. [WebAuthn PRF](https://developer.mozilla.org/en-US/docs/Web/API/Web_Authentication_API/WebAuthn_extensions#prf)

## Send a note with recipient keys

On a compatible HTTPS or localhost page, **Recipient key pair** is the default. The first primary action is **Set up passkey**. Pressing it opens the browser’s own passkey prompt and saves your private key for receiving replies. Use **Download my public key** to share your public key. You can also choose **Send without setting up my passkey** if you only need to send a note.

1. **Recipient:** Set up your passkey and send your public key file to the sender. For offline use, choose **Decrypt → Recipient key pair → Generate key pair** and save a passphrase-protected private key file.
2. **Sender:** Open the recipient’s public key under **Encrypt → Recipient key pair**. Compare the displayed fingerprint with the recipient over a trusted channel, then encrypt the note and send the encrypted text or file.
3. **Recipient:** Paste or open the encrypted message and select **Decrypt message**. If there’s one matching saved key, the page opens the passkey prompt when it needs to unlock it. If you have several saved keys, choose one under **Keys in this browser**. You can also open a portable private key file.

If you already have a secret in common, use **Passphrase** or **Shared key file**. The page can generate six random words for a passphrase. Share the passphrase or key file over a trusted channel separate from the encrypted message.

## Passkeys and recovery

Sealed Note stores encrypted private and shared key records in IndexedDB. A compatible passkey supplies a secret through WebAuthn PRF. Sealed Note derives a local encryption key from that secret, so you can protect your private key without choosing a password. Each passkey has its own secret. The recipient’s public key is what lets someone else encrypt a message to them. [WebAuthn PRF](https://developer.mozilla.org/en-US/docs/Web/API/Web_Authentication_API/WebAuthn_extensions#prf)

Use **Lock loaded key** to lock the key again. The browser profile holds the encrypted records. Clearing site data removes them, even if your passkey syncs.

Keep a passphrase-protected backup outside the browser. For a recipient key, use **Save protected private key**. For a shared key, use **Download protected backup**. Keep the backup’s passphrase separately.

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
- A hosted copy can change on the next visit. For offline use, verify the downloaded file against a checksum obtained through a separately trusted channel, then open that copy locally.
- This is a prototype. Automated checks covered cryptographic round trips, older messages, rejection of altered ciphertext and wrong keys, protected backups, and vault operations with a simulated passkey provider. End-to-end testing with a real browser and passkey provider is still pending.

### Release 5 SHA-256

```text
d8a91240082ee0d7df86c1519d1312334264ffda3204652db8d4fb060cc5b072
```

Run `shasum -a 256 sealed-note.html` from the directory containing the file. On PowerShell, use `Get-FileHash sealed-note.html -Algorithm SHA256`.

## Source notes

The HTML is the complete runnable app. Its Content Security Policy pins the inline script and stylesheet with hashes. If either block changes, update its hash in the HTML, then recompute the release checksum over the finished file.

The file embeds [Bootstrap CSS](https://getbootstrap.com/docs/5.3/about/license/) under the MIT license and the [EFF long word list](https://www.eff.org/files/2016/07/18/eff_large_wordlist.txt) under [CC BY 4.0](https://www.eff.org/copyright).
