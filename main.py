import pygame
from profile import AuthManager
from novelle import NovelleManager
from clicker import ClickerManager

pygame.init()
screen = pygame.display.set_mode((800, 600))
font_eng = pygame.font.SysFont("Arial", 24)
font_jap = pygame.font.SysFont("msgothic", 18)

am, nm, cm = AuthManager(), NovelleManager(), ClickerManager()
game_state, error_msg, cooldown = "profile", "", 0
replay_btn = pygame.Rect(230, 350, 160, 50)
exit_btn = pygame.Rect(410, 350, 160, 50)

running = True
while running:
    curr_t = pygame.time.get_ticks()
    for event in pygame.event.get():
        if event.type == pygame.QUIT: running = False
        if event.type == pygame.MOUSEBUTTONDOWN or event.type == pygame.KEYDOWN:
            if game_state == "profile":
                res = am.handle_event(event)
                if res and res["status"] == "success":
                    cm.load_progress(res["data"])
                    game_state = "game_over" if cm.level > 8 else ("intro_story" if cm.level == 1 else "clicker")
                    if game_state == "intro_story": nm.start_intro()
                elif res: error_msg = res["message"]
            elif game_state in ["intro_story", "ending"]:
                if event.type == pygame.MOUSEBUTTONDOWN and curr_t - cooldown > 300:
                    cooldown = curr_t
                    if not nm.next_line():
                        if game_state == "intro_story": game_state = "clicker"
                        else: game_state = "game_over"
            elif game_state == "clicker":
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if cm.shop_btn.collidepoint(event.pos): game_state = "shop"
                    elif cm.register_click(event.pos):
                        am.save_progress(cm.level, cm.corpses, cm.click_power)
                        if cm.level > 8:
                            nm.start_ending()
                            game_state = "ending"
            elif game_state == "shop":
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if cm.shop_btn.collidepoint(event.pos): game_state = "clicker"
                    elif cm.upgrade_btn.collidepoint(event.pos):
                        cm.buy_upgrade()
                        am.save_progress(cm.level, cm.corpses, cm.click_power)
            elif game_state == "game_over":
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if replay_btn.collidepoint(event.pos):
                        cm.load_progress({"level": 1, "corpses": 0, "click_power": 1})
                        am.save_progress(1, 0, 1)
                        nm.start_intro(); game_state = "intro_story"
                    elif exit_btn.collidepoint(event.pos): running = False

    screen.fill((30, 30, 30))
    if game_state == "profile": am.draw( font_eng, error_msg)
    elif game_state in ["intro_story", "ending"]:
        pygame.draw.rect(screen, (50, 50, 80), (50, 450, 700, 120))
        d = nm.get_current()
        screen.blit(font_jap.render(f"{d['speaker']}: {d['text']}", True, (255,255,255)), (70, 480))
    elif game_state == "clicker": cm.draw_clicker(screen, font_eng)
    elif game_state == "shop": cm.draw_shop(screen, font_eng)
    elif game_state == "game_over":
        screen.blit(font_eng.render("this is end!! the second part does not exist.", True, (255, 215, 0)), (250, 250))
        pygame.draw.rect(screen, (100, 200, 100), replay_btn)
        pygame.draw.rect(screen, (200, 100, 100), exit_btn)
        screen.blit(font_eng.render("play again", True, (0,0,0)), (270, 360))
        screen.blit(font_eng.render("exit", True, (0,0,0)), (460, 360))
    pygame.display.flip()
pygame.quit()