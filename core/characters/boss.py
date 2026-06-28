import random
import pygame

import core.util.constants as consts
from core.characters.enemy import Enemy

# To make the final battle more interesting, it is good to give a unique behavior to the boss
class Boss(Enemy):
    def __init__(self, x, y):
        super().__init__(x, y, 0)
        self.image.fill("purple")

        # Scale up boss stats
        self.max_hp = consts.BOSS_MAX_HP
        self.hp = self.max_hp
        self.base_speed = 120
        self.speed = self.base_speed
        self.damage = 2

        # Core State Machine configuration
        self.state = "IDLE"  # Start by hunting player
        self.state_timer = 0.0
        self.is_enraged = False

        # Phase 1 Specifics
        self.attack_counter = 0
        self.swing_base_duration = 0.4
        self.chase_timeout = random.uniform(1.5, 5)
        self.defense_duration = random.uniform(1.5, 5)
        self.is_defending = False
        self.received_blows = 0

        # Phase 2 (Frenzy) Specifics
        self.frenzy_strike_timer = 0.0
        self.is_swinging = False

        # Weapon setup
        self.atk_rect = None
        self.atk_direction = pygame.math.Vector2(0, 1)

        self.is_alive = True
        self.is_chasing = True

    def update(self, player, delta_time):
        self.state_timer += delta_time

        if not self.is_enraged:
            critical_hp_rate = 0.40
            if self.hp <= self.max_hp * critical_hp_rate:
                self.is_enraged = True
                self.state = "FRENZY"
                self.state_timer = 0.0
                self.speed = self.speed * 1.6  # Significant speed burst
                self.damage *= 2  # Extra-powered attacks
                self.is_defending = False
                print("Zyron flashes crimson and enters a blind fury!")

            # Distribute updates based on phase
            self._update_phase_1(player, delta_time)
        else:
            self._update_phase_2(player, delta_time)

    '''
    Boss has a unique battle behavior, divided in two phases. If HP is above 30%,
    boss stays in an "attack and run" loop. Otherwise, boss enters in
    a "frenzy state", where it attacks the player many times and then becomes
    vulnerable for a short interval.
    '''
    def _update_phase_1(self, player, delta_time):
        player_pos = pygame.Vector2(player.rect.center)
        boss_pos = pygame.Vector2(self.rect.center)
        distance = boss_pos.distance_to(player_pos)
        player_to_enemy_vector = player_pos - boss_pos
        direction = pygame.math.Vector2(0, 0)

        if player_to_enemy_vector.length() > 0: direction = player_to_enemy_vector.normalize()

        if self.state == "CHASE":
            self.is_defending = False

            if distance > 0:
                self.direction = direction
                self.atk_direction = self.direction
            else:
                self.direction = pygame.Vector2(0, 0)

            # If the player is defending or avoiding, the enemy would not try
            # to attack the player for undetermined time
            if self.state_timer >= self.chase_timeout or self.received_blows >= 6:
                self.state = "RETREAT_DEFEND"
                self.state_timer = 0.0
                self.received_blows = 0

            # If within striking distance, trigger an attack
            minimal_distance_to_attack = 20
            if distance < minimal_distance_to_attack:
                self.state = "ATTACK"
                self.state_timer = 0.0
                self.direction = direction

        elif self.state == "ATTACK":
            self._cast_atk_rect()

            # Simulate a brief swing window (e.g., 0.4 seconds per strike)
            if self.state_timer >= self.swing_base_duration:
                self.attack_counter += 1
                self.state_timer = 0.0

                # After 3 swings, back away and put up the shield
                if self.attack_counter >= 3:
                    self.state = "RETREAT_DEFEND"
                    self.attack_counter = 0
                    self.defense_duration = random.uniform(1.5, 5)
                else:
                    self.state = "CHASE"
                    self.chase_timeout = random.uniform(1.5, 5)

        # Keep a safe distance or transition back if defense duration expires
        elif self.state == "RETREAT_DEFEND":
            self.is_defending = True
            self.atk_rect = None

            safe_distance = 40
            # Back away from the player
            if distance < safe_distance:
                boss_to_player_vector = pygame.Vector2(boss_pos - player_pos)
                if boss_to_player_vector.length() > 0:
                    self.direction = -(player_pos - boss_pos).normalize()
            if distance >= safe_distance:
                self.direction = (player_pos - boss_pos).normalize()

            # if distance > safe_distance or self.state_timer >= self.defense_duration:
            if self.state_timer >= self.defense_duration:
                self.state = "CHASE"
                self.state_timer = 0.0
                self.chase_timeout = random.uniform(1.5, 5)
                self.direction = pygame.Vector2(0, 0)

    def _update_phase_2(self, player, delta_time):
        player_pos = pygame.Vector2(player.rect.center)
        boss_pos = pygame.Vector2(self.rect.center)
        distance = boss_pos.distance_to(player_pos)

        if self.state == "FRENZY":
            self.is_defending = False
            if distance > 0:
                self.direction = (player_pos - boss_pos).normalize()
                self.atk_direction = self.direction

            # Rapid successive swing tracking
            self.frenzy_strike_timer += delta_time
            if self.frenzy_strike_timer >= self.swing_base_duration * 0.5 and distance <= 15:
                self.is_swinging = True
                self.frenzy_strike_timer = 0.0
            else:
                self.is_swinging = False

            if self.is_swinging:
                self._cast_atk_rect()
            else:
                self.atk_rect = None

            # Exhaustion transition after 5 seconds
            if self.state_timer >= 5.0:
                self.state = "EXHAUSTED"
                self.state_timer = 0.0
                self.direction = pygame.Vector2(0, 0)
                self.is_swinging = False
                self.atk_rect = None

        elif self.state == "EXHAUSTED":
            # Target is completely defenseless
            self.direction = pygame.Vector2(0, 0)
            self.is_defending = False
            self.is_swinging = False
            self.atk_rect = None

            # Recovery transition after 2 seconds
            if self.state_timer >= consts.BOSS_EXAUSTION_DURATION:
                self.state = "FRENZY"
                self.state_timer = 0.0

    def draw(self, screen):
        """Draws the boss, turning it dark blue during defense, red during frenzy, and grey when exhausted."""
        color = "purple"
        if self.state == "RETREAT_DEFEND":
            color = "blue"
        elif self.state == "FRENZY":
            color = "crimson"
        elif self.state == "EXHAUSTED":
            color = "darkgrey"

        pygame.draw.rect(screen, color, self.rect)

        if self.atk_rect and (self.state == "ATTACK" or self.is_swinging):
            pygame.draw.rect(screen, "gray", self.atk_rect)

    # Creates attack hitbox
    def _cast_atk_rect(self):
        self.atk_direction = self.direction
        weapon_reach = consts.SWORD_REACH
        atk_position = self.rect.center + (self.atk_direction * weapon_reach)
        atk_width = consts.ATK_WIDTH
        atk_height = consts.ATK_HEIGHT
        self.atk_rect = pygame.Rect(
            (atk_position.x - (atk_width / 2),
             atk_position.y - (atk_height / 2),
             atk_width,
             atk_height))