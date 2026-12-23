"""Chương trình menu dòng lệnh thứ tự lên máy bay Vietjet Air. Chạy: python main.py"""
from len_may_bay import make_passengers, check_in, boarding_order, board


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== VIETJET AIR - THỨ TỰ LÊN MÁY BAY =====")
    print("1. Xem thứ tự lên máy bay")
    print("2. Check-in hành khách")
    print("3. Mời khách lên máy bay")
    print("4. Thoát")


def main():
    """Vòng lặp menu; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    passengers = make_passengers()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-4): ").strip()
        try:
            if choice == "1":
                order = boarding_order(passengers)
                if not order:
                    print("Không còn khách chờ")
                else:
                    for i in range(len(order)):
                        ticket, group, seat = order[i]
                        print(f"{i + 1}. {ticket} | {group} | ghế {seat}")
            elif choice == "2":
                ticket = input("Mã vé: ")
                group = input("Nhóm (Hỗ trợ đặc biệt / SkyBoss / Thường): ")
                seat = input("Ghế: ")
                ticket = check_in(passengers, ticket, group, seat)
                print("Đã check-in " + ticket)
            elif choice == "3":
                k = input("Số khách mời: ")
                tickets = board(passengers, k)
                print("Mời lên máy bay: " + ", ".join(tickets))
            elif choice == "4":
                print(f"Còn {len(passengers)} khách chờ. Tạm biệt!")
                break
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.")
        except ValueError as error:
            print("Lỗi: " + str(error))


if __name__ == "__main__":
    main()
