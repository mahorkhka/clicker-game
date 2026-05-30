import pygame
import json
import os

class AuthManager:
    def __init__(self):
        self.username = ""
        self.password = ""
        self.active_field = "username"
        self.save_file = "saves.json"
        self.user_rect = pygame.Rect(250, 220, 300, 40)
        self.pass_rect = pygame.Rect(250, 300, 300, 40)
        self.login_btn = pygame.Rect(250, 380, 140, 50)
        self.reg_btn = pygame.Rect(410, 380, 140, 50)

    def handle_event(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN:
            if self.user_rect.collidepoint(event.pos): self.active_field = "username"
            elif self.pass_rect.collidepoint(event.pos): self.active_field = "password"
            if self.login_btn.collidepoint(event.pos): return self.try_login()
            elif self.reg_btn.collidepoint(event.pos): return self.try_register()
        if event.type == pygame.KEYDOWN:
            active_str = self.username if self.active_field == "username" else self.password
            if event.key == pygame.K_BACKSPACE: active_str = active_str[:-1]
            else:
                if len(active_str) < 15 and event.unicode.isalnum(): active_str += event.unicode
            if self.active_field == "username": self.username = active_str
            else: self.password = active_str
        return None

    def try_login(self):
        if not self.username or not self.password: return {"status": "error", "message": "nothing!"}
        if os.path.exists(self.save_file):
            with open(self.save_file, "r") as f:
                users = json.load(f)
            if self.username in users and users[self.username]["password"] == self.password:
                return {"status": "success", "data": users[self.username]["progress"]}
        return {"status": "error", "message": "error login"}

    def try_register(self):
        if not self.username or not self.password: return {"status": "error", "message": "nothing"}
        users = {}
        if os.path.exists(self.save_file):
            with open(self.save_file, "r") as f: users = json.load(f)
        if self.username in users: return {"status": "error", "message": "you cant use this name"}
        users[self.username] = {"password": self.password, "progress": {"level": 1, "corpses": 0, "click_power": 1}}
        with open(self.save_file, "w") as f: json.dump(users, f, indent=4)
        return {"status": "success", "data": users[self.username]["progress"]}

    def save_progress(self, level, corpses, click_power):
        if not self.username: return
        with open(self.save_file, "r") as f: users = json.load(f)
        users[self.username]["progress"] = {"level": level, "corpses": corpses, "click_power": click_power}
        with open(self.save_file, "w") as f: json.dump(users, f, indent=4)

    def draw(self, font, error_msg=""):
        #screen.fill((40, 20, 50))
        screen = pygame.image.load('lobby.png').convert()
        pygame.draw.rect(screen, (161, 98, 204) if self.active_field == "username" else (110, 37, 101), self.user_rect)
        pygame.draw.rect(screen, (161, 98, 204) if self.active_field == "password" else (110, 37, 101), self.pass_rect)
        screen.blit(font.render(f"name: {self.username}", True, (0,0,0)), (260, 225))
        screen.blit(font.render("*" * len(self.password), True, (0,0,0)), (260, 225))
        pygame.draw.rect(screen, (100,100,200), self.login_btn)
        pygame.draw.rect(screen, (100,100,200), self.reg_btn)
        screen.blit(font.render("login", True, (255,255,255)), (285, 390))
        screen.blit(font.render("registration", True, (255,255,255)), (435, 390))
        if error_msg: screen.blit(font.render(error_msg, True, (255, 100, 100)), (250, 350))