
#!/usr/bin/env python3

import math
import random
import pygame

WIDTH = 900
HEIGHT = 600
FPS = 60

pygame.init()

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Светлячки в ночном небе")
clock = pygame.time.Clock()


class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y


class Firefly:
    def __init__(self, x, y):
        self.radius = random.randint(4, 8)
        self.pos = Vector(x, y)

        self.vel = Vector(
            random.uniform(-2, 2),
            random.uniform(-2, 2)
        )

        self.phase = random.uniform(0, 2 * math.pi)

        self.color = tuple(pygame.Color(random.choice([
            "yellow", "pink", "skyblue",
            "orange", "purple", "limegreen"
        ])))[:3]

    def move(self):
        self.pos.x += self.vel.x
        self.pos.y += self.vel.y

        if self.pos.x <= self.radius:
            self.pos.x = self.radius
            self.vel.x = abs(self.vel.x)

        if self.pos.x >= WIDTH - self.radius:
            self.pos.x = WIDTH - self.radius
            self.vel.x = -abs(self.vel.x)

        if self.pos.y <= self.radius:
            self.pos.y = self.radius
            self.vel.y = abs(self.vel.y)

        if self.pos.y >= HEIGHT - self.radius:
            self.pos.y = HEIGHT - self.radius
            self.vel.y = -abs(self.vel.y)

    def draw(self):
        self.phase += 0.1

        alpha = int(120 + 100 * math.sin(self.phase))
        glow_radius = self.radius * 4

        glow = pygame.Surface(
            (glow_radius * 2, glow_radius * 2),
            pygame.SRCALPHA
        )

        pygame.draw.circle(
            glow,
            (*self.color, alpha // 4),
            (glow_radius, glow_radius),
            glow_radius
        )

        screen.blit(
            glow,
            (int(self.pos.x - glow_radius),
             int(self.pos.y - glow_radius))
        )

        pygame.draw.circle(
            screen,
            self.color,
            (int(self.pos.x), int(self.pos.y)),
            self.radius
        )


fireflies = []

running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.MOUSEBUTTONDOWN:
            x, y = pygame.mouse.get_pos()
            fireflies.append(Firefly(x, y))

    screen.fill((8, 10, 26))

    for firefly in fireflies:
        firefly.move()
        firefly.draw()

    pygame.display.flip()
    clock.tick(FPS)

pygame.quit()

