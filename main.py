"""Chạy chương trình quản lý giỏ hàng."""

import utils


def hien_thi_gio_hang(cart: list) -> None:
    if not cart:
        print("\n  (Giỏ hàng đang trống)\n")
        return
    print("\n  --- Giỏ hàng ---")
    for i, item in enumerate(cart, start=1):
        thanh_tien = item["gia"] * item["so_luong"]
        print(
            f"  [{i}] {item['ten']} | "
            f"Đơn giá: {item['gia']:,.0f} | "
            f"SL: {item['so_luong']} | "
            f"Thành tiền: {thanh_tien:,.0f}"
        )
    print(f"  >>> Tổng cộng: {utils.cart_total(cart):,.0f}\n")


def nhap_so(prompt: str) -> float:
    while True:
        try:
            return float(input(prompt).strip().replace(",", ""))
        except ValueError:
            print("  Vui lòng nhập số hợp lệ.")


def nhap_so_nguyen_duong(prompt: str) -> int:
    while True:
        try:
            n = int(input(prompt).strip())
            if n > 0:
                return n
            print("  Số lượng phải là số nguyên dương.")
        except ValueError:
            print("  Vui lòng nhập số nguyên hợp lệ.")


def chon_chi_so(cart: list, hanh_dong: str) -> int | None:
    if not cart:
        print("  Giỏ hàng trống, không thể thực hiện.")
        return None
    hien_thi_gio_hang(cart)
    while True:
        try:
            i = int(input(f"  Nhập STT sản phẩm cần {hanh_dong} (1-{len(cart)}): ").strip())
            if 1 <= i <= len(cart):
                return i - 1
            print(f"  Chọn từ 1 đến {len(cart)}.")
        except ValueError:
            print("  Vui lòng nhập số nguyên.")


def main() -> None:
    cart: list = []
    while True:
        print(
            "\n========== QUẢN LÝ GIỎ HÀNG ==========\n"
            "  1. Xem giỏ hàng\n"
            "  2. Thêm sản phẩm\n"
            "  3. Sửa sản phẩm\n"
            "  4. Xóa sản phẩm\n"
            "  0. Thoát\n"
            "======================================"
        )
        lua_chon = input("Chọn chức năng: ").strip()

        if lua_chon == "1":
            hien_thi_gio_hang(cart)

        elif lua_chon == "2":
            ten = input("  Tên sản phẩm: ").strip()
            if not ten:
                print("  Tên không được để trống.")
                continue
            gia = nhap_so("  Đơn giá: ")
            if gia < 0:
                print("  Đơn giá không được âm.")
                continue
            sl = nhap_so_nguyen_duong("  Số lượng: ")
            utils.add_product(cart, ten, gia, sl)
            print("  Đã thêm vào giỏ.")

        elif lua_chon == "3":
            idx = chon_chi_so(cart, "sửa")
            if idx is None:
                continue
            print("  (Enter để giữ nguyên từng trường)")
            ten_moi = input("  Tên mới: ").strip()
            gia_str = input("  Đơn giá mới: ").strip()
            sl_str = input("  Số lượng mới: ").strip()

            kwargs = {}
            if ten_moi:
                kwargs["name"] = ten_moi
            if gia_str:
                try:
                    g = float(gia_str.replace(",", ""))
                    if g < 0:
                        print("  Đơn giá không được âm.")
                        continue
                    kwargs["price"] = g
                except ValueError:
                    print("  Đơn giá không hợp lệ.")
                    continue
            if sl_str:
                try:
                    s = int(sl_str)
                    if s <= 0:
                        print("  Số lượng phải là số nguyên dương.")
                        continue
                    kwargs["quantity"] = s
                except ValueError:
                    print("  Số lượng không hợp lệ.")
                    continue

            if not kwargs:
                print("  Không có thay đổi nào.")
                continue
            utils.update_product(cart, idx, **kwargs)
            print("  Đã cập nhật.")

        elif lua_chon == "4":
            idx = chon_chi_so(cart, "xóa")
            if idx is None:
                continue
            if utils.delete_product(cart, idx):
                print("  Đã xóa khỏi giỏ.")

        elif lua_chon == "0":
            print("Tạm biệt!")
            break

        else:
            print("  Lựa chọn không hợp lệ.")


if __name__ == "__main__":
    main()
