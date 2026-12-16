#!/usr/bin/python3

import math
import random
import pygame

WIDTH = 900
HEIGHT = 600
FPS = 60

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption('Светлячки в ночном небе')
clock = pygame.time.Clock()


class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y


class Firefly:
    def __init__(self, x=None, y=None):
        self.radius = random.randint(4, 8)
        if x is None:
            x = random.randint(self.radius, WIDTH - self.radius)
        if y is None:
            y = random.randint(self.radius, HEIGHT - self.radius)
        self.pos = Vector(x, y)
        self.vel = Vector(random.uniform(-2, 2), random.uniform(-2, 2))
        self.phase = random.uniform(0, 2 * math.pi)
        self.color =tuple( pygame.Color(random.choice(['yellow','pink','skyblue','orange','purple','limegreen'])))

    def move(self):
        self.pos.x += self.vel.x
        self.pos.y += self.vel.y
        if self.pos.x <= self.radius or self.pos.x >= WIDTH - self.radius:
            self.vel.x *= -1
            self.pos.x = max(self.radius, min(WIDTH - self.radius, self.pos.x))
        if self.pos.y <= self.radius or self.pos.y >= HEIGHT - self.radius:
            self.vel.y *= -1
            self.pos.y = max(self.radius, min(HEIGHT - self.radius, self.pos.y))
        self.phase += 0.05

    def draw(self):
        brightness = (math.sin(self.phase) + 1) / 2
        alpha = int(50 + brightness * 130)
        glow_radius = self.radius * 5
        glow = pygame.Surface((glow_radius * 2, glow_radius * 2), pygame.SRCALPHA)
        pygame.draw.circle(glow, (*self.color[:3],int(alpha // 4)),
                           (glow_radius, glow_radius), glow_radius)
        pygame.draw.circle(glow, (*self.color[:3], int(alpha // 2)),
                           (glow_radius, glow_radius), self.radius * 2)
        screen.blit(glow, (int(self.pos.x) - glow_radius,
                           int(self.pos.y) - glow_radius))
        pygame.draw.circle(screen, self.color,
                           (int(self.pos.x), int(self.pos.y)), self.radius)


stars = [(random.randrange(WIDTH), random.randrange(HEIGHT),
          random.choice((1, 1, 2))) for _ in range(90)]
fireflies = [Firefly() for _ in range(18)]

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            fireflies.append(Firefly(*event.pos))

    screen.fill((7, 10, 30))
    for x, y, radius in stars:
        pygame.draw.circle(screen, (105, 115, 155), (x, y), radius)

    for firefly in fireflies:
        firefly.move()
        firefly.draw()

    pygame.display.flip()
    clock.tick(FPS)

pygame.quit()

