from abc import ABC, abstractmethod

class Champion(ABC):
    def __init__(self, champion_id, name, base_hp, base_atk):
        self.champion_id = champion_id
        self.name = name
        self.base_hp = base_hp if base_hp > 0 else 100
        self.base_atk = base_atk if base_atk > 0 else 100

    @abstractmethod
    def calculate_skill_damage(self):
        pass

    def get_combat_power(self):
        return int(self.base_hp + self.calculate_skill_damage() * 1.5)

    def __add__(self, other):
        if isinstance(other, Champion):
            return self.get_combat_power() + other.get_combat_power()
        if isinstance(other, (int, float)):
            return other + self.get_combat_power()
        return NotImplemented

    def __radd__(self, other):
        return self.__add__(other)

    def __gt__(self, other):
        return self.get_combat_power() > other.get_combat_power()


class Warrior(Champion):
    def __init__(self, champion_id, name, base_hp, base_atk, shield_bonus):
        super().__init__(champion_id, name, base_hp, base_atk)
        self.shield_bonus = shield_bonus

    def calculate_skill_damage(self):
        return self.base_atk * 2 + self.shield_bonus


class Mage(Champion):
    def __init__(self, champion_id, name, base_hp, base_atk, ability_power):
        super().__init__(champion_id, name, base_hp, base_atk)
        self.ability_power = ability_power

    def calculate_skill_damage(self):
        return self.base_atk * self.ability_power


champion_pool = [
    Warrior("WAR01", "Rikkei Knight", 1200, 300, 150),
    Warrior("WAR02", "Steel Guardian", 1500, 250, 200),
    Mage("MAG01", "Rikkei Wizard", 800, 500, 1.5),
]


def find_champion(code):
    for c in champion_pool:
        if c.champion_id == code:
            return c
    return None


def show_champions():
    print("--- DANH SÁCH QUÂN CỜ TRONG BỂ TƯỚNG ---")
    print("Mã     | Tên tướng            | Hệ       | HP    | ATK   | Chỉ số riêng      | Chiến lực")
    print("-" * 101)
    for c in champion_pool:
        if isinstance(c, Warrior):
            extra = f"Armor: {c.shield_bonus}"
            system = "Warrior"
        else:
            extra = f"Mana: {int(c.ability_power * c.base_atk)}"
            system = "Mage"
        print(f"{c.champion_id:<6} | {c.name:<20} | {system:<8} | {c.base_hp:<5} | {c.base_atk:<5} | {extra:<16} | {c.get_combat_power()}")
    print("-" * 101)


def add_champion():
    system = input("Chọn hệ (1 - Warrior, 2 - Mage): ")
    code = input("Nhập mã tướng: ")
    if find_champion(code):
        print("Mã tướng đã tồn tại!")
        return
    name = input("Nhập tên tướng: ")
    hp = int(input("Nhập HP: "))
    atk = int(input("Nhập ATK: "))
    if system == "1":
        armor = int(input("Nhập Armor: "))
        c = Warrior(code, name, hp, atk, armor)
    elif system == "2":
        ap = float(input("Nhập Ability Power: "))
        c = Mage(code, name, hp, atk, ap)
    else:
        print("Hệ không hợp lệ")
        return
    champion_pool.append(c)
    print(f"Thêm tướng thành công! Mã: {c.champion_id} | Tên: {c.name} | Chiến lực: {c.get_combat_power()}")


def compare_champions():
    c1 = input("Nhập mã tướng thứ nhất: ")
    c2 = input("Nhập mã tướng thứ hai: ")
    ch1 = find_champion(c1)
    ch2 = find_champion(c2)
    if not ch1:
        print(f"Mã tướng {c1} không hợp lệ, bỏ qua!")
        return
    if not ch2:
        print(f"Mã tướng {c2} không hợp lệ, bỏ qua!")
        return
    print(f"{ch1.champion_id} - {ch1.name} | Chiến lực: {ch1.get_combat_power()}")
    print(f"{ch2.champion_id} - {ch2.name} | Chiến lực: {ch2.get_combat_power()}")
    if ch1 > ch2:
        print(f"Kết quả: {ch1.name} mạnh hơn {ch2.name}")
    else:
        print(f"Kết quả: {ch2.name} mạnh hơn {ch1.name}")


def team_power():
    codes = input("Nhập danh sách mã tướng (phân tách bằng dấu phẩy): ").split(",")
    total = 0
    team = []
    for code in codes:
        c = find_champion(code.strip())
        if not c:
            print(f"Mã tướng {code.strip()} không hợp lệ, bỏ qua!")
            continue
        team.append(c)
        total += c
    for i, c in enumerate(team, 1):
        print(f"{i}. {c.champion_id} - {c.name} | Chiến lực: {c.get_combat_power()}")
    print(f"Tổng chiến lực đội hình: {total}")


while True:
    print("\n1. Hiển thị bể tướng")
    print("2. Thêm quân cờ mới")
    print("3. So sánh 2 quân cờ")
    print("4. Tính tổng chiến lực đội hình")
    print("5. Thoát")
    choice = input("Chọn chức năng (1-5): ")
    match choice:
        case "1":
            show_champions()
        case "2":
            add_champion()
        case "3":
            compare_champions()
        case "4":
            team_power()
        case "5":
            print("Cảm ơn bạn đã sử dụng Rikkei RPG - Auto-Battler Manager!")
            break
        case _:
            print("Lựa chọn không hợp lệ!")