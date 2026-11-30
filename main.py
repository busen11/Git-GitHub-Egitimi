"""Git eğitiminde sürüm kontrolü için kullanılan basit görev listesi."""


def add_task(tasks: list[str], task: str) -> bool:
    """Boş olmayan görevi listeye ekler. Eklendiyse True döndürür."""
    task = task.strip()
    if not task:
        return False
    tasks.append(task)
    return True


def show_tasks(tasks: list[str]) -> None:
    """Görevleri numaralandırarak ekrana yazdırır."""
    if not tasks:
        print("Henüz görev yok.")
        return
    for index, task in enumerate(tasks, start=1):
        print(f"{index}. {task}")


def main() -> None:
    tasks: list[str] = []
    print("Mini Görev Listesi — Git eğitim projesi")
    while True:
        print("\n1) Görev ekle  2) Görevleri göster  0) Çıkış")
        choice = input("Seçiminiz: ").strip()
        if choice == "1":
            task = input("Görev: ")
            if add_task(tasks, task):
                print("Görev eklendi.")
            else:
                print("Boş görev eklenemez.")
        elif choice == "2":
            show_tasks(tasks)
        elif choice == "0":
            print("Görüşmek üzere!")
            break
        else:
            print("Geçersiz seçim. 1, 2 veya 0 girin.")


if __name__ == "__main__":
    main()
