set udid to "00008150-00022CCC220A401C"
set r to display dialog "Pega coordenadas (lat, long) de Google Maps:" default answer "48.858370, 2.294481" buttons {"Quitar ubicación falsa", "Poner"} default button "Poner" with title "Ubicación iPhone"
if button returned of r is "Quitar ubicación falsa" then
	do shell script "xcrun devicectl device simulate location clear --device " & udid
	display notification "Ubicación real restaurada" with title "Ubicación iPhone"
	return
end if
set t to text returned of r
set AppleScript's text item delimiters to ","
set lat to my trim(text item 1 of t)
set lon to my trim(text item 2 of t)
set AppleScript's text item delimiters to ""
do shell script "xcrun devicectl device simulate location coordinate --device " & udid & " --latitude=" & lat & " --longitude=" & lon
display notification ("Puesta en " & lat & ", " & lon & ". Ya puedes desenchufar.") with title "Ubicación iPhone"
on trim(s)
	return do shell script "echo " & quoted form of s & " | tr -d ' '"
end trim
