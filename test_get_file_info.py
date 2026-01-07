from functions.get_file_info import get_file_info


def test(title, result):
    print(f"Result for {title} directory:")
    if result.startswith("Error:"):
        print(f"    {result}")
        return
    for line in result.splitlines():
        print(f"    {line}")


if __name__ == "__main__":
    test("current", get_file_info("calculator", "."))
    print()

    test("pkg", get_file_info("calculator", "pkg"))
    print()

    test("/bin", get_file_info("calculator", "/bin"))
    print()

    test("../", get_file_info("calculator", "../"))
    print()
