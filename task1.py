import os
import shutil
import argparse


def copy_and_sort_files(src_dir, dest_dir):
    """Рекурсивно обходить директорію та копіює файли за розширеннями."""
    try:
        for item in os.listdir(src_dir):
            item_path = os.path.join(src_dir, item)

            # Якщо це папка — рекурсія
            if os.path.isdir(item_path):
                copy_and_sort_files(item_path, dest_dir)

            # Якщо це файл — копіюємо
            else:
                ext = os.path.splitext(item)[1].lower().strip('.')

                # Якщо немає розширення
                if not ext:
                    ext = "no_extension"

                target_dir = os.path.join(dest_dir, ext)
                os.makedirs(target_dir, exist_ok=True)

                shutil.copy2(item_path, target_dir)
                print(f"[OK] Скопійовано: {item} → {target_dir}")

    except Exception as e:
        print(f"[ERROR] {e}")


def main():
    parser = argparse.ArgumentParser(description="Рекурсивне сортування файлів.")
    parser.add_argument("source", help="Папка з файлами для копіювання")
    parser.add_argument("output", nargs="?", default="dist", help="Папка призначення (за замовчуванням dist)")

    args = parser.parse_args()

    src_dir = args.source
    dest_dir = args.output

    # Перевірка існування вихідної папки
    if not os.path.isdir(src_dir):
        print(f"[ERROR] Папка '{src_dir}' не існує.")
        return

    # Створити dist, якщо немає
    os.makedirs(dest_dir, exist_ok=True)

    print(f"🔍 Скануємо: {src_dir}")
    print(f"📁 Копіюємо у: {dest_dir}")

    copy_and_sort_files(src_dir, dest_dir)

    print("\n✅ Готово! Файли відсортовано.")


if __name__ == "__main__":
    main()
