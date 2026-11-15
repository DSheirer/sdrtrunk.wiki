# How-To Guides
Step-by-step instructions for common tasks. In each guide, the numbered steps match the numbered callouts in the
screenshot.

<!-- TOC -->
* **Playlists & Channels**
  * [How To: Create a Copy of Your Playlist](#how-to-create-a-copy-of-your-playlist)
  * [How To: Set Up a Channel](#how-to-set-up-a-channel)
  * [How To: Set Up and Use NBFM Squelch](#how-to-set-up-and-use-nbfm-squelch)
  * [How To: Use Aliases with the NBFM Decoder](#how-to-use-aliases-with-the-nbfm-decoder)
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
3. Click **Clone** and enter a file name for the copy.
4. To use the copy, select it and click **Select**.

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
saved to the recordings folder (**View > Audio Recordings**) in MP3 or WAVE format (see
[User Preferences - Record](User-Preferences#record)).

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
When a stream is enabled and saved, its status appears in the **Stream Status** column and in the main window's
[Streaming Status Panel](Primary-Application#streaming-status-panel).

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
  [User Preferences - Call Management](User-Preferences#call-management).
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
P25, DMR and NXDN voice need the JMBE library.

1. Open **View > User Preferences**.
2. Select **Decoder > JMBE Audio Library**.
3. Click **Create Library** (if shown), and follow the prompts. sdrtrunk downloads the JMBE source code and builds the
   library.
4. Check that **Current Version** and **File** show the new library. Restart any decoding channels.

See [User Preferences - JMBE Audio Library](User-Preferences#jmbe-audio-library).
