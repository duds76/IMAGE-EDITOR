from PIL import Image
from filters import apply_grayscale, apply_sepia, apply_negative

def main():
    print("=== Editor de Imagens ===")
    path = input("Digite o caminho da imagem (ex: assets/foto.jpg): ").strip()
    try:
        img = Image.open(path)
    except Exception as e:
        print(f"[Erro] Não foi possível abrir a imagem: {e}")
        return

    print("Escolha um filtro:")
    print("1 - Preto e Branco")
    print("2 - Sépia")
    print("3 - Negativo")
    choice = input("Opção: ").strip()

    if choice == "1":
        edited = apply_grayscale(img)
    elif choice == "2":
        edited = apply_sepia(img)
    elif choice == "3":
        edited = apply_negative(img)
    else:
        print("[Erro] Opção inválida.")
        return

    output_path = input("Salvar como (ex: assets/editada.jpg): ").strip()
    edited.save(output_path)
    print(f"[✔] Imagem salva em {output_path}")

if __name__ == "__main__":
    main()