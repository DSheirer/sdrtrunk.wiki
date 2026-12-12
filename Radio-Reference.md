# Radio Reference
The **Radio Reference** tab of the [Playlist Editor](Playlist-Editor) connects sdrtrunk to the
[RadioReference.com](https://www.radioreference.com) database of radio systems. You can import trunked systems,
sites, talkgroups and agency channels directly into your playlist.

**A [Radio Reference premium subscription](https://www.radioreference.com/premium/) is required.**

With a premium subscription and a saved location, sdrtrunk also builds an offline cache of nearby Radio Reference
data. It uses the cache to show candidate systems on the [spectral display](Primary-Application#radio-reference-hover-candidates)
and tower sites on the [map](Primary-Application#map).

<!-- TOC -->
* [Login](#login)
* [Overview and Search Filters](#overview-and-search-filters)
* [Trunked Systems](#trunked-systems)
  * [System View](#system-view)
  * [Talkgroup View](#talkgroup-view)
* [Agencies](#agencies)
<!-- TOC -->

## Login
Click **Login** in the upper-right corner of the Radio Reference tab.

![Radio Reference login dialog](images/radio_reference_login.png "Radio Reference Login")

* **User Name** and **Password**: your RadioReference.com account.
* **Show**: shows or hides the password.
* **Store Login Credentials**: saves your user name and password so that sdrtrunk logs in automatically at startup.
  **Warning:** the credentials are stored unencrypted in your local user profile.
* **Test Connection**: checks the login and premium subscription. A green check mark means success.
* **OK / Cancel**: log in, or close the dialog without changes.

Once you're logged in, your **User Name** and subscription **Expires** date appear at the top of the tab.

## Overview and Search Filters

![Radio Reference tab](images/radio_reference_overview.png "Radio Reference")

* **My Location**: your saved location, used to sort nearby systems by distance. You can set it on the
  [Map](Primary-Application#map).
* **Country**, **State** and **County**: search filters. Changing one updates the choices in the next. Your last
  selections are restored the next time you open the editor.
* **Result tabs**: **County Trunked Systems**, **State Trunked Systems**, **County Agencies**, **State Agencies** and
  **National Agencies**. The number in each tab shows how many results it has.

## Trunked Systems
In a trunked systems tab, choose a **System**. Supported protocols have a green check mark. Unsupported protocols
have a red circle-slash.

Supported trunked system types are APCO-25, DMR, NXDN, TETRA, MPT-1327, LTR, LTR-Net, Passport, EDACS Extended
Addressing, and Motorola Type II systems with analog voice (or analog mixed with APCO-25 voice). EDACS Standard,
Networked, narrowband and SCAT systems aren't supported. For an EDACS site, sdrtrunk fills in the channel's
[LCN Frequencies](Playlist-Editor#edacs-extended-addressing) from the site's frequencies.

![System list with supported protocols marked](images/radio_reference_supported_systems.png "Supported Systems")

The **Protocol** and **Voice** fields describe the selected system. Below them are the **System View** and
**Talkgroup View** tabs.

### System View
The system view lists the system's sites and creates channel configurations for them.

![System view with a site selected](images/radio_reference_system_view.png "System View")

* **Sites table**: **System**, **RFSS**, **Site**, **County** and **Name**. Select a site to see its frequencies.
* **Frequencies table**: the site's frequencies, with **Type** (**Control**, **Alt Control** or traffic) and **LCN**.

**Create Channel Configuration(s)** (sdrtrunk fills in suggested values for the selected site):
* **Frequencies**:
  * **Control**: the control channel only.
  * **Control & Alternates**: the control channel and the alternate control channels. sdrtrunk rotates through
    them to find the active control channel.
  * **Selected**: the frequencies you selected in the table (Shift/Ctrl-click to select several).
  * **All**: every frequency.
* **Configurations**: **Single** creates one channel configuration with all of the selected frequencies. **For Each
  Frequency** creates one configuration per frequency.
* **Control** (P25): **FDMA Phase 1** or **TDMA Phase 2** control channel.
* **System**, **Site**, **Name**: labels for the new channel configuration.
* **Alias List**: the alias list for the channel. Use the same alias list that you import talkgroups into.
  * **New Auto-Updating Alias List**: creates an alias list with the system's talkgroups that tracks the system on
    Radio Reference, and adds or updates talkgroup aliases when the system changes. See
    [Aliases](Aliases#alias-table-and-buttons) and [Settings - Radio Reference](Settings#radio-reference).
  * **New Static Alias List**: creates an empty alias list that isn't updated from Radio Reference.
* **Import Site ID** (Motorola Type II): sets the channel's **Site** to this site's number, so that the calls of
  another site that reuses the control channel frequency aren't followed. Selected by default. See
  [Playlist Editor - Motorola Type II](Playlist-Editor#motorola-type-ii).
* **Create Channel Configuration**: creates the configuration in the **Channels** tab.
* **Go To Channel Editor**: when checked, opens the new channel in the **Channels** tab after creating it.

### Talkgroup View
The talkgroup view lists the system's talkgroups and creates aliases for them.

![Talkgroup view](images/radio_reference_talkgroup_view.png "Talkgroup View")

* **Import To Alias List**: the alias list that receives new aliases. It should be the alias list that your channel
  configuration uses. **New Alias List** creates one.
* **Set Encrypted Talkgroups To Muted**: imports encrypted talkgroups with **Listen** turned off.
* **Import All Talkgroups**: creates aliases for every talkgroup that doesn't already have one in the alias list.
* **Search** and **Category**: filter the talkgroup table.
* **Talkgroup table**: **Talkgroup**, **Description**, and **Alias** (your alias for that talkgroup, if any).

Select a talkgroup to see its **Radio Reference Talkgroup Details** (**Talkgroup**, **Alpha Tag**, **Description**,
**Mode**):

![Creating an alias for one talkgroup](images/radio_reference_talkgroup_editor.png "Talkgroup Alias Editor")

* If the talkgroup has no alias, **Create Talkgroup Alias** appears. Edit the alias **Name** and **Group**, then click
  **Create Talkgroup Alias**.
* If the talkgroup already has an alias, **View/Edit Alias** opens it in the [Aliases](Aliases) tab.

## Agencies
The **County**, **State** and **National Agencies** tabs list conventional (non-trunked) channels used by agencies.

![Agency view](images/radio_reference_agencies.png "Agencies")

1. Select an agency in the list at the top.
2. Narrow the channel list with **Category** and **Sub-Category**. The table shows each channel's **Description**,
   **Frequency** and **Mode**.
3. Select a channel. **Radio Reference Details** shows its **Alpha Tag**, **Tone** (CTCSS/DCS), **Mode** and
   **Frequency**.
4. Under **Create Channel Configuration**, review the **System** (defaults to the category), **Site** (defaults to the
   sub-category), **Name** (defaults to the alpha tag) and **Decoder** (chosen from the channel's mode). A channel
   with the Yaesu System Fusion (**YSF**) mode gets the YSF decoder, and its alias uses the default DG-ID 0.
5. Check **View Channel Editor After Create** to open the new channel, then click **Create**.

Step-by-step guides:
* [How To: Log In to Radio Reference](How-To-Guides#how-to-log-in-to-radio-reference)
* [How To: Search Radio Reference](How-To-Guides#how-to-search-radio-reference)
* [How To: Import Trunked Systems](How-To-Guides#how-to-import-trunked-systems-from-radio-reference)
* [How To: Import Talkgroups](How-To-Guides#how-to-import-talkgroups-from-radio-reference)
* [How To: Import Agency Channels](How-To-Guides#how-to-import-agency-channels-from-radio-reference)
