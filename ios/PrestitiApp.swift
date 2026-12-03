import SwiftUI

struct Prestito: Identifiable, Codable {
    var id = UUID()
    var cosa: String
    var aChi: String
    var entro: String
    var restituito: Bool = false
}

final class PrestitiStore: ObservableObject {
    @Published var prestiti: [Prestito] = []
    private var url: URL {
        FileManager.default.urls(for: .documentDirectory, in: .userDomainMask)[0]
            .appendingPathComponent("prestiti.json")
    }
    init() { load() }
    func load() {
        guard let d = try? Data(contentsOf: url),
              let v = try? JSONDecoder().decode([Prestito].self, from: d) else { return }
        prestiti = v
    }
    func save() {
        if let d = try? JSONEncoder().encode(prestiti) { try? d.write(to: url) }
    }
}

@main
struct PrestitiApp: App {
    var body: some Scene {
        WindowGroup {
            ContentView()
        }
    }
}

struct ContentView: View {
    @StateObject private var store = PrestitiStore()
    @State private var cosa = ""
    @State private var aChi = ""
    @State private var entro = ""
    var body: some View {
        NavigationView {
            VStack {
                List {
                    ForEach(store.prestiti) { p in
                        HStack {
                            VStack(alignment: .leading) {
                                Text("\(p.cosa) → \(p.aChi)").font(.headline)
                                Text("entro \(p.entro.isEmpty ? "-" : p.entro)").font(.caption)
                            }
                            Spacer()
                            if p.restituito {
                                Text("✓").foregroundColor(.green)
                            } else {
                                Button("OK") {
                                    if let i = store.prestiti.firstIndex(where: { $0.id == p.id }) {
                                        store.prestiti[i].restituito = true
                                        store.save()
                                    }
                                }
                            }
                        }
                    }
                    .onDelete { idx in store.prestiti.remove(atOffsets: idx); store.save() }
                }
                HStack {
                    TextField("Cosa", text: $cosa)
                    TextField("A chi", text: $aChi)
                    Button("Presta") {
                        guard !cosa.isEmpty, !aChi.isEmpty else { return }
                        store.prestiti.append(Prestito(cosa: cosa, aChi: aChi, entro: entro))
                        store.save()
                        cosa = ""; aChi = ""
                    }
                }.padding()
                TextField("Entro AAAA-MM-GG", text: $entro).padding([.leading, .trailing, .bottom])
            }
            .navigationTitle("Cose prestate")
        }
    }
}
