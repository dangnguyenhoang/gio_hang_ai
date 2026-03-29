"""Các hàm thao tác với giỏ hàng: thêm, sửa, xóa sản phẩm."""

from typing import Any, Optional


def add_product(
    cart: list[dict[str, Any]],
    name: str,
    price: float,
    quantity: int,
) -> None:
    """Thêm một dòng sản phẩm vào giỏ."""
    cart.append(
        {
            "ten": name.strip(),
            "gia": float(price),
            "so_luong": int(quantity),
        }
    )


def update_product(
    cart: list[dict[str, Any]],
    index: int,
    name: Optional[str] = None,
    price: Optional[float] = None,
    quantity: Optional[int] = None,
) -> bool:
    """
    Sửa sản phẩm tại vị trí index (0-based).
    Chỉ cập nhật các trường được truyền vào (không None).
    Trả về True nếu thành công, False nếu index không hợp lệ.
    """
    if not (0 <= index < len(cart)):
        return False
    item = cart[index]
    if name is not None:
        item["ten"] = name.strip()
    if price is not None:
        item["gia"] = float(price)
    if quantity is not None:
        item["so_luong"] = int(quantity)
    return True


def delete_product(cart: list[dict[str, Any]], index: int) -> bool:
    """
    Xóa sản phẩm tại vị trí index (0-based).
    Trả về True nếu thành công, False nếu index không hợp lệ.
    """
    if not (0 <= index < len(cart)):
        return False
    cart.pop(index)
    return True


def cart_total(cart: list[dict[str, Any]]) -> float:
    """Tổng tiền của toàn bộ giỏ hàng."""
    return sum(item["gia"] * item["so_luong"] for item in cart)
