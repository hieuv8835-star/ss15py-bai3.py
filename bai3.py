# ==========================
# SKYBOOKING SYSTEM
# ==========================

# Global Variables
available_seats = 50
flight_revenue = 0.0

# Constant
BASE_PRICE = 2000.0
MAX_SEATS = 50


def calculate_ticket_cost(ticket_quantity, ticket_class):
    """
    Calculate total booking cost.

    Parameters:
        ticket_quantity (int):
            Number of tickets.

        ticket_class (int):
            1 = Economy
            2 = Business

    Returns:
        float:
            Final amount including airport service fee.
    """

    if ticket_class == 1:
        ticket_price = BASE_PRICE
    else:
        ticket_price = BASE_PRICE * 1.5

    subtotal = ticket_quantity * ticket_price

    service_fee = subtotal * 0.05

    final_total = subtotal + service_fee

    return final_total


def process_booking(ticket_quantity, total_amount):
    """
    Process booking transaction.

    Parameters:
        ticket_quantity (int)
        total_amount (float)

    Returns:
        bool
    """

    global available_seats
    global flight_revenue

    if ticket_quantity > available_seats:
        print(
            f"Rất tiếc, chuyến bay chỉ còn "
            f"{available_seats} chỗ trống."
        )
        return False

    available_seats -= ticket_quantity
    flight_revenue += total_amount

    return True


def cancel_booking(ticket_quantity):
    """
    Cancel tickets and refund customer.

    Parameters:
        ticket_quantity (int)

    Returns:
        float:
            Refund amount
    """

    global available_seats
    global flight_revenue

    if available_seats + ticket_quantity > MAX_SEATS:
        print(
            "Lỗi: Số lượng vé hủy vượt quá "
            "số vé đã bán ra."
        )
        return None

    refund_amount = ticket_quantity * BASE_PRICE * 0.8

    available_seats += ticket_quantity
    flight_revenue -= refund_amount

    return refund_amount


def display_flight_report():
    """
    Display flight status report.

    Report includes:
    - Maximum capacity
    - Reserved seats
    - Available seats
    - Total flight revenue

    Returns:
        None
    """

    booked_seats = MAX_SEATS - available_seats

    print("\n--- TÌNH TRẠNG CHUYẾN BAY VN2026 ---")
    print(f"Sức chứa tối đa: {MAX_SEATS}")
    print(f"Ghế đã đặt: {booked_seats}")
    print(f"Ghế trống: {available_seats}")
    print(f"Tổng doanh thu hiện tại: ${flight_revenue:.2f}")


def main():

    while True:

        print("\n============= SKYBOOKING SYSTEM =============")
        print("Chuyến bay: VN2026 | Khởi hành: Hà Nội")
        print("1. Đặt vé máy bay")
        print("2. Hủy vé & Hoàn tiền")
        print("3. Xem tình trạng chuyến bay")
        print("4. Đóng hệ thống")
        print("=============================================")

        choice = input("Chọn chức năng (1-4): ")

        # ======================
        # BOOK TICKET
        # ======================
        if choice == "1":

            print("\n--- ĐẶT VÉ MÁY BAY ---")

            try:

                ticket_quantity = int(
                    input("Nhập số lượng vé: ")
                )

                if ticket_quantity <= 0:
                    print("Số lượng vé phải lớn hơn 0.")
                    continue

                ticket_class = int(
                    input(
                        "Chọn hạng vé "
                        "(1: Economy, 2: Business): "
                    )
                )

                if ticket_class not in [1, 2]:
                    print("Hạng vé không hợp lệ.")
                    continue

                total_amount = calculate_ticket_cost(
                    ticket_quantity,
                    ticket_class
                )

                if process_booking(
                        ticket_quantity,
                        total_amount
                ):

                    if ticket_class == 1:
                        class_name = "Economy"
                        ticket_price = BASE_PRICE
                    else:
                        class_name = "Business"
                        ticket_price = BASE_PRICE * 1.5

                    subtotal = (
                        ticket_quantity * ticket_price
                    )

                    service_fee = subtotal * 0.05

                    print("\n-> Xác nhận đặt chỗ:")
                    print(
                        f"Số lượng: {ticket_quantity} "
                        f"| Hạng: {class_name}"
                    )
                    print(f"Tạm tính: ${subtotal}")
                    print(
                        f"Phí dịch vụ (5%): "
                        f"${service_fee}"
                    )
                    print(
                        f"Tổng thanh toán: "
                        f"${total_amount}"
                    )

                    print(
                        f"Đặt vé thành công! "
                        f"Ghế trống còn lại: "
                        f"{available_seats}"
                    )

            except ValueError:
                print("Dữ liệu nhập không hợp lệ.")

        # ======================
        # CANCEL TICKET
        # ======================
        elif choice == "2":

            print("\n--- HỦY VÉ & HOÀN TIỀN ---")

            try:

                ticket_quantity = int(
                    input(
                        "Nhập số lượng vé muốn hủy: "
                    )
                )

                if ticket_quantity <= 0:
                    print("Số lượng vé phải lớn hơn 0.")
                    continue

                refund = cancel_booking(
                    ticket_quantity
                )

                if refund is not None:

                    print(
                        "Hủy vé thành công. "
                        f"Hệ thống đã hoàn lại: "
                        f"${refund:.2f}"
                    )

                    print(
                        f"Ghế trống hiện tại: "
                        f"{available_seats}"
                    )

            except ValueError:
                print("Dữ liệu nhập không hợp lệ.")

        # ======================
        # REPORT
        # ======================
        elif choice == "3":
            display_flight_report()

        # ======================
        # EXIT
        # ======================
        elif choice == "4":

            print(
                "\nKết thúc phiên làm việc."
            )

            print(
                "Cảm ơn bạn đã sử dụng "
                "SkyBooking System!"
            )

            break

        else:
            print("Lựa chọn không hợp lệ.")


if __name__ == "__main__":
    main()