# mem_trim.ps1 — non-destructive R_mem relief: EmptyWorkingSet on non-critical processes (2026-12-26, led_1967)
Add-Type @"
using System;
using System.Runtime.InteropServices;
public class MemTrim {
  [DllImport("psapi.dll")] public static extern bool EmptyWorkingSet(IntPtr hProcess);
}
"@
$before=[math]::Round((Get-CimInstance Win32_OperatingSystem).FreePhysicalMemory/1024,1)
$ok=0; $fail=0
foreach($p in Get-Process){ try{ if(-not $p.Handle){continue}; if($p.ProcessName -in @('System','Idle','Memory Compression','MsMpEng','Registry','smss','csrss','wininit','winlogon','services','lsass')){continue}; if([MemTrim]::EmptyWorkingSet($p.Handle)){$ok++}else{$fail++} } catch { $fail++ } }
Start-Sleep -Seconds 2
$after=[math]::Round((Get-CimInstance Win32_OperatingSystem).FreePhysicalMemory/1024,1)
"mem_trim ok=$ok fail=$fail R_mem $before -> $after MB"