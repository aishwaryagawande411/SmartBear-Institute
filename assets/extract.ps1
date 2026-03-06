$c = [IO.File]::ReadAllText('C:\Users\Asus\Desktop\SmartBear\SmartBear\www.insourceitsolutions.in\assets\index-BzeXcwCQ.js')
$i = $c.IndexOf('Lord Balaji Temple')
if($i -ge 0){ 
    $c.Substring($i, 500) | Out-File 'C:\Users\Asus\Desktop\SmartBear\SmartBear\www.insourceitsolutions.in\assets\debug_out.txt' -Encoding utf8
}
$i2 = $c.IndexOf('8908130915')
if($i2 -ge 0){
    $c.Substring($i2 - 20, 100) | Out-File 'C:\Users\Asus\Desktop\SmartBear\SmartBear\www.insourceitsolutions.in\assets\debug_out2.txt' -Encoding utf8
}
