def xor_data(data, gamma):
    if len(data) != len(gamma):
        raise ValueError("Дані та гама повинні мати однакову довжину")
    return bytes(a ^ b for a, b in zip(data, gamma))


def generate_gamma(length, seed, a=5, c=3):
    gamma = []
    x = seed
    for i in range(length):
        x = (a * x + c) % 256
        gamma.append(x)
    return bytes(gamma)


def stream_cipher(data, seed):
    gamma = generate_gamma(len(data), seed)
    return xor_data(data, gamma)


def recover_key(text, ciphertext):
    return xor_data(text, ciphertext)


def to_hex(data):
    return data.hex().upper()


def control_examples():
    print("1:", to_hex(xor_data(b"SAFE", b"KEY1")))
    print("2:", to_hex(stream_cipher(b"DATA", 10)))
    key = recover_key(b"PASS", bytes.fromhex("1C0E181A"))
    print("3а:", to_hex(key))
    print("3б:", key.decode("ascii"))


def main():
    while True:
        print("\n1 - Базове XOR-гамування (шифрування)")
        print("2 - Базове XOR-гамування (розшифрування)")
        print("3 - Потокове шифрування з ГПВЧ (ЛКГ)")
        print("4 - Потокове розшифрування з ГПВЧ (ЛКГ)")
        print("5 - Криптоаналіз XOR (відновлення ключа)")
        print("6 - Перевірити контрольні приклади лабораторної")
        print("0 - Вихід")
        choice = input("Ваш вибір: ").strip()

        try:
            if choice == "0":
                break
            elif choice in ("1", "2"):
                if choice == "1":
                    data = input("Введіть ASCII-текст: ").encode("ascii")
                else:
                    data = bytes.fromhex(input("Введіть HEX-шифротекст: "))
                key = input("Введіть ASCII-ключ: ").encode("ascii")
                result = xor_data(data, key)
                print("HEX:", to_hex(result))
                if choice == "2":
                    print("Текст:", result.decode("ascii", errors="replace"))
            elif choice in ("3", "4"):
                if choice == "3":
                    data = input("Введіть ASCII-текст: ").encode("ascii")
                else:
                    data = bytes.fromhex(input("Введіть HEX-шифротекст: "))
                seed = int(input("Початкове значення X[0]: "))
                if not 0 <= seed <= 255:
                    raise ValueError("X[0] має бути від 0 до 255")
                result = stream_cipher(data, seed)
                print("Гама HEX:", to_hex(generate_gamma(len(data), seed)))
                print("HEX:", to_hex(result))
                if choice == "4":
                    print("Текст:", result.decode("ascii", errors="replace"))
            elif choice == "5":
                text = input("Відомий ASCII-текст: ").encode("ascii")
                ciphertext = bytes.fromhex(input("HEX-шифротекст: "))
                key = recover_key(text, ciphertext)
                print("Ключ HEX:", to_hex(key))
                print("Ключ ASCII:", key.decode("ascii", errors="replace"))
            elif choice == "6":
                control_examples()
            else:
                print("Такого пункту меню немає")
        except ValueError as error:
            print("Помилка:", error)


if __name__ == "__main__":
    main()
