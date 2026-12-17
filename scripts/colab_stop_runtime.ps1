Add-Type @'
using System;
using System.Runtime.InteropServices;
public class WS {
  [DllImport("user32.dll")] public static extern bool ShowWindow(IntPtr h, int n);
  [DllImport("user32.dll")] public static extern bool SetForegroundWindow(IntPtr h);
  [DllImport("user32.dll")] public static extern bool SetWindowPos(IntPtr h, IntPtr a, int x, int y, int cx, int cy, uint f);
}
'@
Add-Type -AssemblyName UIAutomationClient
Add-Type -AssemblyName UIAutomationTypes
$dsh = Get-Process 'DeepSeek Harness' -ErrorAction SilentlyContinue | Select-Object -First 1
if ($dsh) { [WS]::ShowWindow($dsh.MainWindowHandle, 6) | Out-Null }
$edge = Get-Process msedge | Where-Object { $_.MainWindowTitle -like '*Untitled11*' } | Select-Object -First 1
[WS]::ShowWindow($edge.MainWindowHandle, 3) | Out-Null
[WS]::SetWindowPos($edge.MainWindowHandle, [IntPtr](-1), 0, 0, 0, 0, 3) | Out-Null
[WS]::SetForegroundWindow($edge.MainWindowHandle) | Out-Null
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
}
