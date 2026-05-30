import pygame

class ClickerManager:
    def __init__(self):
        self.level = 1
        self.max_level = 8
        self.max_hp = 10
        self.hp = 10
        self.corpses = 0
        self.click_power = 1
        self.alien_rect = pygame.Rect(300, 180, 200, 200)
        self.shop_btn = pygame.Rect(620, 20, 160, 50)
        self.upgrade_btn = pygame.Rect(250, 400, 300, 50)

    def load_progress(self, progress):
        self.level = progress.get("level", 1)
        self.corpses = progress.get("corpses", 0)
        self.click_power = progress.get("click_power", 1)
        self.max_hp = int(10 * (1.5 ** (self.level - 1)))
        self.hp = self.max_hp

    def register_click(self, mouse_pos):
        if self.alien_rect.collidepoint(mouse_pos):
            self.hp -= self.click_power
            if self.hp <= 0:
                self.level += 1
                self.corpses += 1
                self.max_hp = int(self.max_hp * 1.5)
                self.hp = self.max_hp
                return True
        return False

    def get_upgrade_cost(self): return 5 + (self.click_power - 1) * 3

    def buy_upgrade(self):
        cost = self.get_upgrade_cost()
        if self.corpses >= cost:
            self.corpses -= cost
            self.click_power += 10
            return True
        return False

    def draw_clicker(self, screen, font):
        pygame.draw.circle(screen, (50, 200, 50), (400, 280), 100)
        screen.blit(font.render(f"HP: {self.hp}/{self.max_hp}", True, (255,100,100)), (310, 140))
        screen.blit(font.render(f"Зона: {self.level}/8 Трупы: {self.corpses}", True, (255,255,255)), (20, 20))
        pygame.draw.rect(screen, (150, 50, 150), self.shop_btn)
        screen.blit(font.render("Магазин", True, (255,255,255)), (650, 30))

    def draw_shop(self, screen, font):
        screen.fill((50, 30, 60))
        screen.blit(font.render(f"Трупы: {self.corpses}", True, (255,255,255)), (240, 200))
        pygame.draw.rect(screen, (80, 200, 80), self.upgrade_btn)
        screen.blit(font.render(f"Улучшить клик за {self.get_upgrade_cost()}", True, (0,0,0)), (270, 410))
        pygame.draw.rect(screen, (200, 80, 80), self.shop_btn)
        screen.blit(font.render("Назад", True, (255,255,255)), (670, 30))