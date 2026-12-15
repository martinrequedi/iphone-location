import SwiftUI
import MapKit

@main
struct UbicacionFalsaApp: App {
    var body: some Scene { WindowGroup { ContentView() } }
}

struct ContentView: View {
    @AppStorage("mac") private var mac = "MacBook-Air-de-Martin.local"
    @State private var camara: MapCameraPosition = .region(MKCoordinateRegion(
        center: CLLocationCoordinate2D(latitude: 40.4168, longitude: -3.7038),
        span: MKCoordinateSpan(latitudeDelta: 0.2, longitudeDelta: 0.2)))
    @State private var punto: CLLocationCoordinate2D?
    @State private var busqueda = ""
    @State private var estado = "Toca el mapa para elegir un punto"
    @State private var ocupado = false
    @State private var ajustes = false

    var body: some View {
        NavigationStack {
            VStack(spacing: 0) {
                HStack {
                    TextField("Buscar sitio o pegar «lat, long»", text: $busqueda)
                        .textFieldStyle(.roundedBorder)
                        .submitLabel(.search)
                        .onSubmit { Task { await buscar() } }
                }
                .padding(8)
                MapReader { proxy in
                    Map(position: $camara) {
                        if let p = punto { Marker("Aquí", coordinate: p).tint(.red) }
                    }
                    .onTapGesture { pos in
                        if let c = proxy.convert(pos, from: .local) {
                            punto = c
                            estado = String(format: "%.5f, %.5f", c.latitude, c.longitude)
                        }
                    }
                }
                VStack(spacing: 8) {
                    Text(estado).font(.footnote).multilineTextAlignment(.center)
                    HStack {
                        Button { Task { await enviar("/poner") } } label: {
                            Label("Poner aquí", systemImage: "mappin.and.ellipse").frame(maxWidth: .infinity)
                        }
                        .buttonStyle(.borderedProminent)
                        .disabled(punto == nil || ocupado)
                        Button(role: .destructive) { Task { await enviar("/quitar") } } label: {
                            Label("Quitar", systemImage: "xmark.circle").frame(maxWidth: .infinity)
                        }
                        .buttonStyle(.bordered)
                        .disabled(ocupado)
                    }
                    if ocupado { ProgressView() }
                }
                .padding()
            }
            .navigationTitle("Ubicación")
            .navigationBarTitleDisplayMode(.inline)
            .toolbar {
                Button { ajustes = true } label: { Image(systemName: "gear") }
            }
            .alert("Dirección del Mac", isPresented: $ajustes) {
                TextField("Mac", text: $mac)
                    .textInputAutocapitalization(.never).autocorrectionDisabled()
                Button("OK") {}
            }
        }
    }

    func buscar() async {
        let partes = busqueda.split(separator: ",").map { Double($0.trimmingCharacters(in: .whitespaces)) }
        if partes.count == 2, let la = partes[0], let lo = partes[1] {
            elegir(CLLocationCoordinate2D(latitude: la, longitude: lo)); return
        }
        let req = MKLocalSearch.Request()
        req.naturalLanguageQuery = busqueda
        if let r = try? await MKLocalSearch(request: req).start(), let item = r.mapItems.first {
            elegir(item.placemark.coordinate)
        } else { estado = "No encontrado" }
    }

    func elegir(_ c: CLLocationCoordinate2D) {
        punto = c
        camara = .region(MKCoordinateRegion(center: c, span: MKCoordinateSpan(latitudeDelta: 0.02, longitudeDelta: 0.02)))
        estado = String(format: "%.5f, %.5f", c.latitude, c.longitude)
    }

    func enviar(_ ruta: String) async {
        ocupado = true; defer { ocupado = false }
        estado = "Hablando con el Mac…"
        guard let url = URL(string: "http://\(mac):8765\(ruta)") else { estado = "Dirección del Mac mal"; return }
        var req = URLRequest(url: url, timeoutInterval: 70)
        req.httpMethod = "POST"
        req.setValue("application/json", forHTTPHeaderField: "Content-Type")
        if ruta == "/poner", let p = punto {
            req.httpBody = try? JSONSerialization.data(withJSONObject: ["lat": p.latitude, "lon": p.longitude])
        }
        do {
            let (data, _) = try await URLSession.shared.data(for: req)
            let j = (try? JSONSerialization.jsonObject(with: data)) as? [String: Any]
            if j?["ok"] as? Bool == true {
                estado = ruta == "/poner" ? "✅ Ubicación puesta" : "✅ Ubicación real restaurada"
            } else {
                estado = "❌ El Mac no pudo: \(j?["msg"] as? String ?? "error")"
            }
        } catch {
            estado = "❌ No llego al Mac (\(error.localizedDescription)). ¿Mac encendido y en la misma red?"
        }
    }
}
