
def simulate_request(check_access):
    # Допустим, после обработки URL сервер выбрал документ вне публичной папки.
    document = {"public": False, "text": "Учебный закрытый документ"}
    if check_access and not document["public"]:
        return 403, "Доступ запрещён"
    return 200, document["text"]


def main():
    print("Учебный запрос: GET /demo/document")
    for mode, check_access in [("Уязвимая модель", False), ("Защищённая модель", True)]:
        status, body = simulate_request(check_access)
        print(f"{mode}: HTTP {status} — {body}")
        if status == 200 and body == "Учебный закрытый документ":
            print("Потенциальная утечка: клиент получил закрытый документ.")


if __name__ == "__main__":
    main()