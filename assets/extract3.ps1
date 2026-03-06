$c = [IO.File]::ReadAllText('C:\Users\Asus\Desktop\SmartBear\SmartBear\www.insourceitsolutions.in\assets\index-BzeXcwCQ.js')
$patterns = @('tel:', 'Address', 'Pune', 'Maharashtra', '9075271545')
foreach($p in $patterns) {
    "Searching for: $p" | Out-File 'C:\Users\Asus\Desktop\SmartBear\SmartBear\www.insourceitsolutions.in\assets\debug_final.txt' -Append
    $matches = [regex]::Matches($c, $p)
    foreach($m in $matches) {
        $start = [Math]::Max(0, $m.Index - 100)
        $len = [Math]::Min(300, $c.Length - $start)
        $c.Substring($start, $len) | Out-File 'C:\Users\Asus\Desktop\SmartBear\SmartBear\www.insourceitsolutions.in\assets\debug_final.txt' -Append
        "---" | Out-File 'C:\Users\Asus\Desktop\SmartBear\SmartBear\www.insourceitsolutions.in\assets\debug_final.txt' -Append
    }
}
