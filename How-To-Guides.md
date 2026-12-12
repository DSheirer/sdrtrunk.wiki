# How-To Guides
Step-by-step instructions for common tasks. In each guide, the numbered steps match the numbered callouts in the
screenshot.

<!-- TOC -->
* **Playlists & Channels**
  * [How To: Create a Copy of Your Playlist](#how-to-create-a-copy-of-your-playlist)
  * [How To: Set Up a Channel](#how-to-set-up-a-channel)
  * [How To: Set Up and Use NBFM Squelch](#how-to-set-up-and-use-nbfm-squelch)
  * [How To: Use Aliases with the NBFM Decoder](#how-to-use-aliases-with-the-nbfm-decoder)
* **Data Decoders**
  * [How To: Decode Pagers (POCSAG and FLEX)](#how-to-decode-pagers-pocsag-and-flex)
  * [How To: Decode Morse Code Station IDs (CWID)](#how-to-decode-morse-code-station-ids-cwid)
* **Aliases**
  * [How To: Set Up Aliases](#how-to-set-up-aliases)
  * [How To: Record Audio](#how-to-record-audio)
  * [How To: Block (Mute) Audio](#how-to-block-mute-audio)
* **Streaming**
  * [How To: Set Up an Audio Stream](#how-to-set-up-an-audio-stream)
  * [How To: Set Up Broadcastify Calls](#how-to-set-up-broadcastify-calls)
  * [How To: Set Up a Broadcastify Feed](#how-to-set-up-a-broadcastify-feed)
  * [How To: Set Up Rdio Scanner Streaming](#how-to-set-up-rdio-scanner-streaming)
  * [How To: Set Up Thinline Radio Streaming](#how-to-set-up-thinline-radio-streaming)
  * [How To: Set Up OpenMHz Streaming](#how-to-set-up-openmhz-streaming)
  * [How To: Assign Aliases to an Audio Stream](#how-to-assign-aliases-to-an-audio-stream)
  * [How To: Broadcastify Calls - Manage Talkgroup Collisions Across Conventional Channels](#how-to-broadcastify-calls---manage-talkgroup-collisions-across-conventional-channels)
* **Radio Reference**
  * [How To: Log In to Radio Reference](#how-to-log-in-to-radio-reference)
  * [How To: Search Radio Reference](#how-to-search-radio-reference)
  * [How To: Import Trunked Systems from Radio Reference](#how-to-import-trunked-systems-from-radio-reference)
  * [How To: Import Talkgroups from Radio Reference](#how-to-import-talkgroups-from-radio-reference)
  * [How To: Import Agency Channels from Radio Reference](#how-to-import-agency-channels-from-radio-reference)
* **Tuners & Audio**
  * [How To: Add an rtl_tcp Network Tuner](#how-to-add-an-rtl_tcp-network-tuner)
  * [How To: Record a Tuner and Play It Back](#how-to-record-a-tuner-and-play-it-back)
  * [How To: Install the JMBE Audio Library](#how-to-install-the-jmbe-audio-library)
<!-- TOC -->

---

## Playlists & Channels

### How To: Create a Copy of Your Playlist
Make a backup copy of your playlist before making big changes, or to experiment.

1. Click the **Playlists** tab.
2. Select the playlist you want to copy.
3. Click **Clone** and enter a name for the copy.
4. To use the copy, select it and click **Select**.

To keep a copy outside sdrtrunk, select the playlist and click **Export** to save it as a playlist file (`.xml`).
Database [backups](Settings#database) also include your playlists.

![How to create a playlist copy](images/how_to_create_playlist_copy.png "Create a Playlist Copy")

---

### How To: Set Up a Channel
You need at least one working, calibrated tuner, and the channel's frequency and protocol.

1. Click the **Channels** tab.
2. Click **New** and choose the decoder (protocol). The new channel is added to the table and selected.
3. Enter a **Name** (and optionally a **System** and **Site**).
4. In the **Source** section, enter the **Frequency** in MHz, for example `460.5`.
5. In the **Decoder** section, adjust the protocol settings if needed. See
   [Playlist Editor - Decoder Section](Playlist-Editor#decoder-section).
6. Click **Save**.
7. Click **Play** to start decoding. The channel appears in the main window's **Now Playing** tab.
8. Optional: choose an **Alias List** so that your aliases are applied to this channel's calls.

![How to set up a channel](images/how_to_setup_channel.png "Set Up a Channel")

---

### How To: Set Up and Use NBFM Squelch
The NBFM decoder uses a noise squelch. Over FM, a transmission "quiets" the noise, and an empty channel is full of
random noise. The squelch measures the noise in 10 ms windows and compares it to open and close thresholds.

1. In the Playlist Editor **Channels** tab, click **New** and choose **NBFM**.
2. Enter the **Frequency** and choose the **Channel Bandwidth** (12.5 or 25 kHz).
3. Click **Save**, then **Play**.
4. In the main window, select the channel in **Now Playing** and click the **Channel** tab below.

![NBFM noise squelch view](images/nbfm_noise_squelch_view.png "NBFM Noise Squelch")

The squelch view has these controls:
* **Noise open / close threshold** sliders.
* **Hysteresis open / close** sliders, in units of 10 ms.
* **Override**: turns off the squelch and passes all audio.
* **Reset**: restores the default slider values.

**How it works:**
* The **squelch opens** when the noise stays above the open threshold for longer than the open hysteresis.
* The **squelch closes** when the noise stays below the close threshold for longer than the close hysteresis.
* The display scales noise from 0 to 10, so that "signal present" reads high (close to 10) and "no signal" reads lower
  and fluctuates (about 2 to 6). The audio is buffered for longer than the hysteresis, so no audio is lost while the
  squelch decides to open.

**Adjusting:**
* Watch the noise level with and without a transmission.
* If the squelch doesn't open on real transmissions, lower the open threshold to between the no-signal peaks and the
  signal level. Set the close threshold to match.
* If the audio breaks up during transmissions, lower the close threshold to about the peaks of the no-signal noise.
* Make the open hysteresis long enough that noise bursts don't open the squelch, and the close hysteresis long enough
  that brief fades don't close it.

To pass audio only when a specific CTCSS tone or DCS code is present, set **Squelch Decoder Type** in the channel's
decoder settings. See [Playlist Editor - NBFM](Playlist-Editor#nbfm).

---

### How To: Use Aliases with the NBFM Decoder
NBFM calls have no talkgroup identifiers. To record, stream or prioritize them with aliases, have the channel attach a
fixed talkgroup to every call.

1. In the **Channels** tab, select (or create) your NBFM channel.
2. Choose an **Alias List**, or click **New Alias List** to create one.
3. In the **Decoder: NBFM** section, enter a **Talkgroup To Assign** (1 to 65,535). Click **Save**.
4. In the **Aliases** tab, select the same **Alias List** and click **New**.
5. Enter an **Alias** name. Click **Add Identifier**, choose **NBFM > Talkgroup**, and enter the same talkgroup value.
6. Set **Listen**, **Record**, **Streaming** and actions as you want, and click **Save**.
7. Start the NBFM channel with **Play**.

---

## Data Decoders
The pager and Morse code ID decoders are additional decoders. They run alongside an NBFM channel and decode the
channel's demodulated audio. Both work with any NBFM channel, and you can turn on both on the same channel.

### How To: Decode Pagers (POCSAG and FLEX)
The pager decoder decodes POCSAG (512, 1200 and 2400 baud) and FLEX (1600, 3200 and 6400) pages. It detects the
protocol, speed and polarity automatically, so it has no settings. It also decodes POCSAG pages sent as 1200/2200 Hz
audio tones over a voice channel.

1. In the Playlist Editor **Channels** tab, click **New** and choose **NBFM**.
2. Enter a **Name** and the pager channel's **Frequency**. Choose the **Channel Bandwidth** that matches the
   channel (many paging transmitters use 25 kHz).
3. Expand the **Additional Decoders** section and turn on **Pager (POCSAG/FLEX)**.
4. Optional: to avoid hearing the paging tones, enter a **Talkgroup To Assign** in the **Decoder: NBFM** section, and
   choose an **Alias List** (or click **New Alias List**). See
   [Optional: Mute the Paging Tones](#optional-mute-the-paging-tones) below.
5. Click **Save**, then **Play**.
6. In the main window, select the channel in **Now Playing**. Each page appears in the **Events** tab as a **Page**
   event. The capcode (pager address) is in the **To** column, and the page type and content are in the details,
   for example `POCSAG 1200 ALPHA: TEST PAGE`. Click the **Messages** tab to see every decoded message, including
   idle batches and frames.

**Notes:**
* The pager decoder resets when the NBFM squelch closes. If the squelch doesn't open on pages, or closes during a
  page, adjust it. See [How To: Set Up and Use NBFM Squelch](#how-to-set-up-and-use-nbfm-squelch).
* Content that isn't numeric or text (for example, encrypted pages) is shown as **BINARY** hexadecimal. A page with
  uncorrectable bit errors is marked **(ERRORS)**.
* To give a pager a name, create an alias with a **POCSAG > Capcode** or **FLEX > Capcode** identifier (or a capcode
  range). Its alias name is then shown with its pages.
* To keep a log of all pages, turn on **Decoded Messages** or **Call Events** in the channel's **Logging** section.

#### Optional: Mute the Paging Tones
NBFM plays every transmission it hears, including pager data, which is a loud buzz. To keep decoding pages without
hearing them, assign a talkgroup to the channel and mute that talkgroup with an alias set to **Do Not Monitor**:

1. In the **Channels** tab, select the pager channel.
2. Choose an **Alias List**, or click **New Alias List** to create one.
3. In the **Decoder: NBFM** section, enter a **Talkgroup To Assign**, for example `1000`. Click **Save**.
4. In the **Aliases** tab, choose the same **Alias List** and click **New**.
5. Enter an **Alias** name, for example `Pager Tones`.
6. Click **Add Identifier**, choose **NBFM > Talkgroup**, and enter the same talkgroup value (`1000`).
7. Turn off **Listen**. This sets the alias to **Do Not Monitor**, and the **Listen** column in the alias table shows
   **Mute**.
8. Click **Save**. Restart the channel (**Stop**, then **Play**) if it's already running.

The channel's calls are no longer played, but the pager decoder still decodes every page, and the calls still appear
in the **Events** tab. To also skip recording them, leave **Record** off for the alias.

---

### How To: Decode Morse Code Station IDs (CWID)
Many repeaters and remote base stations send their call sign in Morse code (CW) at regular intervals. The Morse code
ID decoder finds a keyed tone in the audio between 325 and 2000 Hz, measures its speed, and decodes the call sign.
It has no settings.

1. In the Playlist Editor **Channels** tab, select your NBFM channel, or click **New** and choose **NBFM**.
2. Enter a **Name** and the **Frequency** if this is a new channel.
3. Expand the **Additional Decoders** section and turn on **Morse Code ID (CW)**.
4. Optional: to avoid hearing the station ID, mute it with an alias set to **Do Not Monitor**. See below.
5. Click **Save**, then **Play**.
6. In the main window, select the channel in **Now Playing**. Each decoded ID appears in the **Events** tab as a
   **Station ID** event, with the call sign in the **From** column. Decoded IDs also appear in the **Messages** tab.

**Notes:**
* The decoder decodes a tone episode after the tone stops for 1 second, or when the squelch closes. The station ID
  appears shortly after the Morse code ends.
* The CW station ID can't be aliased.
* On a pager or tone-remote channel, turn on both **Pager (POCSAG/FLEX)** and **Morse Code ID (CW)** to decode the
  pages and the station's ID.

**Optional: mute the channel.** On a channel that carries only station IDs or data (for example, a paging channel),
follow [Optional: Mute the Paging Tones](#optional-mute-the-paging-tones): assign a **Talkgroup To Assign** to the
channel and create an alias for that **NBFM > Talkgroup** with **Listen** turned off (**Do Not Monitor**). The
station IDs are still decoded. Don't do this on a voice channel that you want to hear: the talkgroup mutes **all**
of the channel's audio, not only the Morse code.

---

## Aliases

### How To: Set Up Aliases
Create an alias list and an alias for a talkgroup. Select the same alias list in your channel configuration.

1. Click the **Aliases** tab.
2. Click the **View By: Alias** tab.
3. Choose an **Alias List**, or click **New Alias List**.
4. Click **New**. A new alias is created and opened in the editor.
5. Enter the **Alias** name.
6. Optional: enter a **Group**.
7. Click **Add Identifier**, choose the protocol and identifier type (for example **APCO-25 > Talkgroup**), and enter
   the value.
8. Click **Save**.

![How to set up an alias](images/how_to_setup_alias.png "Set Up an Alias")

**Tip:** for trunked systems listed on Radio Reference, import all of the talkgroups at once. See
[How To: Import Talkgroups from Radio Reference](#how-to-import-talkgroups-from-radio-reference).

---

### How To: Record Audio
Call audio is recorded per alias. The alias's alias list must be selected in the channel configuration. Recordings are
saved to the recordings folder (**File > Open Folder > Audio Recordings**, or the **Recordings** toolbar button) in MP3 or WAVE format (see
[Settings - Recording](Settings#recording)).

**Option 1: View By: Alias**
1. Click the **Aliases** tab.
2. Click the **View By: Alias** tab.
3. Choose the **Alias List**.
4. Select the alias.
5. Turn on **Record**.
6. Click **Save**.

![How to record audio, option 1](images/how_to_record_option_1.png "Record Audio - Option 1")

**Option 2: View By: Record** (good for many aliases at once)
1. Click the **Aliases** tab.
2. Click the **View By: Record** tab.
3. Choose the **Alias List**.
4. Select one or more aliases in **Don't Record Audio**.
5. Click **>** to move them to **Record Audio**.

![How to record audio, option 2](images/how_to_record_option_2.png "Record Audio - Option 2")

---

### How To: Block (Mute) Audio
1. Click the **Aliases** tab.
2. Click the **View By: Alias** tab.
3. Choose the **Alias List**.
4. Select the alias.
5. Turn off **Listen**.
6. Click **Save**.

![How to block audio](images/how_to_block_audio.png "Block Audio")

---

## Streaming
After you set up a stream, choose which aliases to send to it. See
[How To: Assign Aliases to an Audio Stream](#how-to-assign-aliases-to-an-audio-stream).
When a stream is enabled and saved, its status appears in the **Stream Status** column, and each call sent to it is
listed in the main window's [Streaming tab](Primary-Application#streaming).

### How To: Set Up an Audio Stream
For Icecast and Shoutcast servers.

1. Click the **Streaming** tab.
2. Click **New** and choose the server type, for example **Icecast 2 (v2.4+)**.
3. Enter a unique **Name**.
4. Enter the **Server** host name.
5. Enter the **Port**.
6. Enter the **Mount Point**.
7. Enter the **User Name**.
8. Enter the **Password**.
9. Turn on **Enabled**.
10. Click **Save**.

![How to set up an audio stream](images/how_to_setup_audio_stream.png "Set Up an Audio Stream")

---

### How To: Set Up Broadcastify Calls
1. Click the **Streaming** tab.
2. Click **New** and choose **Broadcastify Call**.
3. Enter a unique **Name**.
4. Enter your **API Key**.
5. Enter your **System ID**.
6. Turn on **Enabled**.
7. Click **Save**.

![How to set up Broadcastify Calls](images/how_to_setup_broadcastify_calls.png "Set Up Broadcastify Calls")

**Notes:**
* sdrtrunk will stream **any** alias you assign. Assign only talkgroups that belong to the system identified by the
  system ID.
* If you stream two sites of the same system to two Broadcastify Calls configurations, assign each alias to only
  **one** of them. Otherwise the same call is uploaded twice. Duplicate call suppression can also help; see
  [Settings - Call Management](Settings#call-management).
* Broadcastify can reject calls when your computer's clock is wrong. Keep your clock synchronized.

---

### How To: Set Up a Broadcastify Feed
First [log in to Radio Reference](#how-to-log-in-to-radio-reference), so that your feeds appear in the **New** menu.

1. Click the **Streaming** tab.
2. Click **New** and choose your Broadcastify feed. The server, mount point, password and **Feed ID** are filled in
   from your account.
3. Check the **Feed ID**.
4. Turn on **Enabled**.
5. Click **Save**.

![How to set up a Broadcastify feed](images/how_to_setup_broadcastify_feed.png "Set Up a Broadcastify Feed")

---

### How To: Set Up Rdio Scanner Streaming
1. Click the **Streaming** tab.
2. Click **New** and choose **Rdio Scanner**.
3. Enter a unique **Name**.
4. Enter your **API Key**.
5. Enter the **System ID**.
6. Enter your **RdioScanner URL** (host name, plus the port if it isn't 80 or 443).
7. Turn on **Enabled**.
8. Click **Save**.

![How to set up Rdio Scanner](images/how_to_setup_rdio_scanner.png "Set Up Rdio Scanner")

---

### How To: Set Up Thinline Radio Streaming
1. Click the **Streaming** tab.
2. Click **New** and choose **Thinline Radio**.
3. Enter a unique **Name**.
4. Enter your **API Key**.
5. Enter the **System ID**.
6. Enter your **Thinline Radio URL** (host name, plus the port if needed).
7. Turn on **Enabled**.
8. Click **Save**.

![How to set up Thinline Radio](images/how_to_setup_thinline_radio.png "Set Up Thinline Radio")

---

### How To: Set Up OpenMHz Streaming
For [OpenMHz](https://www.openmhz.com) or your own trunk-server.

1. Click the **Streaming** tab.
2. Click **New** and choose **OpenMHz**.
3. Enter a unique **Name**.
4. Enter your **API Key**.
5. Enter the **System Short Name**.
6. Check the **OpenMHz Upload Server (API)**. Change it only if you run your own trunk-server.
7. Turn on **Enabled**.
8. Click **Save**.

![How to set up OpenMHz](images/how_to_setup_openmhz.png "Set Up OpenMHz")

---

### How To: Assign Aliases to an Audio Stream
**Option 1: from the alias editor**
1. Click the **Aliases** tab.
2. Click the **View By: Alias** tab.
3. Choose the **Alias List**.
4. Select the alias.
5. Expand the **Streaming** section.
6. Select a stream in the **Available** list.
7. Click **>** to move it to **Selected**, then click **Save**.

![Assign aliases to a stream, option 1](images/how_to_assign_aliases_to_stream_option_1.png "Assign Aliases - Option 1")

**Option 2: from the streaming editor** (good for many aliases at once)
1. Click the **Streaming** tab.
2. Select the stream.
3. Click the **Aliases** tab below.
4. Select one or more aliases in the **Available** list.
5. Click **>** to move them to **Selected**.

![Assign aliases to a stream, option 2](images/how_to_assign_aliases_to_stream_option_2.png "Assign Aliases - Option 2")

---

### How To: Broadcastify Calls - Manage Talkgroup Collisions Across Conventional Channels
When you send several P25 conventional (repeater) channels to one Broadcastify Calls stream, and they all use the same
talkgroup (for example, talkgroup 1), the calls are indistinguishable. Give each channel its own streaming talkgroup:

| Channel | Original talkgroup | Stream as talkgroup |
|---|---|---|
| 123.456 MHz | 1 | 100 |
| 123.789 MHz | 1 | 200 |
| 123.543 MHz | 1 | 300 |

1. Create a channel configuration for each frequency.
2. Create a **separate alias list** for each channel (each with a unique name), and select it in that channel.
3. In each alias list, create an alias with a **Talkgroup** identifier for the original talkgroup (for example, 1).
4. Check that calls on each channel show the right alias in **Now Playing**.
5. In each alias's **Streaming** section, select the Broadcastify Calls stream.
6. In **Stream this Alias as Talkgroup**, enter that channel's streaming talkgroup (for example, 100).

The original talkgroup matches the alias for its own channel only, because each channel has its own alias list. When
the call is streamed, the talkgroup value is replaced with the **Stream this Alias as Talkgroup** value.

---

## Radio Reference
These guides need a [Radio Reference premium subscription](https://www.radioreference.com/premium/).

### How To: Log In to Radio Reference
Click the **Radio Reference** tab, then click **Login**:

![The Login button](images/how_to_radio_reference_login_button.png "Login Button")

1. Enter your Radio Reference **User Name**.
2. Enter your **Password**.
3. Check **Store Login Credentials** to log in automatically at startup. Uncheck it to remove stored credentials and
   be asked each time.
4. Click **Test Connection**. A green check mark means success.
5. Click **OK**. Your user name and subscription expiration date appear at the top of the tab.

![How to log in to Radio Reference](images/how_to_radio_reference_login.png "Radio Reference Login")

---

### How To: Search Radio Reference
1. Click the **Radio Reference** tab.
2. Choose a **Country**.
3. Choose a **State** (optional).
4. Choose a **County** (optional).
5. Click a result tab: **County/State Trunked Systems** or **County/State/National Agencies**.

![How to search Radio Reference](images/how_to_search_radio_reference.png "Search Radio Reference")

---

### How To: Import Trunked Systems from Radio Reference
First [search Radio Reference](#how-to-search-radio-reference) for your area.

1. Click **County Trunked Systems** or **State Trunked Systems**.
2. Choose a **System**.
3. Click the **System View** tab.
4. Select a **Site**.
5. Review the **Frequencies** and **Configurations** choices. The defaults are usually right.
6. Choose an **Alias List**, or click **New Alias List**.
7. Check **Go To Channel Editor** to open the new channel after it is created.
8. Click **Create Channel Configuration**. Then click **Play** in the channel editor to start decoding.

![How to import a trunked system](images/how_to_import_radio_reference_trunked_systems.png "Import a Trunked System")

---

### How To: Import Talkgroups from Radio Reference
1. Click **County Trunked Systems** or **State Trunked Systems**.
2. Choose a **System**.
3. Click the **Talkgroup View** tab.
4. Choose the **Import To Alias List**. Use the alias list that your channel configuration uses.
5. Click **Import All Talkgroups**.

![How to import talkgroups](images/how_to_import_radio_reference_talkgroups.png "Import Talkgroups")

---

### How To: Import Agency Channels from Radio Reference
1. Click **County Agencies**, **State Agencies** or **National Agencies**.
2. Select an agency.
3. Select a channel frequency.
4. Review the **System** label.
5. Review the **Site** label.
6. Review the **Name** label.
7. Check **View Channel Editor After Create** to open the new channel after it is created.
8. Click **Create**.

![How to import an agency channel](images/how_to_import_radio_reference_agencies.png "Import an Agency Channel")

---

## Tuners & Audio

### How To: Add an rtl_tcp Network Tuner
1. On the computer with the SDR, start rtl_tcp so that it accepts network connections, for example
   `rtl_tcp -a 0.0.0.0 -p 1234`.
2. In sdrtrunk's **Tuners** tab, click **Add Network Tuner**.
3. Choose **Type** `rtl-tcp`, and enter the **Host**, **Port** and an initial **Frequency (Hz)**.
4. Click **Add**.

![Add Network Tuner dialog](images/add_network_tuner_dialog.png "Add Network Tuner")

See [Tuners - Network Tuners](Tuners#network-tuners-rtl_tcp).

---

### How To: Record a Tuner and Play It Back
1. In the **Tuners** tab, select the tuner and set its frequency to cover the channels you want.
2. Click **Record**. The editor shows the recording file and its size. Click **Record** again to stop.
3. Click **Add Recording Tuner** and select the recording file. Enter the center frequency if sdrtrunk can't read it
   from the file name.
4. Start channels as usual. sdrtrunk uses the recording tuner for channels inside its frequency range.

See [Tuners - Recording Tuners](Tuners#recording-tuners).

---

### How To: Install the JMBE Audio Library
P25, DMR, NXDN, TETRA, EDACS ProVoice, YSF and dPMR voice need the JMBE library. TETRA needs JMBE 3.1.0 or later, and EDACS
ProVoice needs JMBE 3.0.0 or later.

1. Open **File > Settings...**.
2. Select the **Audio Codecs** page.
3. Click **Create Library** (if shown), and follow the prompts. sdrtrunk downloads the JMBE source code and builds the
   library.
4. Check that **Current version** and **File** show the new library. Restart any decoding channels.

See [Settings - Audio Codecs](Settings#audio-codecs).
