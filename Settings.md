# Settings
Open the Settings dialog from **File > Settings...**, the **Settings** toolbar button, or **Ctrl+,** (**Cmd+,** on
macOS). Pages are grouped on the left under **General**, **Radio**, **Audio**, **Data** and **Services**. Type in
**Search settings** to find a setting by name. Changes take effect right away unless a setting says that a restart is
required.

The playlist editor's Radio Reference and alias tools also open some of these pages directly.

<!-- TOC -->
* General
  * [General](#general)
  * [Appearance](#appearance)
  * [Performance](#performance)
* Radio
  * [Tuners](#tuners)
  * [Audio Codecs](#audio-codecs)
  * [Formats](#formats)
* Audio
  * [Playback & Tones](#playback--tones)
  * [Call Management](#call-management)
  * [Recording](#recording)
* Data
  * [Storage](#storage)
  * [Database](#database)
* Services
  * [Radio Reference](#radio-reference)
  * [Map](#map)
  * [Web Server](#web-server)
  * [Web Accounts](#web-accounts)
<!-- TOC -->

## General
**Diagnostics**
* **Enable diagnostic monitoring**: watches the application's health, for example processing threads that are blocked,
  and writes a diagnostic report to the application log when it finds a problem. These reports help the developer
  find problems, so leave this on.

**Channels**
* **Channel auto-start timeout**: when the playlist has auto-start channels, sdrtrunk counts down this many seconds at
  start-up before starting them, so that you can cancel the auto-start.

## Appearance
* **Theme**: the application theme: **Light**, **Dark**, **Nord**, **Dracula**, **Solarized Light**,
  **Solarized Dark**, **Material Deep Ocean** or **Arc Dark**.
* **Use complementary alias colors**: dark themes only. Alias colors that are hard to read on the dark background are
  replaced with a complementary color.
* **User interface scale**: scales the size of all user interface components. Takes effect immediately.

The spectral display and waterfall have their own color themes. See
[Primary Application - Display Settings Panel](Primary-Application#display-settings-panel).

## Performance
sdrtrunk can use your CPU's SIMD (Single Instruction, Multiple Data) instructions, through the Java Vector API, to
run several calculations at once. This can make some signal processing several times faster. SIMD support differs
between CPUs, and sometimes the plain (scalar) code is faster. So sdrtrunk measures each implementation on your
computer and uses the fastest one that produces the same output as the scalar code.

Calibration runs automatically the first time you start sdrtrunk, and again when a new release adds calibrations.

* **Enable SIMD vector operations**: uses SIMD when your CPU supports it. Calibration must have been run.
* **Calibrations to perform**: how many calibrations are waiting to run. Click **Calibrate** to run them. Stop all
  channels first, so that they don't compete for the CPU. Each calibration lasts a few seconds.
* **Reset All Calibrations**: clears all calibration results so that they run again.
* **Don't show the calibration dialog when new calibrations are available**: stops calibration from running
  automatically at start-up.
* **Calibration Results**: the implementation chosen for each operation and its speed relative to scalar. Vector
  implementations are named by their width in bits. **Other candidates** lists the other implementations that were
  measured, and any that were rejected because their output didn't match.

## Tuners
**Channelizer**
* **Channelizer type**: how sdrtrunk extracts channels from a tuner's wideband samples. Restart sdrtrunk after
  changing it.
  * **Polyphase** (default): processes all channels from the tuner at once. More efficient when you're decoding 3 or
    more channels.
  * **Heterodyne**: processes each channel on demand. Can work better on computers with limited resources that
    decode only a few channels, but its filters are less sharp, so strong adjacent channels can bleed through.
  * **Fast Convolution (Overlap-Save)**: processes all channels from one FFT per block and applies each decoder's own
    filter, which gives much deeper adjacent channel rejection. It uses less CPU than polyphase with several channels,
    but with a single channel at high tuner sample rates it can use more. Tuner sample rates that it can't use fall
    back to polyphase.

**Channels**
* **Measure channel signal level**: measures each channel's power once a second, in dBFS, for the **Signal** column
  in [Now Playing](Primary-Application#decoding-channels-table). It's measured after the channelizer and channel
  filters, so it's a relative level that can differ between channelizer types and channel bandwidths for the same
  signal. Adds a small amount of processing to every channel.

**SDRplay RSPduo**
* **RSPduo selection mode**: **Single Tuner 1**, **Single Tuner 2** or **Dual Tuner**. Restart sdrtrunk after
  changing it. See [Tuners - SDRplay RSPduo](Tuners#sdrplay-rspduo).

## Audio Codecs
P25, DMR, dPMR, NXDN, TETRA, EDACS ProVoice and YSF digital voice needs the JMBE audio library to turn
IMBE/AMBE/ACELP voice frames into audio. The library isn't included in the sdrtrunk bundle, but sdrtrunk can build it
for you. TETRA voice needs JMBE 3.1.0 or later, and EDACS ProVoice needs JMBE 3.0.0 or later.

* **Create Library**: downloads the JMBE creator from GitHub and uses it to build the library on your computer. Shown
  when no library is installed.
* **Check For Library Update**: checks for a newer JMBE version and offers to build it.
* **Current version** and **File**: the library in use.
* **Select...**: selects a JMBE library file that you built yourself. **Reset** clears it.
* **Alert when a decoder requires the missing JMBE library**: warns you when you start a digital voice channel without
  the library.

The launcher option `--jmbe=FILE` uses a library file for one run without changing this setting. See
[Launcher Options](Database-and-Web-Server#launcher-options).

## Formats
**Talkgroup & Radio ID**: how talkgroups and radio IDs are displayed for each protocol.
* **Display Format**: **Decimal** (base 10), **Hexadecimal** (base 16), or **Formatted**, the format normally used for
  that protocol's identifiers.
* **Fixed Width**: pads values with leading zeros to the full width of the protocol's value.

**Channel Events**
* **Timestamp format**: the timestamp format used in the Now Playing **Events** tab.

## Playback & Tones
**Output**
* **Audio playback device**: the device used for playback, and whether it's used in mono or stereo. sdrtrunk uses the
  system default device, which is right for most computers. Click **Test** to play a test tone on the selected device.

**Start Tone** and **Drop Tone**
* **Play a tone at the start of each call**.
* **Play a tone when a call is dropped**: plays when sdrtrunk stops playing a call because the call became Do Not
  Monitor or a duplicate.
* For each tone, choose the **Frequency and volume**, and click **Test** to hear it.

**Talkgroup Hold**
* **Release an idle hold after**: minutes without a call to a held talkgroup before the hold is released
  automatically. 0 never releases a hold automatically. See
  [Audio Playback Panel](Primary-Application#audio-playback-panel).

## Call Management
**Duplicate Call Detection.** When you monitor several sites or control channels of the same trunked system (for
example, a P25 network), the same call is often broadcast on every site that has a participating radio, so sdrtrunk
decodes it more than once. Duplicate call detection compares calls on channels that share the **same System name**
in their channel configuration, and flags all but one copy as duplicates.

* **By talkgroup**: detects duplicates by matching talkgroup or patch group values. This is the usual method.
* **By radio ID**: detects duplicates by matching the calling radio ID. Use with care: a radio dispatching to two
  talkgroups at the same time can cause one of those calls to be flagged as a duplicate.

**Duplicate Call Suppression.** When duplicate call audio is detected, suppress the audio during **Listening** and/or
**Streaming**. Duplicate calls are still recorded and listed on the [Calls tab](Primary-Application#calls), and are
deleted after the duplicate and Do Not Monitor retention time on the [Database](#database) page.

**Patch Groups.** **Stream a patch group call as**:
* **Patch Group**: stream the call once, using the patch group identifier.
* **Individual Talkgroups**: stream the call once for each talkgroup or radio in the patch. This can send the same
  audio several times, so be careful which aliases you assign to each stream.

## Recording
**Formats**
* **Audio recording format**: **MP3** or **WAVE** for call audio recordings.
* **Baseband I/Q recording format**: the file format for tuner and channel baseband recordings: **sdrtrunk (.wav)**
  or **SDRSharp (.iq)**. Both can be played back as [recording tuners](Tuners#recording-tuners).

**Call Recordings**
* **Record all calls**: records the audio of every call, so that it can be replayed from the
  [Calls tab](Primary-Application#calls). When off, only calls with an alias that has the **Record** option are
  recorded. Duplicate and Do Not Monitor calls are deleted after the retention time on the [Database](#database)
  page. Use the Database page's age-off rules to limit the disk space that recordings use.
* **Organize call recordings**: the folders that new call recordings are saved in, below the recordings folder:
  **No subfolders** (default), **Date**, **Date / System**, **System / Date**, **System / Site / Date**,
  **System / Channel / Date**, **System / Talkgroup or Radio / Date**, **System / Date / Talkgroup or Radio** or
  **Talkgroup or Radio / Date**. The date is the call start date. *Talkgroup or Radio* is the To talkgroup
  (`TG_1001`), patch group (`PATCH_500`) or radio of a private call (`RADIO_1234`), else the From radio, else the
  channel name. Folder names use identifier values, not alias names, so they don't change when your aliases change.
  Existing recordings stay where they are.
* **Add an hour folder below the date folder**.

A recording is written as a `.part` file while the call is in progress, and renamed when the call ends.

**MP3 Encoder**: used for MP3 recordings and for streaming.
* **LAME encoder setting**: the MP3 encoding mode and bit rate, for example *CBR - Constant Bit Rate 16 kbps*.
* **Input audio sample rate**: the sample rate sent to the encoder. sdrtrunk produces audio at 8 kHz. Any other value
  is resampled first, which uses more CPU.
* **Normalize audio before encoding**: evens out the audio volume before encoding.

## Storage
**Application Folders** and **Output Folders**: where sdrtrunk stores its files.

* **Application Root**: the parent folder of all the other folders (default `SDRTrunk` in your home folder). Folders
  that use their default location are inside the application root and move with it.
* **Application Logs**, **Configuration** and **Playlists** (the folder used to import and export playlist files).
* **Event Logs**: channel event and message logs.
* **Recordings**: call audio, tuner and channel baseband, bitstream and MBE recordings.
* **Screen Captures**: screenshots.
* **Streaming**: temporary files for calls waiting to be streamed.

Click **Change...** to choose another folder, or **Reset** to restore the default.

**Disk Usage Monitoring**: the maximum size thresholds, **Event logs (MB)** and **Recordings (MB)**, for the
[status bar](Primary-Application#status-bar) disk usage meters.

## Database
sdrtrunk stores your playlists, and a record of each call and decode event, in a database. See
[Database and Web Server](Database-and-Web-Server#database) for an overview.

**Database**
* **Database type**: **Built-in (H2)** (default), **MariaDB** or **PostgreSQL**. The built-in database
  needs no setup. For a database server, enter the **Host**, **Port**, **Database name** (PostgreSQL), **User**,
  **Password** and **Schema**, then click **Test Connection** and **Apply**. sdrtrunk creates the schema and tables
  automatically, so the user needs permission to create schemas and tables. The password is stored in plain text in
  the sdrtrunk settings.
* When you switch databases, sdrtrunk offers to **Transfer** your calls and events to the new database. Your
  playlists move to the new database either way. If the schema already has sdrtrunk tables, choose **Append** (keep
  them and add to them), **Clear** (start with an empty schema) or **Create Separate Schema**.
* **Reset** discards your edits and shows the database that is in use.

**Age-Off**: rules that remove old records automatically, a minute after start-up and then every 5 minutes. Calls in
progress are never removed. **Run Age-Off Now** applies the enabled rules immediately.
* **Delete duplicate and Do Not Monitor calls after**: deletes the call and its recording. A Do Not Monitor call is
  kept when an alias of the call has the **Record** option.
* **Remove calls older than**: removes the calls and their recording files.
* **Remove the oldest recordings when they exceed**: a size limit for the recordings listed in the call database.
  When it's enabled, the status bar recordings meter shows usage against this limit.
* **Remove decode events older than**: the events shown on the [Events tab](Primary-Application#events).
* **Remove streaming activity older than**: the rows on the [Streaming tab](Primary-Application#streaming). The calls
  and their recordings aren't affected.
* **Remove web audit log entries older than**: sign-ins, account changes and changes made through the web API.

**Backups**: a backup holds the calls, events and playlists in the database (not the recording files). A backup can be
restored into any database type.
* **Back up automatically** and **Backups to keep**: when there are more backups than the number to keep, the oldest
  are deleted after each backup.
* **Back Up Now**, **Restore Selected Backup...**, **Delete Selected Backup** and **Refresh**.
* Restoring replaces the calls, events and playlists in the database in use. The running channels stop and the
  playlist is reloaded from the backup. sdrtrunk first makes a *before restore* backup, so you can undo a restore by
  restoring that backup. Recording files aren't changed.

## Radio Reference
**Account**: **Log In...** stores your Radio Reference login, which is used automatically when sdrtrunk starts.
Logging in here also logs in the playlist editor's Radio Reference tab. **Forget Stored Login** removes it. Importing
requires a premium account.

**Alias Lists**
* **Check tracked systems for talkgroup changes**: how often alias lists that track a Radio Reference system check
  the system for changes. Alias lists with **Auto-Update** enabled add or update talkgroup aliases when the system
  changed. See [Radio Reference](Radio-Reference).

**Import Defaults**
* **Set imported encrypted talkgroups to muted**.
* **Go to the channel editor after creating a channel from a system site**.
* **Set channels created from Radio Reference to auto-start**.
* **Give each P25/NXDN conventional channel its own alias list**: P25, NXDN and YSF conventional channels nearly all use
  the same talkgroup (P25 1, NXDN 0, YSF DG-ID 0), so aliases can only tell the channels apart when each channel has
  its own alias list. When enabled, an agency frequency import creates an alias list named after the channel.
* **Warn when a P25/NXDN conventional talkgroup isn't the default**: the talkgroup on a digital conventional channel is
  decoded off the air, so an alias on any other talkgroup won't match.
* **Go to the channel editor after creating a channel from an agency frequency**: for **Nationwide**, **State** and
  **County** agencies.

## Map
**Tiles**
* **Tile server**: the map tile server and style. **Auto** follows the application theme; **Light** and **Dark**
  always use that style. Servers without a dark style are recolored for dark tiles.
* **API key**: some tile servers need a free API key. Click **Get a free key** for the link.

**Layers**
* **Show Radio Reference sites**: shows trunked radio system sites near your location. Requires a premium Radio
  Reference login and your location.

**Location**
* **My location**: set it with **Set Current** on the [Map tab](Primary-Application#map), or in the playlist editor's
  Radio Reference tab.

## Web Server
The web server lets browsers and scripts use sdrtrunk. See [Database and Web Server](Database-and-Web-Server#web-server).

**Server**
* **Enable the web server**.
* **Listen on**: **This computer only (127.0.0.1)** is the safe choice. To reach sdrtrunk from other computers, choose
  **All network interfaces (0.0.0.0)** or type an address, and turn on HTTPS or use a reverse proxy with HTTPS.
* **Port**: the web server port.
* **Sign out browsers after**: a browser session ends after this long without a request.

**HTTPS (TLS)**
* **Use HTTPS**: encrypts passwords, cookies and data, and lets browsers on other devices play live audio, which they
  only allow on secure pages. It needs a PKCS12 keystore (`.p12`) with the server certificate and private key.
* **Keystore file**: **Browse...** for your own keystore, or **Create Certificate...** to make a self-signed
  certificate for this computer's names and network addresses, valid for 825 days. Browsers warn about a self-signed
  certificate until the device trusts it: install the `.crt` file written beside the keystore on the device, or
  accept the warning. Browse to this computer's name ending in `.local`, which keeps working when its address
  changes.
* **Keystore password**: stored in plain text, like the database password. Use **Show** or **Copy** to get it.

**Reverse Proxy**
* **Trusted proxies**: the IP addresses or CIDR ranges of your reverse proxies, separated by commas, for example
  `127.0.0.1, 10.0.0.0/8`. sdrtrunk then uses the client address and protocol that the proxy reports
  (`X-Forwarded-For` and `X-Forwarded-Proto`). Leave it empty when browsers connect to sdrtrunk directly.

**Status**
* **Web server**: whether the server is running, and its address.
* **Initial admin password**: the first time the web server starts, sign in as `admin` with this one-time password
  and choose a new password. It is also written to the application log.

The launcher options `--web`, `--no-web`, `--web-bind` and `--web-port` override these settings until the next start.

## Web Accounts
Accounts for the web page and the web API. Accounts are stored in the database.

**Account Requests**
* **Let users request accounts**: shows *Request an account* on the web sign-in page. A requested account can't sign
  in until you approve it here or on the web Admin page.

**Accounts**: the accounts, their **Role**, **Status**, sessions and last sign-in. Select an account and use
**New Account...**, **Approve...**, **Change Name...**, **Change Role...**, **Disable**/**Enable**,
**Reset Password...**, **New API Token...**, **API Tokens...**, **Sign Out Everywhere...** or **Delete...**.
* A new account, or a reset password, gets a temporary password that must be changed at the next sign-in. It is shown
  only once.
* An API token acts as its account, with the permissions of the account's role. Scripts send it as the header
  `Authorization: Bearer <token>`. It is shown only once: sdrtrunk stores only its hash.
* Roles are described in [Database and Web Server - Roles](Database-and-Web-Server#roles).
