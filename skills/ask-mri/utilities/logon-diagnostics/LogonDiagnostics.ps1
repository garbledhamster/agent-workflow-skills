<#
.SYNOPSIS
Reads logon evidence for the current Windows account and session.
.PARAMETER Mode
Text is the interactive default. Json returns a versioned report with exit
code 2 for partial coverage. Read is the desktop app's panel interface.
#>
param([ValidateSet('text', 'json', 'read')][string]$Mode = 'text')

$ErrorActionPreference = 'Stop'
$ProgressPreference = 'SilentlyContinue'
[Console]::OutputEncoding = [Text.UTF8Encoding]::new($false)

$sessionId = (Get-Process -Id $PID).SessionId
$identity = [Security.Principal.WindowsIdentity]::GetCurrent()
try { $accountSid = $identity.User.Value } finally { $identity.Dispose() }
$eventLimit = 32
$windowHours = 24
$windowMilliseconds = [long][TimeSpan]::FromHours($windowHours).TotalMilliseconds

function Read-Explorer {
    $panel = @{
        title = 'Explorer in this session'
        source = 'Live Windows process list'
        columns = @('PID', 'Started (local time)')
        rows = @()
        state = 'noProcess'
        observedAtUtc = $null
        message = 'Process presence leaves desktop and taskbar readiness unverified.'
    }
    if ($sessionId -eq 0) {
        $panel.state = 'notApplicable'
        $panel.message = 'Session 0 has no interactive desktop to inspect.'
        return $panel
    }

    try {
        $panel.observedAtUtc = [datetime]::UtcNow.ToString('o')
        $processes = @(Get-Process -Name explorer -ErrorAction Stop | Where-Object SessionId -eq $sessionId)
    } catch {
        if ($_.FullyQualifiedErrorId -notlike 'NoProcessFoundForGivenName,*') {
            $panel.state = 'unavailable'
            $panel.message = 'Explorer process state is unavailable for this read.'
            return $panel
        }
        $processes = @()
    }

    foreach ($process in $processes) {
        $started = 'Unavailable'
        try {
            if ($process.StartTime) { $started = $process.StartTime.ToString('yyyy-MM-dd HH:mm:ss zzz') }
        } catch {
            # Process details can become inaccessible or exit during the snapshot.
        }
        $panel.rows += ,@([string]$process.Id, $started)
    }
    if (-not $panel.rows.Count) {
        $panel.message = 'No Explorer process was observed in this session.'
    } else {
        $panel.state = 'observed'
    }
    return $panel
}

function Get-EventReadOutcome($failure) {
    $id = $failure.FullyQualifiedErrorId
    if ($id -like 'NoMatchingEventsFound,*') {
        return @{ state = 'noMatches'; message = "No matching events were retained in the last $windowHours hours." }
    }
    if ($id -like 'NoMatchingLogsFound,*') {
        return @{ state = 'unavailable'; message = 'This event log is unavailable on this Windows installation.' }
    }
    if ($failure.Exception -is [UnauthorizedAccessException] -or
        $failure.Exception -is [Security.SecurityException] -or $id -like 'LogInfoNoAccess,*') {
        return @{ state = 'accessDenied'; message = 'Access denied for this event log.' }
    }
    return @{ state = 'unavailable'; message = 'Windows could not read this event log.' }
}

function Read-EventPanel($title, $channel, $profile) {
    $panel = @{
        title = $title
        source = $channel
        columns = @('Recorded (local time)', 'Event ID', 'Level', 'Observation')
        rows = @()
        state = 'unavailable'
        message = ''
    }
    if (-not $accountSid) {
        $panel.message = 'The current Windows account could not be identified for this read.'
        return $panel
    }
    if ($profile -and $sessionId -eq 0) {
        $panel.state = 'notApplicable'
        $panel.message = 'Session 0 has no interactive profile notifications to inspect.'
        return $panel
    }

    $profileEventLabels = @{
        1 = 'Received the user logon notification'
        2 = 'Finished processing the user logon notification'
        3 = 'Received the user logoff notification'
        4 = 'Finished processing the user logoff notification'
    }
    $scope = 'Events with this account recorded in Windows event security metadata.'
    $levelOrId = ' and (Level=1 or Level=2 or Level=3)'
    $sessionFilter = ''
    if ($profile) {
        $scope = 'Profile notifications for this account and session number. The number can be reused across sign-ins.'
        $levelOrId = ' and (EventID=1 or EventID=2 or EventID=3 or EventID=4)'
        $sessionFilter = " and *[EventData[Data[@Name='Session']='$sessionId']]"
    }
    $filter = @"
<QueryList><Query Id="0" Path="$channel">
<Select Path="$channel">*[System[TimeCreated[timediff(@SystemTime) &lt;= $windowMilliseconds] and Security[@UserID='$accountSid']$levelOrId]]$sessionFilter</Select>
</Query></QueryList>
"@
    try {
        $log = Get-WinEvent -ListLog $channel -ErrorAction Stop
        if (-not $log.IsEnabled) {
            $panel.state = 'disabled'
            $panel.message = 'This event log is disabled.'
            return $panel
        }
        $events = @(Get-WinEvent -FilterXml $filter -MaxEvents ($eventLimit + 1) -ErrorAction Stop)
        foreach ($event in ($events | Select-Object -First $eventLimit)) {
            $description = $profileEventLabels[[int]$event.Id]
            if (-not $profile -or -not $description) { $description = 'Look up this event ID and time in Event Viewer.' }
            $panel.rows += ,@($event.TimeCreated.ToString('yyyy-MM-dd HH:mm:ss zzz'), [string]$event.Id,
                [string]$event.LevelDisplayName, $description)
        }
        if (-not $events.Count) {
            $panel.state = 'noMatches'
            $panel.message = "No matching events were retained in the last $windowHours hours. " + $scope
        } elseif ($events.Count -gt $eventLimit) {
            $panel.state = 'truncated'
            $panel.message = "Showing the newest $eventLimit matching events from the last $windowHours hours. " + $scope
        } else {
            $panel.state = 'observed'
            $panel.message = "Matching events from the last $windowHours hours. " + $scope
        }
    } catch {
        $outcome = Get-EventReadOutcome $_
        $panel.state = $outcome.state
        $panel.message = $outcome.message + ' ' + $scope
    }
    return $panel
}

$panels = @(
    (Read-Explorer)
    (Read-EventPanel 'User Profile Service' 'Microsoft-Windows-User Profile Service/Operational' $true)
    (Read-EventPanel 'Winlogon' 'Microsoft-Windows-Winlogon/Operational' $false)
    (Read-EventPanel 'Group Policy' 'Microsoft-Windows-GroupPolicy/Operational' $false)
    (Read-EventPanel 'Shell' 'Microsoft-Windows-Shell-Core/Operational' $false)
)
if ($Mode -eq 'read') {
    @{ panels = $panels } | ConvertTo-Json -Depth 7 -Compress
    return
}

$installationType = 'Unknown'
try {
    $windowsVersion = Get-ItemProperty -LiteralPath 'HKLM:\SOFTWARE\Microsoft\Windows NT\CurrentVersion' -Name InstallationType
    if ($windowsVersion.InstallationType) { $installationType = $windowsVersion.InstallationType }
} catch {
    # The installed edition is context and can be unavailable without blocking collection.
}
$readiness = 'unknown'
$nextCheck = 'Check the affected session directly for a usable desktop and taskbar.'
if ($installationType -eq 'Server Core') {
    $readiness = 'notApplicable'
    $nextCheck = 'Check the affected session directly for a usable Server Core command prompt.'
}
$report = [ordered]@{
    schemaVersion = 1
    generatedAtUtc = [datetime]::UtcNow.ToString('o')
    scope = [ordered]@{
        account = 'Current Windows process account'
        sessionId = $sessionId
        installationType = $installationType
        eventWindowHours = $windowHours
        eventLimitPerSource = $eventLimit
    }
    desktopReadiness = $readiness
    nextCheck = $nextCheck
    partial = @($panels | Where-Object { $_.state -in @('accessDenied', 'disabled', 'truncated', 'unavailable') }).Count -gt 0
    panels = $panels
}
if ($Mode -eq 'json') {
    $report | ConvertTo-Json -Depth 7 -Compress
    if ($report.partial) { exit 2 }
    exit 0
}

$labels = @{
    observed = 'Observed'
    noProcess = 'No process observed'
    noMatches = 'No matches'
    unavailable = 'Unavailable'
    accessDenied = 'Access denied'
    disabled = 'Disabled'
    truncated = 'Truncated'
    notApplicable = 'Not applicable'
}
$readinessLabel = if ($readiness -eq 'notApplicable') { 'Not applicable (Server Core)' } else { 'Unknown' }
'Logon Diagnostics'
"Session $sessionId | Current Windows account | $installationType | Last $windowHours hours of events"
"Report generated (UTC): $($report.generatedAtUtc)"
"Desktop and taskbar readiness: $readinessLabel"
$nextCheck
foreach ($panel in $panels) {
    ''
    "$($panel.title) [$($labels[$panel.state])]"
    "  Source: $($panel.source)"
    if ($panel.observedAtUtc) { "  Process observation started (UTC): $($panel.observedAtUtc)" }
    if ($panel.message) { "  $($panel.message)" }
    if ($panel.rows.Count) {
        '  ' + ($panel.columns -join ' | ')
        foreach ($row in $panel.rows) { '  ' + ($row -join ' | ') }
    }
}
