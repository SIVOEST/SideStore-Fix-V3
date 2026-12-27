# SideStore sign-in errors in LiveContainer

[**Guida in italiano**](README.it.md) · [**Download the project ZIP**](https://github.com/SIVOEST/SideStore-Fix-V3/archive/refs/heads/main.zip) · [Build the IPA](#build-the-ipa) · [Check the Anisette cache](#check-the-anisette-cache)

If SideStore shows **Failed to Sign In** during Apple ID login on iPhone, find your error below (`-20970`, `-29004` or `-22410`). **SideStore-Fix-V3** is an independent test build of LiveContainer 3.8.16 with SideStore 0.7.0. It combines [SideSign PR #15](https://github.com/SideStore/SideSign/pull/15) with an Anisette configuration check you can run without signing in to Apple.

**The public ZIP contains the build instructions, workflow and offline checker.** Run the workflow in a private GitHub repository to build the IPA, then sign it for your device.

**In italiano** · Se l'accesso a SideStore fallisce in LiveContainer, [trova il tuo errore e segui la guida per iPhone](README.it.md).

## Which error do you see?

| Code and message | What to check first |
| --- | --- |
| `-20970` · “Your account information was entered incorrectly.” | Check the Apple Account address for typos. [SideStore issue #1861](https://github.com/SideStore/SideStore/issues/1861) describes the same symptom. PR #15 targets this particular error. The message alone cannot establish the cause. |
| `-29004` · “This action could not be completed due to possible environment mismatch.” | If you already have V3, [compare the saved Anisette configuration](#check-the-anisette-cache) before changing any settings. A difference does not prove why sign-in failed. |
| `-22410` · “This action could not be completed. Try again.” | Record whether it appeared before or after a verification prompt. If it persists, [report the symptom](#report-a-problem) without posting account details. No specific fix for this code has been verified here. |

**Already signed in?** Keep your working configuration and [test manual refresh](#test-manual-refresh). You can skip the build and sign-in steps.

**What worked in one test.** On one iPhone running iOS 27.2, sign-in eventually succeeded after several changes. Manual refresh finished and LiveContainer reopened without a warning. The test did not isolate the effect of PR #15. All three messages can recur.

## Check the Anisette cache

1. Open SideStore inside LiveContainer. Look for **`+pr15v3`** at the bottom of the screen. LiveContainer's version alone cannot identify the embedded SideStore build. The `+test20970` and `+diag2` suffixes indicate older test builds. If you have the standard version, the following panel may be absent.
2. Open **Settings → User Customizations → Anisette Client Configuration**. The next screen is **Client Config**. Scroll to the top, above **Interactive / Raw JSON**.
3. In **Diagnosi V2**, tap **Verifica cache**. V3 keeps the Italian labels and the V2 panel name. The check compares up to nine saved fields with a fresh response from the selected HTTPS server. It makes no Apple sign-in attempt and saves no changes. On-Device Anisette suspends the remote check.

| Result | Meaning |
| --- | --- |
| `V2 · R0 C0 D0 E0 A0` | Saved fields match the server response. If sign-in still fails, the comparison has found nothing to replace. |
| `V2 · R0 C0 D1 E1 A0` | One field exists only on the device. It may be intentional. The counters do not identify it. |
| `INCOMPLETA`, `HTTP` or `VERIFICA DA RIPETERE` | There is no usable comparison. Check the selected server and connection before trying the check again. |

**D** counts all differences. **E** counts local-only fields and **A** counts differences matching the old cache merge. Both are included in D and can overlap. **R** and **C** simulate the old merge and count stale fields and hidden new values respectively.

**Save as Overrides** appears only when a valid response differs from the saved configuration. Confirming **Sostituisci** replaces the saved values and can discard local-only fields and unsaved edits. If you're unsure, choose **Annulla**. The check itself is enough to read the counters.

## Build the IPA

**Requirements** · A private GitHub repository with Actions enabled, access to the `xcode-27` runner with Xcode 27.2 at `/Applications/Xcode_27.2.app`, Homebrew and network access to the dependencies. Check runner availability and macOS minutes or charges before starting.

1. Open [SideStore-V3-PR15.yml](SideStore-V3-PR15.yml), review it and copy the raw file contents. The template sits at the root of this public repository, so the **Run workflow** button belongs in your own copy.
2. [Create a private repository](https://github.com/new?visibility=private) with a README or use one you control. On the default branch, choose **Add file → Create new file**. Enter the full path below, paste the YAML and select **Commit changes**. The workflow needs no personal credentials, signing files or pairing files.

   ```text
   .github/workflows/SideStore-V3-PR15.yml
   ```

3. Open **Actions → SideStore V3 PR15 → Run workflow**. On iPhone, look under **More** for **Actions**. Select the default branch and confirm. If you cannot see the button, check the file path, branch and Actions permissions. If the run stays queued, check the runner label.
4. Open the successful run's **Summary → Artifacts**. Tap the number under **Artifacts** and download **LiveContainer-SideStore-V3-PR15** within three days. Keep this archive private. It contains the IPA, a SHA-256 checksum, the revision list, two patches and a Swift test file.
5. On iPhone, tap the downloaded Actions ZIP in **Files** to extract `LiveContainer+SideStore-V3-PR15.ipa`. If you only see Markdown, YAML and Python files, you opened the project ZIP. Return to step 4.

### Optional offline check

Keep the original Actions ZIP intact. Save [verifica.py](verifica.py) beside it and run this command on a computer with Python 3.

```sh
python3 verifica.py LiveContainer-SideStore-V3-PR15.zip
```

Look for **OK · V3 PR15** and compare the IPA digest with your own trusted run summary. The script checks internal consistency, versions and markers. It cannot verify the publisher, the device signature or Apple sign-in. The workflow's Swift tests use simulated data.

Before making a private copy public, check the [Actions history and logs](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/managing-repository-settings/setting-repository-visibility) and [downloadable artifacts](https://docs.github.com/en/actions/how-tos/manage-workflow-runs/download-workflow-artifacts).

## Install on iPhone

Back up any existing LiveContainer data before replacing an installation. Follow the [LiveContainer + SideStore installation guide](https://livecontainer.github.io/docs/installation/lc_sidestore) with a signing tool that accepts a local IPA. Select the file you built in step 5. The guide's Stable and Nightly downloads are separate builds.

After installation, open the embedded SideStore and check for **`+pr15v3`**. Keep an existing working local tunnel. If you need one, look for **Export WireGuard Config** in SideStore and follow the [WireGuard setup](https://docs.sidestore.io/docs/installation/prerequisites) and [EMProxy instructions](https://docs.sidestore.io/docs/installation/install.html). Keep the VPN profile on your device. LocalDevVPN was [removed from the App Store](https://github.com/jkcoxson/LocalDevVPN/blob/main/README.md).

## Test manual refresh

1. With Wi-Fi and the working tunnel active, open **My Apps**, press and hold **LiveContainer**, then choose **Refresh** once. If asked to revoke a certificate, first check which other apps depend on it.
2. Reopen LiveContainer and check that SideStore opens. If JIT-less mode needs a certificate, see **Import Certificate from SideStore** in the [LiveContainer guide](https://livecontainer.github.io/docs/installation/lc_sidestore).
3. Compare the profile's expiration time before and after if available. The test device already showed **7 DAYS**, so the exact extension and automatic background refresh remain unverified.

## Report a problem

[Open an issue](https://github.com/SIVOEST/SideStore-Fix-V3/issues/new) with the app versions, build suffix, failing step, error code and whether a verification prompt appeared. **Copia esito** copies the diagnostic result. Share only the counters. Keep email addresses, passwords, codes, device IDs, profiles, certificates, pairing files, exported configurations, screenshots of sign-in and full logs private.

## Credits and revisions

| Component | Revision |
| --- | --- |
| [LiveContainer](https://github.com/LiveContainer/LiveContainer) | [8db9124](https://github.com/LiveContainer/LiveContainer/commit/8db91242de6e8aba139bbb97dcd897dc7ea6294b) |
| [Embedded SideStore](https://github.com/LiveContainer/SideStore) | [6c257ac](https://github.com/LiveContainer/SideStore/commit/6c257acf15ef95a47759aaf4ff73819d5305d03a) |
| [SideSign](https://github.com/SideStore/SideSign) | [752d1ef](https://github.com/SideStore/SideSign/commit/752d1ef602aa792a432ffa1e71646dc1ecf7363c) → [963bb45](https://github.com/SideStore/SideSign/pull/15/commits/963bb456041407535948aed989185cce8c129073) |
| [dylibify](https://github.com/LiveContainer/dylibify) | [1.0](https://github.com/LiveContainer/dylibify/releases/tag/1.0) |

SideStore build **0.7.0-20261206.542+pr15v3** includes [yololippy's SideSign PR #15](https://github.com/SideStore/SideSign/pull/15). The workflow checks the main revisions. Other build dependencies can change, so binary output may vary. This project is independent of the official SideStore and LiveContainer releases.

The selected revisions of [LiveContainer](https://github.com/LiveContainer/LiveContainer/blob/8db91242de6e8aba139bbb97dcd897dc7ea6294b/LICENSE) and the [SideStore fork](https://github.com/LiveContainer/SideStore/blob/6c257acf15ef95a47759aaf4ff73819d5305d03a/LICENSE) include the GNU AGPL v3. The [SideSign README](https://github.com/SideStore/SideSign/blob/963bb456041407535948aed989185cce8c129073/README.md#license) lists GNU GPL v3. Check all component licenses, notices and corresponding source before redistributing any build.
