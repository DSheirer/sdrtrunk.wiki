# User Preferences
Open the User Preferences editor from **View > User Preferences**. Settings are grouped by category in the tree on the
left. Changes take effect right away unless a setting says that a restart is required.

<!-- TOC -->
* [Application](#application)
  * [General](#general)
  * [Appearance](#appearance)
* [Audio](#audio)
  * [Call Management](#call-management)
  * [MP3](#mp3)
  * [Playback / Tones](#playback--tones)
  * [Record](#record)
* [CPU](#cpu)
  * [Vector Calibration](#vector-calibration)
* [Decoder](#decoder)
  * [JMBE Audio Library](#jmbe-audio-library)
* [Display](#display)
  * [Channel Events](#channel-events)
  * [Talkgroup & Radio ID](#talkgroup--radio-id)
* [File Storage](#file-storage)
  * [Directories](#directories)
* [Source](#source)
  * [Tuners](#tuners)
<!-- TOC -->

## Application

### General

![Application - General](images/user_preferences_application.png "Application - General")

* **Enable Diagnostic Monitoring**: turns on application health monitoring. sdrtrunk watches for problems such as
  blocked processing threads and writes diagnostic details to the application log. These details help the developer
  find problems, so leave this on.
* **Channel Auto-Start Timeout**: when a playlist has auto-start channels, sdrtrunk counts down this many seconds
  before starting them, so that you can cancel the auto-start.

### Appearance

![Application - Appearance](images/user_preferences_appearance.png "Application - Appearance")

* **Theme**: the application theme: **Light**, **Dark**, **Nord**, **Dracula**, **Solarized Light**,
  **Solarized Dark**, **Material Deep Ocean** or **Arc Dark**.
* **Use Complementary Alias Colors**: for dark themes only. Alias colors that are hard to read on a dark background
  are replaced with a complementary color.
* **GUI Scale**: scales the size of all user interface components. Takes effect immediately. **Reset** returns to
  100%.

The spectral display and waterfall have their own color themes. See
[Primary Application - Display Settings Panel](Primary-Application#display-settings-panel).

## Audio

### Call Management
Settings for duplicate calls and patch group streaming.

![Audio - Call Management](images/user_preferences_audio_duplicate_calls.png "Audio - Call Management")

**Duplicate Call Detection.** When you monitor several sites or control channels of the same trunked system (for
example, a P25 network), the same call is often broadcast on every site that has a participating radio, so sdrtrunk
decodes it more than once. Duplicate call detection compares calls on channels that share the **same System name**
in their channel configuration. It flags all but one copy as duplicates.

* **Talkgroup**: detects duplicates by matching talkgroup or patch group values. This is the usual method.
* **Radio ID**: detects duplicates by matching the calling radio ID. Use with care: a radio dispatching to two
  talkgroups at the same time can cause one of those calls to be flagged as a duplicate.

**Duplicate Call Suppression.** What to suppress for calls flagged as duplicates:
* **Listening**: don't play duplicate audio.
* **Recording**: don't record duplicate audio.
* **Streaming**: don't stream duplicate audio.

**Patch Group Streaming.** How a patch group call is streamed:
* **Patch Group**: stream the call once, using the patch group identifier.
* **Individual Talkgroups**: stream the call once for each talkgroup or radio in the patch. This can send the same
  audio several times, so be careful which aliases you assign to each stream.

### MP3
Settings for converting audio to MP3, used for MP3 recordings and streaming.

![Audio - MP3](images/user_preferences_audio_mp3.png "Audio - MP3")

* **Normalize Audio Before Encoding**: evens out the audio volume before encoding.
* **(LAME) Encoder Setting**: the MP3 encoding mode and bit rate, for example *CBR - Constant Bit Rate 16 kbps*.
* **Input Audio Sample Rate**: the sample rate sent to the encoder. sdrtrunk produces audio at 8 kHz. Any other value
  is resampled first, which uses more CPU.

### Playback / Tones
The audio output device, and short tones inserted into playback.

![Audio - Playback/Tones](images/user_preferences_audio_output_tones.png "Audio - Playback/Tones")

* **Audio Playback Device**: the device used for playback, and whether it's used in mono or stereo. sdrtrunk uses
  the system default device, which is right for most computers. Click **Test** to play a test tone on the selected
  device.
* **Audio Playback Insert Tones**: short tones played to mark playback events:
  * **Start Tone**: before each call.
  * **Drop Tone - Do Not Monitor**: when a call is dropped because its alias is set to not listen.
  * For each tone, choose the **Frequency** and **Volume**, and click **Test** to hear it.

### Record

![Audio - Record](images/user_preferences_audio_record.png "Audio - Record")

* **Audio Recording Format**: **MP3** or **WAVE** for call audio recordings.
* **Baseband I/Q Recording Format**: the file format for tuner and channel baseband recordings: **sdrtrunk (.wav)**
  or **SDRSharp (.iq)**. Both can be played back as [recording tuners](Tuners#recording-tuners).

## CPU

### Vector Calibration
sdrtrunk can use your CPU's SIMD (Single Instruction, Multiple Data) instructions, through the Java Vector API, to
run several calculations at once. This can make some signal processing several times faster. SIMD support differs
between CPUs, and sometimes the plain (scalar) code is faster. So sdrtrunk benchmarks each implementation on your
computer and uses the fastest one.

![CPU - Vector Calibration](images/user_preferences_cpu_vector_calibration.png "CPU - Vector Calibration")

Calibration runs automatically the first time you start sdrtrunk, and again when a new release adds calibrations.

* **Enable SIMD Vector Operations**: uses SIMD when your CPU supports it. Calibration must have been run.
* **Don't Show Calibration Dialog When New Calibrations Are Available**: stops calibration from running
  automatically at startup.
* **Calibrations To Perform**: how many calibrations are waiting to run.
* **Calibrate**: runs the waiting calibrations.
* **Reset All Calibrations**: clears all calibration results so that they run again.

## Decoder

### JMBE Audio Library
P25, DMR, NXDN, TETRA, EDACS ProVoice and YSF digital voice needs the JMBE audio library to turn IMBE/AMBE/ACELP voice
frames into audio. The library isn't included in the sdrtrunk bundle, but sdrtrunk can download its source code and
build it for you.

![Decoder - JMBE Audio Library](images/user_preferences_jmbe.png "Decoder - JMBE Audio Library")

* **Current Version**: the version of the library in use.
* **File**: the library file in use.
* **Create Library**: downloads the JMBE source code and builds the library. Shown when no library is installed.
* **Check For Library Update**: checks for a newer JMBE version and offers to build it.
* **Select...**: selects a JMBE library file that you built yourself.
* **Reset**: clears the selected library.
* **Alert when decoder requires missing JMBE library**: warns you when you start a digital voice channel without the
  library.

## Display

### Channel Events

![Display - Channel Events](images/user_preferences_channel_events.png "Display - Channel Events")

* **Timestamp Format**: the timestamp format used in the Now Playing **Events** tab.

### Talkgroup & Radio ID
How talkgroups and radio IDs are displayed for each protocol.

![Display - Talkgroup & Radio ID](images/user_preferences_talkgroup_radio_format.png "Display - Talkgroup & Radio ID")

* **Display Format**:
  * **Decimal**: base 10.
  * **Hexadecimal**: base 16.
  * **Formatted**: the format normally used for that protocol's identifiers.
* **Fixed Width**: pads values with leading zeros so that every value has the same number of digits.

## File Storage

### Directories
Where sdrtrunk stores its files.

![File Storage - Directories](images/user_preferences_file_directories.png "File Storage - Directories")

* **Application Root**: the parent folder of all the other folders (default `SDRTrunk` in your home folder).
  Changing it moves the default location of every folder below, though each folder can still be set on its own.
* **Application Logs**: application log files.
* **Configuration**: configuration files.
* **Event Logs**: channel event and message logs.
* **JMBE Libraries**: where the JMBE library is built and looked for at startup.
* **Playlists**: playlist files.
* **Recordings**: call audio, tuner and channel baseband, bitstream and MBE recordings.
* **Screen Captures**: screenshots.
* **Streaming**: temporary files for calls waiting to be streamed.

Click **Change...** to choose another folder, or **Reset** to restore the default.

**File storage usage monitoring**: the maximum size thresholds (MB) used to monitor the **Event Logs** and
**Recordings** folders. Usage is shown in the [Resource Status Panel](Primary-Application#resource-status-panel).

## Source

### Tuners

![Source - Tuners](images/user_preferences_tuner_channelizer.png "Source - Tuners")

* **Channelizer Type**: how sdrtrunk extracts channels from a tuner's wideband samples. Restart sdrtrunk after
  changing it.
  * **Polyphase** (default): processes every channel in the tuner's bandwidth at once. More efficient when you're
    decoding 3 or more channels.
  * **Heterodyne**: processes each channel on demand. Can work better on computers with limited resources that
    decode only a few channels, but its filters are less sharp, so strong adjacent channels can bleed through.
* **SDRPlay RSPduo Selection Mode**: **Single Tuner 1**, **Single Tuner 2** or **Dual Tuner**. Restart sdrtrunk
  after changing it. See [Tuners - SDRplay RSPduo](Tuners#sdrplay-rspduo).
