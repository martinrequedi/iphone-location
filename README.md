# iPhone Location

Set a fake GPS location on my iPhone from the iPhone itself. A small SwiftUI app lets you pick a point on a map (or paste "lat, long") and asks a Python server on the Mac to apply it with `xcrun devicectl`. There's also a one-click AppleScript button for when the phone is plugged in.

Status: on hold since December 2026. It works over USB; doing it over Wi-Fi without the Mac isn't possible.

## How it works

- `ios/`: the "Ubicación" app (SwiftUI + MapKit). Search a place or tap the map, then "Poner aquí" (set) or "Quitar" (clear). The Mac's address is set from the gear button.
- `mac/servidor.py`: HTTP server on port 8765 with `POST /poner` (`{"lat": .., "lon": ..}`) and `POST /quitar`. It runs `devicectl device simulate location` against the phone.
- `ubicacion.applescript`: desktop button that asks for coordinates and sets or clears the location directly.

The iPhone's UDID is hardcoded in `servidor.py` and the AppleScript; change it to yours.

## Usage

```
python3 mac/servidor.py
cd ios && xcodegen && open UbicacionFalsa.xcodeproj
```

Build the app to the phone from Xcode (a free Apple ID works, but the install expires after 7 days). Mac and iPhone need to be on the same network.

## Built with

Swift, SwiftUI, MapKit, Python, AppleScript, Xcode's devicectl.
