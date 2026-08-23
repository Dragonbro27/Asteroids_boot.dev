from typing import override

import pygame
from pygame.transform import rotate

from circleshape import CircleShape
from constants import LINE_WIDTH, PLAYER_RADIOUS, PLAYER_SHOOT_COOLDOWN_SECONDS, PLAYER_SHOOT_SPEED, PLAYER_TURN_SPEED, PLAYER_SPEED
from shot import Shot

class Player(CircleShape):
    def __init__(self, x: float, y: float,)  -> None:
        super().__init__(x, y, PLAYER_RADIOUS)
        self.rotation = 0
        self.shot_timer = 0

    # Makes a triangle. "Ship/Player"
    def triangle(self) -> list[pygame.Vector2]:
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]

    @override
    def draw(self, screen: pygame.Surface) -> None:
        pygame.draw.polygon(screen,"White",self.triangle(),LINE_WIDTH)

    def rotate(self,dt):
        self.rotation = self.rotation + PLAYER_TURN_SPEED*dt

    def move(self,dt):
        unit_vector = pygame.Vector2(0, 1)
        rotated_vector = unit_vector.rotate(self.rotation)
        rotated_with_speed_vector = rotated_vector * PLAYER_SPEED * dt
        self.position += rotated_with_speed_vector

    def shoot(self):
        shot = Shot(self.position[0],self.position[1])
        shot.velocity = pygame.Vector2(0,1).rotate(self.rotation) * PLAYER_SHOOT_SPEED



    def update(self, dt: float) -> None:
        keys = pygame.key.get_pressed()
        self.shot_timer += dt
        if keys[pygame.K_a]:
            self.rotate(-dt)

        if keys[pygame.K_d]:
            self.rotate(dt)

        if keys[pygame.K_w]:
            self.move(dt)

        if keys[pygame.K_s]:
            self.move(-dt)

        if keys[pygame.K_SPACE]:
            if self.shot_timer >= PLAYER_SHOOT_COOLDOWN_SECONDS:
                self.shot_timer = 0
                self.shoot()
