# Logon Diagnostics

This single Windows PowerShell 5.1 file reads evidence for the account and session that launched it. It checks for Explorer and reads up to 32 relevant records per Windows event source from the last 24 hours. The report distinguishes missing, disabled, unreadable and accessible-empty sources. A live Explorer process leaves desktop and taskbar readiness unknown.

Download [LogonDiagnostics.ps1](LogonDiagnostics.ps1) to a known local folder. If the desktop goes black after sign-in and Task Manager is available, choose **Run new task** from the affected session and leave the administrator checkbox clear. Change the example path to where you saved the script.

```text
powershell.exe -NoLogo -NoProfile -NoExit -File "C:\Diagnostics\LogonDiagnostics.ps1"
```

`-NoExit` keeps the interactive report visible. From an existing console you can omit it. Default text mode shows coverage beside each source. For automation, omit `-NoExit` and add `-Mode json`. JSON mode returns exit code 0 for complete scoped reads, including readable sources with no matching records, and 2 for partial coverage. An invocation failure produces a PowerShell error.

This tool makes local reads and writes the report to the console. It makes no repair, configuration change, network request, or report file. Report contents can include local process IDs, a session number and timestamps. Review them before sharing.

**Verification.** Windows 11 text, JSON, portable file execution and the persistent PowerShell command were tested. Task Manager click-through and an actual black-screen incident are unverified. Windows Server 2025 Desktop Experience and Server Core are targets awaiting runtime validation. Server Core guidance points to the affected command prompt.

[Microsoft black-screen troubleshooting](https://learn.microsoft.com/en-us/troubleshoot/windows-client/shell-experience/scenario-guide-black-screen-after-sign-in) · [Windows Server installation options](https://learn.microsoft.com/en-us/windows-server/get-started/install-options-server-core-desktop-experience)
