# Aliases
Radio protocols identify talkgroups, radios and other entities with numbers. An **alias** gives one or more of these
identifiers a name, color and icon. More importantly, aliases control what sdrtrunk does with the matching calls:

* **Listen**: whether the call audio is played, and its **priority**.
* **Record**: whether the call audio is recorded.
* **Stream**: which streaming services the call audio is sent to.
* **Actions**: beep, play an audio clip or run a script when the alias is active.

You'll find aliases in the **Aliases** tab of the [Playlist Editor](Playlist-Editor).

<!-- TOC -->
* [Alias Lists](#alias-lists)
* [View By: Alias](#view-by-alias)
  * [Alias Table and Buttons](#alias-table-and-buttons)
  * [General Settings](#general-settings)
  * [Identifiers](#identifiers)
  * [Streaming](#streaming)
  * [Actions](#actions)
* [View By: Identifier](#view-by-identifier)
* [View By: Record](#view-by-record)
<!-- TOC -->

## Alias Lists
Aliases are organized into **alias lists**. Each channel configuration selects one alias list, and the channel uses
the aliases in that list for its calls and events. Usually you create one alias list per radio system and select it in
every channel configuration for that system (for example, each site of a trunked system).

When aliases don't seem to work, check first that the channel's **Alias List** matches the alias list that holds your
aliases.

## View By: Alias
This view lists the aliases in an alias list and edits the selected alias.

![View By Alias editor](images/view_by_alias_editor.png "View By: Alias")

### Alias Table and Buttons
* **Alias List**: the alias list to show.
* **New Alias List / Rename Alias List / Delete Alias List**: manage alias lists.
* **Search**: filters by alias name or group.
* **Auto-Update Talkgroups** and **Refresh Now**: shown when the alias list tracks a Radio Reference system (see
  [Radio Reference](Radio-Reference#system-view)). With **Auto-Update Talkgroups** on, sdrtrunk adds or updates
  talkgroup aliases when the system changes on Radio Reference. Set how often it checks in
  [Settings - Radio Reference](Settings#radio-reference). **Refresh Now** updates the alias list immediately.
* Table columns: **Alias**, **Group**, **Color**, **Icon**, **Listen** (shows the priority, or *Default*),
  **Record**, **Stream**, **Do Not Follow**, **IDs** (number of identifiers) and **Error** (configuration problems).
* **New**: creates an alias.
* **Clone**: copies the selected alias. Useful as a template.
* **Move To**: moves the selected alias(es) to another alias list.
* **Delete**: deletes the selected alias(es). Use Shift or Ctrl with the mouse to select several.

When you select several aliases, the **Multiple Alias Editor** replaces the alias editor. Set **Listen** and
**Priority**, **Record**, **Color**, **Icon** or **Do Not Follow**, and click the **Apply** button beside the setting
to apply it to all of the selected aliases. **Reset Color** clears their color.

### General Settings
* **Alias**: the alias name.
* **Group**: an optional group label, useful for searching and sorting.
* **Listen**: plays this alias's call audio when on. Turn it off to mute the alias.
* **Priority**: playback priority, from 1 (highest) to 99. When several calls are active, higher-priority calls play
  first and can interrupt lower-priority calls. Aliases without a priority use the default (lowest) priority.
* **Record**: records this alias's call audio.
* **Color**: the color used to show the alias name.
* **Icon**: an icon shown next to the alias. See [Icon Manager](Icon-Manager).
* **Do Not Follow**: trunked systems don't create a traffic channel for calls to this alias, so its calls aren't
  decoded at all. This saves tuner channels and processing for talkgroups you never want to hear. Turning it on also
  turns off listening, recording and streaming for the alias (you are asked to confirm).
* **Save / Reset**: save or discard your changes.

### Identifiers
Click **Add Identifier**, choose the protocol and identifier type, then enter the value. An alias can have any number of
identifiers. Select an identifier to edit it, or click **Delete Identifier** to remove it.

* **Talkgroup** and **Talkgroup Range**: a talkgroup or a range of talkgroups. Usually the *To* identifier of a call.
* **Talkgroup (Timeslot)** (DMR): a talkgroup on one timeslot only (**Slot 1 Only** or **Slot 2 Only**). A
  conventional DMR repeater can use the same talkgroup for different purposes on each timeslot, for example Fire Ops
  on talkgroup 2000 slot 1 and Fire Tac on talkgroup 2000 slot 2. An alias limited to the call's timeslot is used
  first, then an alias for any slot. Combine it with **Stream this Alias as Talkgroup** to stream each timeslot as
  its own talkgroup.
* **Radio ID** and **Radio ID Range**: one radio or a range of radios. Usually the *From* identifier of a call.
* **Fully Qualified Radio / Fully Qualified Talkgroup** (P25): a radio or talkgroup from another P25 system, written
  as `WACN.SYSTEM.ID`. Use these for roaming users that appear through an ISSI connection, so they aren't confused
  with local identifiers that have the same number.
* **User Status / Unit Status**: numeric status values sent by radios. The meaning of each value is set by the system
  operator. For example, if status 1 means *Need Assistance*, create an alias with a User Status of 1 and a Beep
  action.
* **Tone Sequence** (P25 Phase 2, DMR and dPMR AMBE audio): a sequence of tones, such as two-tone paging, Knox tones or DTMF
  digits. Each tone has a minimum duration in 20 ms units, and a tone must last at least that long to match. The
  alias matches when the tones appear in the call in that order. For example, a tone-out of 875 Hz followed by
  1250 Hz can trigger an action, as can a user dialing 555-1212.
* **LoJack Function and ID**: LoJack functions and identifiers from the LJ1200 decoder.
* **Site**: a site identifier.
* Protocol-specific identifiers: **Digital Coded Squelch (DCS)** codes, **ESN**, **Fleetsync**, **LTR-Net UID**,
  **MDC-1200**, **MPT-1327**, **Passport MIN**, and **NXDN Type-D** radio IDs, talkgroups and ranges, and
  **POCSAG** and **FLEX** pager capcodes and capcode ranges.
* **dPMR**: **Called Party** and **Called Party Range** (the *To* talkgroup or radio), and **Radio ID** and
  **Radio ID Range** (the *From* calling party), as decimal values from 0 to 16,777,215. Messages show each address
  as its decimal value followed by the dialled form, for example `1806845(1234567)`: use the decimal value.
* **EDACS** and **Motorola Type II**: choose the protocol in the **Talkgroup**, **Talkgroup Range** and **Radio ID**
  identifiers. Enter Motorola Type II talkgroups without the status bits, as Radio Reference lists them.
* **TETRA Radio ID** and **TETRA Talkgroup**: a TETRA identity written as **MCC** (country code), **MNC** (network code)
  and **SSI**. An MCC and MNC of zero match the SSI on any network.
* **YSF**: **Digital Group ID (DG-ID)** and **Digital Group ID (DG-ID) Range** (0 to 127), and **Callsign**. A
  callsign alias matches the station's callsign without regard to case, for example `W1AW` or `KD0WY/R`.

### Streaming
Choose the streams that receive this alias's call audio. Select a stream in the **Available** list and click **>** to
move it to **Selected**. Click **<** to remove it. Create streams in the [Streaming](Streaming) tab.

![Alias streaming section](images/alias_editor_streaming.png "Alias Streaming")

* **Stream this Alias as Talkgroup**: replaces the talkgroup value with this number when the call is streamed. Use it
  to keep calls apart when several conventional channels use the same talkgroup value (for example, talkgroup 1). See
  [How To: Broadcastify Calls - Talkgroup Collisions](How-To-Guides#how-to-broadcastify-calls---manage-talkgroup-collisions-across-conventional-channels).

### Actions
Actions run when the alias is active in a call or decoded event. Click **Add Action** and choose a type:

![Alias actions section](images/alias_editor_actions.png "Alias Actions")

* **Beep**: beeps the computer.
* **Audio Clip**: plays an audio file.
* **Script**: runs a script or program. You decide what it does.

Each action has an interval:
* **Once**: runs once, and not again until sdrtrunk restarts.
* **Once, Reset After Delay**: runs once, then can run again after the delay.
* **Until Dismissed**: repeats until you click **OK** in the dialog that appears.

Click **Test** to try the action.

## View By: Identifier
This view lists the identifiers of one type (for example, talkgroups) in an alias list, and shows which alias each
belongs to. Use it to find duplicate or missing identifiers.

![View By Identifier](images/view_by_alias_identifier.png "View By: Identifier")

* **Alias List**: the alias list to show.
* **Identifier Type**: the type of identifier to list.
* **View Alias**: opens the selected identifier's alias in the **View By: Alias** editor.

## View By: Record
A quick way to turn recording on or off for many aliases.

![View By Record](images/view_by_alias_record.png "View By: Record")

* **Alias List**: the alias list to show.
* **Search**: filters both lists by alias name or group.
* **Don't Record Audio** and **Record Audio**: select alias(es) and use the arrow buttons to move them between the
  lists. **>>** and **<<** move everything. Use Shift or Ctrl with the mouse to select several aliases.
