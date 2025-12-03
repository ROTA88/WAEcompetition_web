from igc_reader import IGCReader

def load_igc(path):
    reader = IGCReader(path)
    track = reader.parse()
    return track

if __name__ == "__main__":
    file = "meu_voo.igc"
    dados = load_igc(file)
    print(f"Pontos carregados: {len(dados)}")

    for p in dados[:5]:  # Mostra alguns
        print(p)
