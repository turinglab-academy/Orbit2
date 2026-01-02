import pygame
import sys
import math

# 초기화
pygame.init()

# 화면 크기 설정
WIDTH, HEIGHT = 800, 800
SCREEN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Solar System Simulation")

# 색 정의
BLACK  = (0, 0, 0)
WHITE  = (255, 255, 255)
YELLOW = (255, 255, 0)
BLUE   = (0, 100, 255)
GRAY   = (180, 180, 180)

# 중심(태양 위치)
CENTER_X, CENTER_Y = WIDTH // 2, HEIGHT // 2

# 각 천체 반지름
SUN_RADIUS   = 35
EARTH_RADIUS = 18
MOON_RADIUS  = 7

# 태양 Surface 생성
sunImg = pygame.image.load("Sun.png").convert_alpha()
sunImg = pygame.transform.smoothscale(sunImg, (SUN_RADIUS * 2, SUN_RADIUS * 2))

# 달 Surface 생성
moonImg = pygame.image.load("Moon.png").convert_alpha()
moonImg = pygame.transform.smoothscale(moonImg, (MOON_RADIUS * 2, MOON_RADIUS * 2))

# 지구 Surface 생성
earthImg = pygame.image.load("Earth.png").convert_alpha()
earthImg = pygame.transform.smoothscale(earthImg, (EARTH_RADIUS * 2, EARTH_RADIUS * 2))

# 궤도 반지름 (화면 상에서의 거리)
EARTH_ORBIT_RADIUS = 220   # 태양-지구 거리
MOON_ORBIT_RADIUS  = 55    # 지구-달 거리

# 각속도 (라디안/프레임) - 적당히 보기 좋게 조절
EARTH_ORBIT_SPEED = 0.01   # 지구 공전 속도
EARTH_ROT_SPEED   = 0.15   # 지구 자전 속도
MOON_ORBIT_SPEED  = 0.04   # 달 공전 속도
MOON_ROT_SPEED    = 0.25   # 달 자전 속도
SUN_ROT_SPEED     = 0.05   # 원하는 속도로 조절

# 각도 초기값
earth_orbit_angle = 0.0
earth_rot_angle   = 0.0
moon_orbit_angle  = 0.0
moon_rot_angle    = 0.0
sun_rot_angle     = 0.0


clock = pygame.time.Clock()

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    # 배경 칠하기
    SCREEN.fill(BLACK)

    # ----- 각도 업데이트 (공전 + 자전) -----


    # ----- 좌표 계산 -----
    # 지구: 태양을 중심으로 공전


    # 달: 지구를 중심으로 공전


    # ----- 궤도(원) 표시 -----
    # 지구 궤도


    # 달 궤도


    # ----- 천체 그리기 -----
    
    # 태양 (자전은 화면에서 크게 티 안 나므로 생략, 필요하면 비슷하게 구현 가능)


    # 지구(공전 + 자전 표현)



    # 달(공전 + 자전 표현)



    # ----- 간단한 텍스트 -----
    font = pygame.font.Font("NotoSansKR-Regular.ttf", 26)
    text = font.render("태양-지구-달 공전과 자전 (Pygame)", True, WHITE)

    SCREEN.blit(sunImg, (CENTER_X - SUN_RADIUS, CENTER_Y - SUN_RADIUS))
    SCREEN.blit(rotated_earth, rectE.topleft)
    SCREEN.blit(rotated_moon, rectM.topleft)
    SCREEN.blit(rotated_sun, sun_rect.topleft)

    SCREEN.blit(text, (10, 10))

    # 화면 업데이트
    pygame.display.flip()
    clock.tick(60)  # FPS 60