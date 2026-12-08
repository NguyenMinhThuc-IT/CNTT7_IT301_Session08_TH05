"""Chương trình menu dòng lệnh bảng thông báo Tiki. Chạy: python main.py"""
from thong_bao import make_feed, push, latest, notice_at, bench_front, bench_index

FRONT_SIZES = (10000, 20000, 40000)
INDEX_SIZES = (2000, 4000, 8000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== TIKI - THÔNG BÁO ĐƠN HÀNG =====")
    print("1. Xem các thông báo mới nhất")
    print("2. Thêm thông báo")
    print("3. Xem thông báo theo thứ tự")
    print("4. Đo so sánh với list")
    print("5. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    feed = make_feed()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            k_text = input("Số thông báo: ")
            try:
                notices = latest(feed, k_text)
                for idx, text in enumerate(notices, start=1):
                    print(f"{idx}. {text}")
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "2":
            raw_text = input("Nội dung: ")
            try:
                push(feed, raw_text)
                print(f"Đã thêm. Có {feed.size} thông báo.")
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "3":
            i_text = input("Thứ tự: ")
            try:
                text = notice_at(feed, i_text)
                print(text)
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "4":
            print("1. Thêm vào đầu  2. Đọc theo vị trí")
            sub_choice = input("Chọn phép đo: ").strip()
            if sub_choice == "1":
                print("n | list (ms) | danh sách liên kết (ms)")
                for n, ms_list, ms_linked in bench_front(FRONT_SIZES):
                    print(f"{n} | {ms_list:.2f} | {ms_linked:.2f}")
            elif sub_choice == "2":
                print("n | list (ms) | danh sách liên kết (ms)")
                for n, ms_list, ms_linked in bench_index(INDEX_SIZES):
                    print(f"{n} | {ms_list:.2f} | {ms_linked:.2f}")
            else:
                print("Lựa chọn không hợp lệ.")

        elif choice == "5":
            print("Cảm ơn bạn đã mua sắm trên Tiki!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()