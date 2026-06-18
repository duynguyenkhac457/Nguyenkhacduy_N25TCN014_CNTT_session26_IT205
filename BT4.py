from abc import ABC, abstractmethod

inventory = []


class Equipment(ABC):
    @abstractmethod
    def calculate_total_damage(self):
        pass

    def __gt__(self, other):
        if not isinstance(other, Equipment):
            print("Chỉ có thể so sánh giữa các trang bị!")
            return False
        return self.calculate_total_damage() > other.calculate_total_damage()


class Weapon(Equipment):
    def __init__(self, name, base_damage, upgrade_level=0):
        if base_damage <= 0 or upgrade_level <= 0:
            raise ValueError("Giá trị phải lớn hơn 0!")
        self.name = name.title()
        self.base_damage = base_damage
        self.upgrade_level = upgrade_level

    def calculate_total_damage(self):
        return self.base_damage + self.upgrade_level * 10

    def __add__(self, other):
        if not isinstance(other, Equipment):
            raise TypeError("Chỉ có thể dung hợp giữa các trang bị!")
        new_name = f"Fusion({self.name} + {other.name})"
        new_base = self.base_damage + other.base_damage
        new_upgrade = self.upgrade_level + other.upgrade_level
        return Weapon(new_name, new_base, new_upgrade)


class MagicMixin:
    def __init__(self, magic_power):
        if magic_power <= 0:
            raise ValueError("Giá trị phải lớn hơn 0!")
        self.magic_power = magic_power

    def cast_glow(self):
        print("✨ Vũ khí phát sáng bởi ma lực!")


class MagicSword(Weapon, MagicMixin):
    def __init__(self, name, base_damage, upgrade_level, magic_power):
        Weapon.__init__(self, name, base_damage, upgrade_level)
        MagicMixin.__init__(self, magic_power)

    def calculate_total_damage(self):
        return super().calculate_total_damage() + self.magic_power


def show_inventory():
    print("\n--- KHO VŨ KHÍ CỦA NGƯỜI CHƠI ---")
    if not inventory:
        print("Kho vũ khí hiện đang trống.")
        print("Vui lòng rèn vũ khí bằng Chức năng 2 hoặc 3.")
        return
    print("STT | Tên vũ khí             | Loại        | Cấp | Sát thương tổng")
    print("-" * 70)
    for i, item in enumerate(inventory, 1):
        print(f"{i:<3} | {item.name:<20} | {item.__class__.__name__:<11} | {item.upgrade_level:<3} | {item.calculate_total_damage()}")


def forge_weapon():
    try:
        name = input("Nhập tên vũ khí: ")
        dmg = int(input("Nhập sát thương gốc: "))
        lvl = int(input("Nhập cấp cường hóa: "))
        w = Weapon(name, dmg, lvl)
        inventory.append(w)
        print(">> Rèn vũ khí vật lý thành công!")
        print(f"Tên: {w.name} | Sát thương tổng: {w.calculate_total_damage()}")
    except ValueError as e:
        print(e)


def forge_magic_sword():
    try:
        name = input("Nhập tên kiếm ma thuật: ")
        dmg = int(input("Nhập sát thương gốc: "))
        lvl = int(input("Nhập cấp cường hóa: "))
        mp = int(input("Nhập sức mạnh phép thuật: "))
        ms = MagicSword(name, dmg, lvl, mp)
        inventory.append(ms)
        print(">> Rèn kiếm ma thuật thành công!")
        print(f"Tên: {ms.name} | Sát thương tổng: {ms.calculate_total_damage()}")
    except ValueError as e:
        print(e)


def appraisal():
    print("\n--- THẨM ĐỊNH VŨ KHÍ ---")
    if len(inventory) < 2:
        print("Cần ít nhất 2 vũ khí trong kho để thẩm định!")
        return
    w1, w2 = inventory[0], inventory[1]
    print(f"Vũ khí 1: {w1.name} | Sát thương: {w1.calculate_total_damage()}")
    print(f"Vũ khí 2: {w2.name} | Sát thương: {w2.calculate_total_damage()}")
    if w1 > w2:
        print(f"Kết quả: {w1.name} mạnh hơn {w2.name}.")
    elif w2 > w1:
        print(f"Kết quả: {w2.name} mạnh hơn {w1.name}.")
    else:
        print("Kết quả: Hai vũ khí có sức mạnh ngang nhau.")


def fusion():
    print("\n--- DUNG HỢP VŨ KHÍ ---")
    if len(inventory) < 2:
        print("Cần ít nhất 2 vũ khí trong kho để dung hợp!")
        return
    w1 = inventory.pop(0)
    w2 = inventory.pop(0)
    print(f"Vũ khí 1: {w1.name} | Cấp: {w1.upgrade_level}")
    print(f"Vũ khí 2: {w2.name} | Cấp: {w2.upgrade_level}")
    new_weapon = w1 + w2
    inventory.append(new_weapon)
    print(">> Dung hợp vũ khí thành công!")
    print(f"Vũ khí mới: {new_weapon.name}")
    print(f"Cấp cường hóa: {new_weapon.upgrade_level}")
    print(f"Sát thương tổng: {new_weapon.calculate_total_damage()}")


while True:
    print("""
===== LÒ RÈN VŨ KHÍ RIKKEI STUDIOS ===================
1. Xem kho vũ khí
2. Rèn Vũ khí Vật lý
3. Rèn Kiếm Ma Thuật
4. Thẩm định vũ khí
5. Dung hợp vũ khí
6. Thoát
=====================================================
""")
    choice = input("Chọn chức năng (1-6): ")
    match choice:
        case "1":
            show_inventory()
        case "2":
            forge_weapon()
        case "3":
            forge_magic_sword()
        case "4":
            appraisal()
        case "5":
            fusion()
        case "6":
            print("Thoát Lò Rèn. Hẹn gặp lại Anh hùng!")
            break
        case _:
            print("Lựa chọn không hợp lệ!")