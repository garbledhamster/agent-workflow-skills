# Geek Squad MRI architecture reference

Architecture reference · December 30, 2026

> Independent research synthesis of historical technician workflows, with an example framework for original Windows utilities.

MRI put Windows inspection, targeted repair and evidence in reach of the same technician. Its most reusable pattern is the path from a symptom to a specific item, then from that item to its source, a repair tool and a recorded result.

This inventory contains **114 entries across eight categories** from the checked evidence. An entry can be a tool, a capability inside a tool, a bench companion, a distribution detail or a named lead. This is the complete list for this research pass. MRI’s complete release-by-release catalog and current menus remain open. The strongest evidence is the June 2010 Startup Manager training series. Its About and agreement screenshots identify Startup Manager 5.5.0.584 (June 13, 2010) and MRI Toolset 5.5.0 for that example. [S1 p. 3] Later accounts report different packages and environments through 2026. The design examples focus on tools that run inside an installed Windows session. MRI PE and legacy boot utilities appear for historical context.

## Contents

- [Visual proof and workflow map](#visual-proof-and-workflow-map)
- [Backend and component boundaries](#backend-and-component-boundaries)
- [Complete feature inventory](#complete-feature-inventory)
- [Distribution and operations](#distribution-and-operations)
- [Worked action](#worked-action)
- [Example Windows utility framework](#example-windows-utility-framework)
- [Evidence register](#evidence-register)

## Visual proof and workflow map

The Training Introduction shows the older MRI shell on page 3 and the separate Startup Manager on pages 4–6. The latter divides the workspace into a source tree, an entry list and a properties pane. A selected item exposes the underlying command or file, signature and file details, nearby tools and the log. Page 12 shows a log with completed disables and a deletion. [S1]

| Entry | What the operator sees | Where the workflow goes |
| --- | --- | --- |
| Optimization → Temp Cleaner | Candidate paths, file counts, sizes and manually selected rows | Scan, inspect or browse, then delete selected and add a note. [S1 p. 3] |
| Startup Manager → Startup List | Entry sources, filtered list and properties | Inspect an entry, jump to its source, choose an action if needed, then verify the log. [S1 pp. 4–12] |
| Startup Manager → Boot Profiler | Capture setup, progress, analysis views and playback | Configure the next installed Windows boot, capture, then reopen and inspect the log. [S2 pp. 3–15] |
| MRI → FACE | A guided run with selections and scan results described by agents | Choose the run and environment, then review and follow up manually. [S5, S6, S11] |
| MRI → FMOD | Split View showing source and destination | Inspect files and copy selected data during an authorized transfer. [S6] |

## Backend and component boundaries

This map describes visible responsibilities and documented dependencies. Exact process supervision, IPC, job state format, registry adapters and executable interfaces remain unknown.

| Boundary | What the evidence supports |
| --- | --- |
| Core launcher → tool | The older shell presented categories and component views. Startup Manager moved into a separate executable. A historical media report describes launcher entries becoming unavailable when tool payloads were absent. [S1 pp. 3–4, S3] |
| Startup sources → list → analysis | Startup List surfaces services, drivers, logon-related records and other Windows artifacts. The operator can inspect their originating entry and file. A historical OS-file database provides context for recognition and warnings. [S1 pp. 4–11] |
| Operator action → log and snapshot | Startup Manager logs individual actions and errors. Snapshots preserve a Startup List or Boot Profiler view for later inspection. One action log shows an undo record being stored in the registry before a Run entry is deleted. The full snapshot format and undo coverage remain open. [S1 pp. 12, 16] |
| Installed Windows boot → telemetry → views | Training describes a temporary driver and service for the next boot, a disk log and multiple views over a recording. Documentation says the viewer can reopen partial data. [S2 pp. 3–7] |
| FACE → selected checks | Practitioner reports tie FACE to a subset of PC-Doctor and several scan tools, with manual steps around the run. Best Buy patents describe designs for coordinating malware tools, recording results and operating across Windows or a diagnostic environment. The patents establish design precedent. The relationship between the patent embodiments and any particular FACE build remains open. [S5, S6, S10, S17, S18] |
| FMOD → file sources and destinations | Split View and reported transfers establish the source/destination workflow. File access implementation and copy verification remain unknown. [S1, S6] |

## Complete feature inventory

The bracketed source IDs resolve in the evidence register. Training screenshots establish visible labels and controls. Training prose establishes documented behavior. Public posts and a historical media walkthrough establish what their authors reported for particular environments. Software-index records are leads for package names. Product/service descriptions corroborate the type of work Geek Squad offers and cannot establish an MRI feature by themselves.

[Tool launcher and technician workflow](#1-tool-launcher-and-technician-workflow) (13) · [Startup inspection and repair](#2-startup-inspection-and-repair) (29) · [Boot profiling inside the installed OS](#3-boot-profiling-inside-the-installed-os) (13) · [Live Windows inspection and quick fixes](#4-live-windows-inspection-and-quick-fixes) (15) · [Malware and unwanted software](#5-malware-and-unwanted-software) (17) · [Hardware and storage diagnostics](#6-hardware-and-storage-diagnostics) (10) · [Files and transfers](#7-files-and-transfers) (8) · [Distribution and operating environments](#8-distribution-and-operating-environments) (9)

## 1. Tool launcher and technician workflow
### Core entry points
- **MRI Core Application.** The older desktop shell groups Optimization, Automation Tools, OS Utilities and Notes. Its menu includes File, View, Tools and Help. [S1 p. 3]
- **Startup Manager.** A separately launched application by June 2010. It shares navigation, inspection and evidence features across Startup List and Boot Profiler. [S1 pp. 4–5, 17–18]
- **Agent Toolbox.** A label seen in the older Startup Manager screenshot. The screenshot establishes the label. Its full contents and relationship to later launchers are open. [S1 p. 6]
### Automation and repair presets
- **FACE.** Starts a guided diagnostic or tune-up run. Agents report execution in the installed OS and MRI PE, targeted and thorough work, selected hardware tests, malware scans and cleanup. Exact presets and sequence vary or remain unverified. [S5, S6]
- **Policy cleanup.** Agents report removing unwanted policies in the repair workflow. Policy names, providers, allowlists and whether removal is an independent entry in each build remain open. [S5, S8]
- **Restore Default Services (RDS).** A 2021 workflow calls it separately after FACE. A software index lists a corresponding executable. The supported Windows versions and the defaults applied remain open. [S5, S9]
- **System Updater.** Named in repair workflows and indexed separately. Agents use it alongside Windows and OEM updates. Exact coverage is unverified. [S5, S9]
- **TFU updater.** A 2013 walkthrough identifies an Automation Tools entry named Run TFU that updated a selected tool location. A later ARM field report names MRI Updater. Their equivalence is unverified. [S7, S10]
- **Customizer.** Agents describe installing Webroot, Office and a Geek Squad app during setup. Treat these as reported choices for a historical workflow. [S5, S9]
### Evidence and operator support
- **Notes.** A core tab and an Add Note action in Temp File Cleaner. Startup Manager also has its own session log, including action level, category, summary, details and errors. [S1 pp. 3, 12]
- **Snapshot export and import.** Save and open a Startup List or Boot Profiler snapshot using the historical .gssnapshot format for review on another machine. [S1 p. 16]
- **Screen Capture.** Startup Manager has a capture menu for the whole screen or the Startup Manager window, with PE support documented. [S1 p. 13]
- **Help and resources.** About, legend, tutorials, help documents and agent support links. [S1 pp. 5, 15]

## 2. Startup inspection and repair
### Entry sources and scope
- **Critical Windows files.** Built-in OS components shown in a dedicated view. [S1 pp. 4, 6, 11]
- **Driver startup entries.** Driver inventory, with a visibility option for disabled drivers. [S1 pp. 4–6, 14]
- **Service startup entries.** Service startup registrations as part of the Startup List. [S1 pp. 4–6]
- **User logon.** All-users and per-user startup items, Winlogon and a per-user desktop category are visible across the old and new views. [S1 pp. 4, 6]
- **Shell extensions.** Explorer appears in the old tree and Extensions in the new one. The exact category mapping is unverified. [S1 p. 6]
- **Browser add-ons.** Browser add-on entries appear in both all-users and per-user branches of the old tree. [S1 p. 6]
- **DLL entries.** DLLs appear as a branch of the old Startup Manager tree. [S1 p. 6]
- **Winsock providers.** A separate branch in the older manager. Winsock repair is a separately reported utility. [S1 p. 6, S4]
- **Print monitors.** Named as a startup entry source in the warning-view screenshot. [S1 p. 10]
- **Print drivers.** An x86 print driver category appears in the same screenshot. The screenshot leaves architecture coverage open. [S1 p. 10]
- **Scheduled tasks.** A scheduled-task entry appears alongside driver results in the training search example. [S1 p. 9]
- **Advanced and aggregated views.** Advanced, Everything and Brute Force (CLSID) are named views. The full registry location list is unverified. [S1 pp. 4, 6]
- **Control set and visibility.** Select a Windows control set, show empty locations or disabled drivers, and suppress expected missing-file results. [S1 pp. 5, 14]
### Inspection and analysis
- **Entry and file metadata.** User scope, name, command, file path, architecture, signer status, company, description and analysis appear across the list and item properties. Service and driver columns include status, start type, group and Safe Mode settings. [S1 pp. 4–7]
- **File properties.** Inspect file metadata from the selected entry, including size, attributes, timestamps and version where available. [S1 pp. 5–6]
- **Certificate properties.** Verification runs for enumerated files. The selection can show signer, publisher, issuer, signing time and certificate source. [S1 pp. 5–8]
- **Search and filters.** Search any or a selected column, include or exclude matches, apply predefined or custom filters and combine active filters. Examples include OS-file recognition, signer, timestamp and attributes. Search can include hidden columns. [S1 pp. 5, 8–10]
- **Notifications and warning views.** Action bars can narrow the list to warnings or surface saved-profile actions. [S1 p. 10, S2 p. 6]
- **Value Counter.** Counts values for analysis and filter selection. The interface also displays total, visible and hidden entry counts. [S1 pp. 8–10]
- **Columns and panes.** Customizable per-view column sets and dockable navigation and properties panels. Options include panel visibility, status bar, always-on-top, transparency and date/time formats. [S1 pp. 5–7, 14]
- **Automatic analysis.** A historical Windows XP, Vista and 7 baseline distinguishes recognized OS files. Training also shows warnings for questionable dates, dependencies, restricted access, broken filter drivers, missing or unsigned OS files and unexpected critical startup entries. Findings provide inspection clues. [S1 pp. 10–11]
- **Search Online and Copy.** Review a value externally or copy it from the selection. [S1 pp. 5–6]
- **Jump to source.** Open RegEdit or F-MOD in the context of an entry. [S1 pp. 5–6]
### Changes
- **Refresh.** Re-enumerates the current startup evidence. [S1 pp. 4–5]
- **Disable Entry.** A distinct action demonstrated in the application log. [S1 pp. 5, 12]
- **Delete Entry.** Removes the registration separately from its file. [S1 pp. 5, 12]
- **Delete Entry + File.** A separate combined action. Exact behavior for locked or shared files is unverified. [S1 pp. 5–6]
- **Undo.** Training shows a registry record written before a Run value deletion and a separate successful Undo action. Recovery guarantees for each change are unverified. [S1 pp. 4–5, 12]
- **Start service.** The Boot Profiler training mentions trying to start a service in Startup Manager. The UI control and applicable coverage remain open. [S2 p. 12]

## 3. Boot profiling inside the installed OS
### Capture and recovery
- **Profile Next Boot.** Sets up a one-time instrumentation run, with immediate or deferred restart. Training identifies a GSBoot driver and service and describes validation, self-disable and setup cleanup on failure. [S2 pp. 3–4]
- **Capture progress and end.** Shows captured event count, automatic-service progress and user-startup progress after reaching the desktop. End Profiling stops capture and removes the temporary driver and service. The operator can load the saved data immediately or later. [S2 pp. 5–6]
- **Optional automatic sign-in.** The training documents a full-Windows boot profiling option for the Administrator session, with settings reverted on completion. Historical context only. [S2 p. 4]
- **Saved profile controls.** Load, delete or ignore the captured profile. The loading screen shows processing progress and cancellation. [S2 pp. 5–6]
- **Open incomplete capture.** Loads previously recorded data even if the boot or capture ended early, where logging had already reached disk. [S2 p. 7]
### Views
- **Summary.** Profile time and duration, process/service/driver counts, system details, boot milestones and stage durations. [S2 p. 8]
- **Driver-change heuristic.** Immediate loading after capture can compare driver files at load and completion, then flag differences in Summary, Drivers and the log. A flag calls for inspection. [S2 pp. 5, 8, 13]
- **Processes.** Process relationships and lifecycle, per-process CPU timeline, hosted services and events for process creation/exit, module loads and service state changes. File and certificate properties provide context. [S2 pp. 9–11]
- **Boot Profiler Services view.** Shows service state transitions and binary details. Shared-process activity limits per-service CPU and module attribution. [S2 p. 12]
- **Boot Profiler Drivers view.** Shows driver loads and PnP arrivals. Training describes early entries ordered before reliable timestamps and PnP events without a direct driver association. [S2 p. 13]
- **Playback.** Time cursor, play and navigation controls, speed and autoscroll. System charts include CPU, physical and virtual memory, and primary disk reads and writes. [S2 p. 14]
- **All Executed Files.** Groups the capture by file path with first load and load count. File Events provides the process context. [S2 p. 15]
- **Complete Boot Log.** Chronological evidence including file loads, service activity, PnP arrivals and volume events. [S2 pp. 15–16]

## 4. Live Windows inspection and quick fixes
### Process and service utilities
- **Process Analyzer / Process List.** Training names a live Process Analyzer and uses it to explain the boot playback view. Agents report inspecting resource use and process behavior. A software index names ProcessAnalyzer.exe. Whether every historical Process List reference denotes the same tool is unverified. [S2 p. 14, S4, S5, S9]
- **Services Manager.** Startup Manager launches the Microsoft service console. [S1 p. 13]
- **System Configuration.** Startup Manager launches msconfig. [S1 p. 13]
- **Registry Editor.** Startup Manager launches RegEdit, also available as a contextual jump. [S1 pp. 5, 13]
- **Command Prompt.** A shortcut in Startup Manager. [S1 p. 13]
- **Verbose Windows status messages.** An older handbook describes paired enable and undo registry files on MRI media for diagnosing slow logon. [S19 §6.8]
- **Visual Basic 6 SP5 runtime.** A Windows Tools dependency payload the older handbook associates with legacy utilities. [S19 §6.8]
### Cleanup and installed software
- **Temp Cleaner / Temp File Cleaner.** Scan, browse, inspect properties, set preferences, delete selected results and add a note. The result columns show path, file count and size. [S1 p. 3]
- **Disk Cleaner.** A historical description names disk cleanup. This may refer to Temp File Cleaner or a separate bundled utility. [S4]
- **Revo Uninstaller.** Agents report using it to remove unwanted software. The packaged version and licensing details are unverified. [S5, S8]
- **jv16.** Named in a 2021 bench workflow as an unwanted-application cleanup tool. Its MRI packaging and specific edition are unverified. [S5]
### Network and endpoint repair
- **Winsock Fix.** Named in historical descriptions. The exact registry changes, commands and Windows support are unverified. [S4]
- **VLAN proxy indicator.** The 2010 MRI shell shows the state of an IE VLAN proxy. The control’s capabilities are unverified. [S1 p. 3]
- **Browser utilities.** Historical media inventory reports a Web Browsers group. Individual browsers and repair actions remain open. [S3]
- **Windows integrity and disk commands.** Agents use SFC, DISM, CHKDSK and defragmentation alongside MRI. Event Viewer and Reliability Monitor are also used during manual triage. Another bench account names Windows restore points, an OS/update repair tool and RegMech. These field reports establish bench companions. They leave MRI integration unverified. [S5, S15]

## 5. Malware and unwanted software
### Scan orchestration and engines
- **Antivirus and antispyware scans.** Historical descriptions and later agents identify these functions. FACE is reported to coordinate scans as part of broader work. [S4, S5, S6]
- **MRI Scanner.** Named as a FACE scan option in a 2024 Windows-on-ARM field report. [S10]
- **Trend Micro CLI.** Reported working through FACE under x64 emulation in that same 2024 case. [S10]
- **Webroot.** Reported in FACE and standalone setup. The 2024 account found an ARM limitation for the configuration tested. [S5, S10]
- **Scanner updates.** A historical updater walkthrough and later PE troubleshooting reports identify definitions as a dependency. Tool updates, definition updates and connectivity are separate states to show in a comparable design. [S7, S11]
### Earlier scanner and removal tools
- **McAfee Command Line.** An older technician handbook describes CD-based scanning, cleanup and report output in its MRI and boot-disc workflow. [S19 §4.3]
- **Spybot Search & Destroy update payloads.** The handbook directs agents to apply updates from MRI media. [S19 §6.8]
- **Ad-Aware update payloads.** The handbook documents MRI media as a source of manual updates. [S19 §6.8]
- **CWShredder.** Named in the MRI media removal group for CoolWebSearch, with companion fixes for affected Windows programs. [S19 §6.8]
- **HijackThis.** Named in the historical removal group for inspecting and removing browser hijack entries. [S19 §6.8]
- **KaZaABegone.** Named in the historical removal group for KaZaA and related remnants. [S19 §6.8]
- **FixMsg117.** A historical targeted cleaner for a named ZestyFind component. [S19 §6.8]
- **KillMsg118.** A separately named historical targeted cleaner. [S19 §6.8]
- **BHODemon.** A historical browser-helper-object inspection utility. [S19 §6.8]
- **SmartKiller MiniRemoval.** A historical targeted remover for CoolWebSearch variants. [S19 §6.8]
### Manual and external checks
- **Manual review.** Agents describe checking installed programs and browser extensions and looking at startup entries and files when the automated pass leaves questions. [S5, S6]
- **Additional scan tools.** McAfee Rootkit Remover and Norton Power Eraser are named as bench companions. Windows Defender and SpySweeper appear in other bench material. Bundling and FACE orchestration are unverified. [S5, S15, S19]

## 6. Hardware and storage diagnostics
### Installed Windows and suite integration
- **PC-Doctor.** Agents report standalone and FACE-driven hardware testing. The 2021 account identifies RAM, CPU and HDD/SSD as the FACE subset, with more tests in standalone PC-Doctor. A quick system scan is also reported. An older handbook documents interactive mouse, graphics and keyboard tests in a separate PC-Doctor workflow. [S5, S10, S12, S19 §4.1]
- **PC-Check / GSDIAG.** Reported in older media, with a distinct hard-drive diagnostic entry. A historical article documents PC-Doctor in 5.10.2, giving a version-specific comparison. [S3]
- **PC-Doctor GPU diagnostics.** An agent identifies a graphics-card diagnostic inside standalone PC-Doctor in MRI’s Windows diagnostic toolbox. Bench companions include manufacturer tools and a reported GPU benchmark. [S16]
- **OEM hardware diagnostics.** Dell and HP examples appear as complementary bench tools. MRI packaging is unverified. [S5]
### Legacy media catalog
- **Memory utilities.** Published menu evidence names Memtest86+, Windows Memory Diagnostic and legacy memory test entries. [S3]
- **Disk-vendor diagnostics.** Hitachi Drive Fitness Test, SeaTools and Western Digital tools are named in historical media evidence. [S3]
- **Disk management.** A utility group in historical media. Imaging and backup appear in a second historical account. Exact vendor binaries and supported image formats remain open. [S3, S4]
- **MRI Carbon.** A former agent names it as a bench imaging tool. The same account lists Acronis True Image as a companion and leaves MRI bundling open. [S15]
- **Disk erasure.** Historical media lists Darik’s Boot and Nuke. This is a historical destructive capability. [S3]
- **Offline account recovery.** The historical boot menu included account recovery tools. Catalog context only. [S3]

## 7. Files and transfers
### File Manager on Duty
- **FMOD / F-MOD.** File Manager on Duty supports agent file inspection and transfers. Startup Manager exposes a contextual jump. [S1 pp. 5–6, S5, S6]
- **Split View.** Set source and destination in separate panes for copy and backup work. [S6]
- **Transfer progress and errors.** A 2022 FMOD screenshot shows an error count, per-item messages and estimated time remaining. A row message can conflict with the aggregate result. Keep the raw message and the verified outcome separately in a comparable tool. [S21]
- **Shadow copies.** An agent reports browsing Windows Shadow Copies in FMOD when recovery data already exists. [S16]
- **Backup and transfer.** Agents report copying user folders or selected files to an external drive and using the tool during migrations. Exact copy verification, metadata preservation and recovery semantics are open. [S5, S6]
### Recovery, archives and companion tools
- **Seagate Recovery Suite.** A former agent names it and a separate 2022 account places a Seagate deleted-file recovery tool in MRI PE. Exact versions and workflow limits remain open. [S15, S16]
- **Compression utilities.** Historical media lists them as a group. Names and default formats are unverified. [S3]
- **Windows tools.** Historical media lists a folder with this name. The Startup Manager tool shortcuts above have direct documentation, but the full folder manifest is unknown. [S1 p. 13, S3]

## 8. Distribution and operating environments
### Media and OS binding
- **Windows and Safe Mode.** The Windows executable is reported launching from removable media, with historical normal and safe-mode usage. The installed OS is the target for this project. [S4, S6]
- **MRI PE.** Separate Windows PE environment used when the installed Windows session is unsuitable. Agents discuss binding the selected installation and variable access with storage and encryption. [S4, S11, S12]
- **Legacy diagnostic boot menu.** Some PC-Check, drive and memory utilities had boot entries outside the regular Windows menu. Historical reports also mention disk, network and USB startup paths. [S3, S4, S13]
- **Architecture detection.** One 2024 account tested x64 MRI under Windows-on-ARM emulation, reporting different outcomes for the launcher, FACE components and PE. Treat it as one environment report. [S10]
### Packaging, distribution and dependencies
- **Versioned packages and tool groups.** Historical media separated the MRI core, Windows tools, diagnostics, disk management, malware, compression, browsers and PE sources. One tester reported greyed-out entries with part of the media absent. This supports the launcher-to-payload dependency, with implementation details open. [S3]
- **Internal distribution and retirement.** The 2010 material describes approved versions, internal distribution and retirement of obsolete tools. A 2011 court record describes MRI as proprietary and distributed to authorized agents. [S1 p. 2, S14]
- **Support and failure reporting.** Training points to internal documentation and forums. A later PE field report mentions submitting logs for scan failures. A 2019 practitioner describes central log review in their workflow. Scope, transport and retention are unverified. [S1 pp. 2, 15, S11, S13]
- **Automation report and download locations.** An archived third-party cleanup ruleset names a local EventLog.gsl, Automation Reports and Downloads. Treat these as filesystem leads. The producer, report schema and version range remain open. [S20]
- **HUD and Desktop Information.** A third-party software index associates these libraries with MRI. Their behavior and packaging era remain open. [S9]

## Distribution and operations

The 2010 training shows an authorized internal distribution process and mentions retaining a prior version for emergencies. A later field report describes the same PC-Doctor licensing error whether launched through FACE or on its own, after refreshing a site’s MRI drives. The thread mentions MRI 6 and 7, but establishes neither the specific failing build nor the cause. [S1 p. 2, S22] The court record confirms restricted distribution in 2011. Historical bench material establishes several media and execution modes. It also suggests that the UI, tool files, launch architecture and the availability of updated scanner definitions can fail independently. Package provenance, agent entitlements, version history, component signatures, update transport, offline cache behavior, rollback and today's support matrix require release-specific evidence. [S1 p. 2, S3, S7, S10, S11, S14]

An authorized build with its version, manifest and menus would let a future pass reconcile names against actual shipped entries, distinguish launchers from bundled binaries and count one version’s features. A specific tool’s internal behavior would still need static or permitted runtime evidence. No authorized MRI artifact was available for this pass. Evidence here comes from documents, screenshots and practitioner reports.

## Worked action

**MRI example · A Windows startup entry needs investigation.** The documented path is Startup List → applicable category or search → selected item → entry command, publisher and certificate → Disable Entry if the technician decides to intervene → View Log File. The training screenshot shows successful disable records. The guide exposes Undo as a distinct action and leaves its operation-specific guarantees open. This trace stops at the documented operator interface. [S1 pp. 5–12]

**Windows utility design example · Wi-Fi dropped and the user wants to know why.** Select the adapter, open its connection report and compare the selected interval with WLAN AutoConfig, adapter presence and Windows event records. A missing adapter and a stopped WLAN service are different observations and should lead to different next checks. Show the source and timestamp on each item before offering Open Event Viewer or Open Services. If the relevant channel cannot be read, show that gap and preserve the observations that did come back. This is a proposed workflow.

## Example Windows utility framework

### First tools to add inside Windows

| Order | Put it here | First capability and verification |
| --- | --- | --- |
| 1 | Interfaces and Connections and Routes | Show connection and adapter events for the selected interval. Open Event Viewer from the evidence area. Check that multiple adapters and incomplete event data remain distinguishable. |
| 2 | Services → WLAN AutoConfig, DNS Client, DHCP Client | Start with live status, startup type and Open Services. Show DNS configuration, the current hosts file and cache under DNS Client, and lease and configuration details per interface under DHCP Client. Compare the selected records with native tools on the same machine. |
| 3 | Applications and System Properties | Show the process behind a selected connection when Windows reports it, with executable details and a Task Manager link. Group system properties under Computer Name, Hardware, Advanced, System Protection and Remote where the installation exposes them. Link the native panel where available. Distinguish missing access, exited processes and PID reuse from a match. |
| 4 | Applications → Startup | Start with a read-only inventory of supported sources, grouped by user scope. Show source location, executable, signer state and missing-file status. Offer an optional Autoruns handoff for wider coverage. Verify with a disposable entry and compare recorded coverage against Autoruns. [M1] |
| 5 | Selected report | Copy a short report or export a timestamped snapshot with source names and record IDs. Preview fields before export. Verify that the report reopens and shows unavailable fields and the time window accurately. |

Start with orders 1–2 if connection and service evidence are the main operator questions. An on-demand, explicitly selected action such as flushing the DNS cache can follow once the view can show before and after state. A DNS flush success means the command completed. Restored name resolution or connection health requires its own check. Boot timelines are a later option through Windows Performance Recorder and Analyzer. Full policy and service resets, automatic malware cleanup, imaging, erasure and the bootable environment stay in the historical catalog. [M2, M3, M4]

### Fit to a desktop suite

- **Renderer and sidebar.** Use a grouped sidebar when the suite already organizes diagnostics by area. The details pane owns evidence, scope, links and any available action for the selected item.
- **Read path.** Reuse bounded PowerShell collectors and the host's history store where observations need periodic sampling. Use on-demand reads for larger inventories and file details. Shape results around a stable item ID, scope, timestamp, Windows source and explicit states such as available, access denied, unavailable and timed out.
- **Action path.** In Electron, expose narrowly typed operations through an isolated preload and validated main-window IPC. Use fixed tool IDs and validated parameters, with the main process choosing the native executable. Keep launch and repair requests outside the polling loop. Preserve exit state, cancellation and timeout separately from the post-action observation.
- **Evidence path.** Store action attempts with target, time, requested operation, outcome and before/after observations or a reason those observations are unavailable. Redact machine-specific fields in exports as appropriate. Choose a local retention period that fits the investigation and retention requirements.
- **Privilege path.** Launch inspect-only tools under the ordinary user context. If a later operation requires elevation, request it for that operation. Keep the UI responsive and show distinct states for cancelled prompts, native tool failure and verification failure.

### Reusable tool entry

| Field | What to record |
| --- | --- |
| User symptom and placement | What brought the user here and which existing section owns the tool |
| Authority and scope | Windows data source, target identity, visibility and supported environments |
| Input and result | Allowed parameters, expected response and evidence source |
| Permission and failure | Required privilege, cancellation, retry and what missing evidence looks like |
| Mutation and verification | Exact proposed state change, what can be restored and which independent check confirms the outcome |
| Build and review | Existing code to reuse, a successful case, an unavailable-data case and the source references |

### Evidence still open

- Startup List’s dedicated training volume was mentioned in the Boot Profiler manual. The searchable material surfaced the Introduction and Boot Profiler volumes. The full Startup List location map remains open. The Introduction lists Windows 2000 SP4 as its historical minimum. [S1 pp. 3, 19]
- FACE preset names and order, manufacturer-specific diagnostics, exact cleanup and policy semantics, Process Analyzer fields, later launchers and a full bundled software list need release-specific evidence.
- The core acronym expansions and relationships among historical tool variants remain open where the source only establishes a name. QUIT appears in a bench discussion. Its status as an MRI utility remains unverified. [S6]

## Evidence register

| ID | Source and use |
| --- | --- |
| S1 | Geek Squad Services Academy, MRI Startup Manager Introduction. June 2010, 19 pages. Historical training descriptions and UI observations. |
| S2 | Geek Squad Services Academy, MRI Startup Manager Boot Profiler. June 2010, 17 pages. Historical capture lifecycle and analysis views. |
| S3 | RMPrepUSB historical MRI media report, 2013. Media groups and version-specific menu observations. |
| S4 | [Level1Techs MRI BDE discussion](https://forum.level1techs.com/t/geek-squad-mri-bde-toolset-information/39038). 2013 community report of Windows modes, utility families and bench use. |
| S5 | [Geek Squad technician workflow discussion](https://www.reddit.com/r/GeekSquad/comments/oj6lh8). 2021. Agent accounts of MRI and adjacent bench tools. |
| S6 | [Geek Squad diagnostics and backup discussion](https://www.reddit.com/r/GeekSquad/comments/yucefv/no_ara_today_pls_help/). 2022. FACE and FMOD split view. |
| S7 | 2013 MRI Automation Tools updater walkthrough. Practitioner demonstration of the TFU entry and definition updates. |
| S8 | [Geek Squad repair utility discussion](https://www.reddit.com/r/GeekSquad/comments/1lesjc4). 2025. Revo and policy removal. |
| S9 | [Geek Squad software index](https://www.compiac.net/company/geek-squad/). Secondary evidence for names and package association only. |
| S10 | [2024 Windows-on-ARM field report](https://www.reddit.com/r/GeekSquad/comments/1dj8jaf/mri_oobe_on_copilotarm_for_windows/). FACE engines, FMOD, PC-Doctor, MRI Updater and architecture-dependent behavior. |
| S11 | [2026 FACE scan failures in PE](https://www.reddit.com/r/GeekSquad/comments/1v4dvsd/mri_face_just_will_not_run_scans_in_pe/). Agent reports of environment and scan dependencies. |
| S12 | [2021 functionality-check discussion](https://www.reddit.com/r/GeekSquad/comments/oijz0h). PC-Doctor quick scan and PE installation-binding context. |
| S13 | [2019 former-agent diagnostic account](https://linustechtips.com/topic/1105032-whats-best-buys-diagnostic-tool/). Historical media paths and centralized log review in one workflow. |
| S14 | [2011 federal court order, case 2:11-cv-00947, p. 2](https://www.govinfo.gov/content/pkg/USCOURTS-nyed-2_11-cv-00947/pdf/USCOURTS-nyed-2_11-cv-00947-0.pdf#page=2). MRI identity and authorized-agent distribution. |
| S15 | Former technician's published bench-tool account. Secondary evidence for imaging and recovery names. |
| S16 | [2022 approved-tool discussion](https://www.reddit.com/r/GeekSquad/comments/ybu0q6/are_there_any_good_approved_tools_for/). PC-Doctor GPU diagnostics, Seagate recovery in PE and FMOD shadow copies. |
| S17 | [Best Buy patent US8234710B2](https://patents.google.com/patent/US8234710B2/en). Diagnostic-environment design and tool coordination, especially figures 4–6. |
| S18 | [Best Buy patent US8601581B2](https://patents.google.com/patent/US8601581B2/en). Installed-system malware tool orchestration design, especially figures 1–2. |
| S19 | Geek Squad CIA Technical Handbook, sections 4.1, 4.3 and 6.8. Undated historical source for names and workflow distinctions. |
| S20 | Archived Winapp2 community cleanup rules. Secondary filesystem hints. |
| S21 | [2022 FMOD transfer-error report](https://www.reddit.com/r/GeekSquad/comments/xmx24p/gee_thanks_mri_for_the_helpful_error/). Visible failure and progress fields. |
| S22 | [PC-Doctor licensing report](https://www.reddit.com/r/GeekSquad/comments/1yc7odd/pc_doctor_not_working/). Reported failure in standalone and FACE paths at one site. |
| M1 | [Microsoft Sysinternals Autoruns](https://learn.microsoft.com/en-us/sysinternals/downloads/autoruns/). Reference for a modern Windows autostart inventory. |
| M2 | [Microsoft Windows Performance Toolkit](https://learn.microsoft.com/en-us/windows-hardware/test/wpt). Windows-native trace recording and analysis. |
| M3 | [Microsoft Get-WinEvent](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.diagnostics/get-winevent?view=powershell-7.6). Windows event queries and access limits. |
| M4 | [Microsoft ipconfig](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/ipconfig). DNS cache and DHCP command behavior. |
