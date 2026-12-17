Add-Type @'
using System;
using System.Runtime.InteropServices;
public class WT {
  [DllImport("user32.dll")] public static extern bool ShowWindow(IntPtr h, int n);
  [DllImport("user32.dll")] public static extern bool SetForegroundWindow(IntPtr h);
  [DllImport("user32.dll")] public static extern bool SetWindowPos(IntPtr h, IntPtr a, int x, int y, int cx, int cy, uint f);
}
'@
Add-Type -AssemblyName UIAutomationClient
Add-Type -AssemblyName UIAutomationTypes

$edge = Get-Process msedge | Where-Object { $_.MainWindowTitle } | Select-Object -First 1
[WT]::ShowWindow($edge.MainWindowHandle, 3) | Out-Null
[WT]::SetWindowPos($edge.MainWindowHandle, [IntPtr](-1), 0, 0, 0, 0, 3) | Out-Null
[WT]::SetForegroundWindow($edge.MainWindowHandle) | Out-Null
Start-Sleep -Milliseconds 800
$root = [System.Windows.Automation.AutomationElement]::FromHandle($edge.MainWindowHandle)

$tabCond = New-Object System.Windows.Automation.PropertyCondition(
  [System.Windows.Automation.AutomationElement]::ControlTypeProperty,
  [System.Windows.Automation.ControlType]::TabItem)
$tabs = $root.FindAll([System.Windows.Automation.TreeScope]::Descendants, $tabCond)
$targetTab = $null
foreach ($t in $tabs) { if ($t.Current.Name -like '*Untitled11*') { $targetTab = $t; break } }
if ($targetTab) {
  $targetTab.GetCurrentPattern([System.Windows.Automation.SelectionItemPattern]::Pattern).Select()
  Write-Output 'untitled11 selected'
  Start-Sleep -Milliseconds 1000
} else { Write-Output 'untitled11 tab not found' }

function Find-ByName($type, $name) {
  $cond = New-Object System.Windows.Automation.PropertyCondition(
    [System.Windows.Automation.AutomationElement]::ControlTypeProperty, $type)
  $els = $root.FindAll([System.Windows.Automation.TreeScope]::Descendants, $cond)
  foreach ($e in $els) { if ($e.Current.Name -eq $name) { return $e } }
  return $null
}
$rt = Find-ByName ([System.Windows.Automation.ControlType]::Button) 'Runtime'
if ($rt) {
  try { $rt.GetCurrentPattern([System.Windows.Automation.ExpandCollapsePattern]::Pattern).Expand() } catch {}
  Start-Sleep -Milliseconds 700
  $m = Find-ByName ([System.Windows.Automation.ControlType]::MenuItem) 'Disconnect and delete runtime'
  if ($m) {
    $m.GetCurrentPattern([System.Windows.Automation.InvokePattern]::Pattern).Invoke()
    Write-Output 'disconnect invoked'
    Start-Sleep -Milliseconds 800
    $y = Find-ByName ([System.Windows.Automation.ControlType]::Button) 'Yes'
    if ($y) {
      $y.GetCurrentPattern([System.Windows.Automation.InvokePattern]::Pattern).Invoke()
      Write-Output 'yes invoked'
    }
  } else { Write-Output 'disconnect item not found' }
} else { Write-Output 'runtime button not found' }
