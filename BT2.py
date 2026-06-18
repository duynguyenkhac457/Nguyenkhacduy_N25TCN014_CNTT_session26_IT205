from abc import ABC, abstractmethod

# Lớp cha: Tướng cơ bản (Abstract Base Class)
class Hero(ABC):

    @abstractmethod
    def use_ultimate(self):
        pass


# Lớp con: Pháp Sư
class Mage(Hero):
    def use_ultimate(self):
        print("🔥 Pháp Sư tung chiêu: MƯA SAO BĂNG!")


# Lớp con: Sát Thủ
class Assassin(Hero):
    def use_ultimate(self):
        print("🗡️ Sát Thủ tung chiêu: ÁM SÁT TỪ PHÍA SAU!")


# --- KỊCH BẢN AUTO-BATTLE ---
print("--- LOADING TRẬN ĐẤU ---")
team_heroes = [Mage(), Assassin()]
print("Tải trận đấu thành công! Các tướng đã sẵn sàng…")

print("--- GIAO TRANH TỔNG BẮT ĐẦU ---")
for hero in team_heroes:
    hero.use_ultimate()