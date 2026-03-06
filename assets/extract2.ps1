$c = [IO.File]::ReadAllText('C:\Users\Asus\Desktop\SmartBear\SmartBear\www.insourceitsolutions.in\assets\index-BzeXcwCQ.js')
$i = $c.IndexOf('MUMBAI:')
if($i -ge 0){ 
    $c.Substring($i, 1000) | Out-File 'C:\Users\Asus\Desktop\SmartBear\SmartBear\www.insourceitsolutions.in\assets\debug_addr2.txt' -Encoding utf8
}
