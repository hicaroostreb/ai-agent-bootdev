from functions.get_file_content import get_file_content


def show_full(title, content):
    print(f"Result for {title}:")
    print(content)


if __name__ == "__main__":
    # lorem: pode imprimir só resumo
    lorem = get_file_content("calculator", "lorem.txt")
    print("Result for lorem.txt:")
    if lorem.startswith("Error:"):
        print(f"    {lorem}")
    else:
        print(f"    length={len(lorem)}")
        print(f"    tail={lorem[-120:]}")
    print()

    # ESTES DOIS precisam sair completos pra aparecer "def main():" etc
    show_full("main.py", get_file_content("calculator", "main.py"))
    print()

    show_full("pkg/calculator.py", get_file_content("calculator", "pkg/calculator.py"))
    print()

    # erros: só imprimir o retorno já basta (precisa conter "Error:")
    show_full("/bin/cat", get_file_content("calculator", "/bin/cat"))
    print()

    show_full(
        "pkg/does_not_exist.py", get_file_content("calculator", "pkg/does_not_exist.py")
    )
    print()
