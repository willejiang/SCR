Add-Type @'
using System;
using System.Runtime.InteropServices;
public class W {
  [DllImport("user32.dll")] public static extern bool ShowWindow(IntPtr h, int n);
  [DllImport("user32.dll")] public static extern bool SetForegroundWindow(IntPtr h);
  [DllImport("user32.dll")] public static extern bool SetWindowPos(IntPtr h, IntPtr a, int x, int y, int cx, int cy, uint f);
}
'@
Add-Type -AssemblyName UIAutomationClient
Add-Type -AssemblyName UIAutomationTypes

$dsh = Get-Process 'DeepSeek Harness' -ErrorAction SilentlyContinue | Select-Object -First 1
if ($dsh) { [W]::ShowWindow($dsh.MainWindowHandle, 6) | Out-Null }
$edge = Get-Process msedge | Where-Object { $_.MainWindowTitle -like '*Untitled11*' } | Select-Object -First 1
[W]::ShowWindow($edge.MainWindowHandle, 3) | Out-Null
[W]::SetWindowPos($edge.MainWindowHandle, [IntPtr](-1), 0, 0, 0, 0, 3) | Out-Null
[W]::SetForegroundWindow($edge.MainWindowHandle) | Out-Null
Start-Sleep -Milliseconds 800

$root = [System.Windows.Automation.AutomationElement]::FromHandle($edge.MainWindowHandle)

function Find-ByName($type, $name) {
  $cond = New-Object System.Windows.Automation.PropertyCondition(
    [System.Windows.Automation.AutomationElement]::ControlTypeProperty, $type)
  $els = $root.FindAll([System.Windows.Automation.TreeScope]::Descendants, $cond)
  foreach ($e in $els) { if ($e.Current.Name -eq $name) { return $e } }
  return $null
}

$rt = Find-ByName ([System.Windows.Automation.ControlType]::Button) 'Runtime'
if (-not $rt) { Write-Output 'runtime button not found'; exit 1 }
$rt.GetCurrentPattern([System.Windows.Automation.ExpandCollapsePattern]::Pattern).Expand()
Write-Output 'expanded'
Start-Sleep -Milliseconds 700
$m = Find-ByName ([System.Windows.Automation.ControlType]::MenuItem) 'Change runtime type'
if (-not $m) { Write-Output 'change item not found'; exit 2 }
$m.GetCurrentPattern([System.Windows.Automation.InvokePattern]::Pattern).Invoke()
Write-Output 'dialog opened'
Start-Sleep -Milliseconds 900
$r = Find-ByName ([System.Windows.Automation.ControlType]::RadioButton) 'G4 GPU'
if (-not $r) { Write-Output 'G4 radio not found'; exit 3 }
$r.GetCurrentPattern([System.Windows.Automation.SelectionItemPattern]::Pattern).Select()
Write-Output 'selected G4'
Start-Sleep -Milliseconds 500
$s = Find-ByName ([System.Windows.Automation.ControlType]::Button) 'Save'
if (-not $s) { Write-Output 'save not found'; exit 4 }
$s.GetCurrentPattern([System.Windows.Automation.InvokePattern]::Pattern).Invoke()
Write-Output 'save invoked'
Start-Sleep -Milliseconds 800
$y = Find-ByName ([System.Windows.Automation.ControlType]::Button) 'Yes'
if ($y) {
  $y.GetCurrentPattern([System.Windows.Automation.InvokePattern]::Pattern).Invoke()
  Write-Output 'yes invoked'
}
