import pygame
import sys
from src.game import Game

def main():
    """Главная функция запуска игры"""
    try:
        game = Game()
        game.run()
    except Exception as e:
        print(f"Произошла ошибка: {e}")
        pygame.quit()
        sys.exit(1)

if __name__ == "__main__":
    main()

class Player(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = load_image("player")
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.speed = PLAYER_SPEED
        self.inventory = []
        self.completed_quests = []
        self.achievements = []

    def update(self, keys, walls):
        dx, dy = 0, 0
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            dx = -self.speed
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            dx = self.speed
        if keys[pygame.K_UP] or keys[pygame.K_w]:
            dy = -self.speed
        if keys[pygame.K_DOWN] or keys[pygame.K_s]:
            dy = self.speed
            
        # Проверка столкновений по X
        self.rect.x += dx
        for wall in walls:
            if self.rect.colliderect(wall.rect):
                if dx > 0:
                    self.rect.right = wall.rect.left
                elif dx < 0:
                    self.rect.left = wall.rect.right
        
        # Проверка столкновений по Y
        self.rect.y += dy
        for wall in walls:
            if self.rect.colliderect(wall.rect):
                if dy > 0:
                    self.rect.bottom = wall.rect.top
                elif dy < 0:
                    self.rect.top = wall.rect.bottom

    def add_item(self, item):
        self.inventory.append(item)

    def has_item(self, item_name):
        return any(item.name == item_name for item in self.inventory)

    def complete_quest(self, quest_name):
        if quest_name not in self.completed_quests:
            self.completed_quests.append(quest_name)

    def add_achievement(self, achievement):
        if achievement not in self.achievements:
            self.achievements.append(achievement)