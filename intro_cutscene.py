import math
import random
import pygame


SCENES = [
    {"id": 1, "visual": "title_anomaly", "duration": 5.0, "title": "ЭХО АНОМАЛИИ", "text": "Пролог"},
    {"id": 2, "visual": "gate_active", "duration": 7.0, "title": "Эпоха Врат", "text": "Когда-то галактику связывала сеть Врат — гигантских колец из неизвестного металла."},
    {"id": 3, "visual": "ancients", "duration": 7.5, "title": "Древние", "text": "Никто не знал, кто их построил. Одни называли их Древними, другие — Пилигримами, третьи — Те, Кто Ушёл."},
    {"id": 4, "visual": "golden_age", "duration": 8.0, "title": "Эпоха Согласия", "text": "Врата позволяли кораблям мгновенно перемещаться между системами. Торговля, наука, культура — всё росло и цвело. Это была Эпоха Согласия."},
    {"id": 5, "visual": "gate_key", "duration": 8.5, "title": "Цена Врат", "text": "Но у всего есть цена. Врата требовали Ключ — устройство, синхронизирующее корабль с энергией кольца. Ключи были редки, и их распределение стало причиной первых конфликтов."},
    {"id": 6, "visual": "catastrophe", "duration": 5.0, "title": "Катастрофа", "text": "Никто точно не знает, что произошло."},
    {"id": 7, "visual": "three_versions", "duration": 8.0, "title": "Три версии", "text": "Одни говорят — Древние ушли, забрав свои технологии. Другие — что они погибли. Третьи — что это была война, в которой проиграли все."},
    {"id": 8, "visual": "gate_broken", "duration": 8.5, "title": "Эпоха Разлома", "text": "Сеть Врат рухнула. Часть колец погасла навсегда, часть — законсервировалась. Сектора оказались отрезаны друг от друга. Началась Эпоха Разлома."},
    {"id": 9, "visual": "ghost_station", "duration": 7.5, "title": "Последствия", "text": "Колонии, оставшиеся без поставок, вымирали. Станции, отрезанные от торговых путей, превращались в призраков."},
    {"id": 10, "visual": "factions_birth", "duration": 6.5, "title": "Рождение фракций", "text": "А те, кто сумел выжить, начали бороться за ресурсы. Так родились фракции."},
    {"id": 11, "visual": "faction_helios", "duration": 8.0, "title": "Корпорация «Гелиос»", "text": "Потомки корпоративных колонистов. Контролируют добычу и производство. Считают, что порядок важнее свободы."},
    {"id": 12, "visual": "faction_rebels", "duration": 7.5, "title": "Повстанцы", "text": "Бывшие рабочие, беглые пилоты, дезертиры «Гелиоса». Борются за независимость станций и равный доступ к Вратам."},
    {"id": 13, "visual": "faction_pirates", "duration": 7.0, "title": "Пираты", "text": "Те, кто решил, что законы — для тех, у кого есть дом. Контролируют астероидные базы и чёрные рынки."},
    {"id": 14, "visual": "faction_loners", "duration": 8.0, "title": "Одиночки", "text": "Механики, торговцы, наёмники, исследователи. Те, кто не примкнул ни к кому. Живут на станциях вроде «Ржавого причала»."},
    {"id": 15, "visual": "mgd_legend", "duration": 7.5, "title": "Легенда о МГД", "text": "Есть слух, который передают шёпотом. Говорят, Древние строили не только Врата — они строили Межгалактический двигатель."},
    {"id": 16, "visual": "mgd_rift", "duration": 8.0, "title": "Что такое МГД", "text": "Устройство, способное разорвать саму ткань пространства и перенести корабль между галактиками. Туда, откуда можно вернуться домой."},
    {"id": 17, "visual": "mgd_components", "duration": 8.5, "title": "Компоненты МГД", "text": "МГД состоит из четырёх компонентов: Ядро питания, Навигационный модуль, Стабилизатор прыжка, Ключ-код."},
    {"id": 18, "visual": "scattered_sector", "duration": 7.5, "title": "Разбросанные компоненты", "text": "Компоненты разбросаны по сектору. Одни — у фракций. Другие — в аномалиях. Третьи — там, куда лучше не летать."},
    {"id": 19, "visual": "lost_ships", "duration": 6.5, "title": "Никто не собрал", "text": "Никто не собрал МГД целиком. Но многие пытались. И многие не вернулись."},
    {"id": 20, "visual": "player_ship", "duration": 7.5, "title": "Ты", "text": "Ты — один из тех, кто попробует. Дорога домой начинается сейчас."},
]


class IntroCutscene:
    def __init__(self, screen):
        self.screen = screen
        self.w, self.h = screen.get_size()
        self.cx = self.w // 2
        self.cy = int(self.h * 0.43)
        self.scale = max(0.55, min(self.w / 1280.0, self.h / 720.0))

        names = ["arial", "dejavusans", "liberationsans", "sans"]
        self.font_big = pygame.font.SysFont(names, int(54 * self.scale), bold=True)
        self.font_title = pygame.font.SysFont(names, int(28 * self.scale), bold=True)
        self.font_text = pygame.font.SysFont(names, int(23 * self.scale))
        self.font_hint = pygame.font.SysFont(names, int(15 * self.scale))

        rng = random.Random(42)
        self.stars = [[rng.uniform(0, self.w), rng.uniform(0, self.h), rng.choice([1, 1, 2, 3]), rng.uniform(8, 45), rng.randint(130, 255)] for _ in range(180)]
        self.asteroids = [(rng.uniform(-1, 1), rng.uniform(-1, 1), rng.uniform(6, 22)) for _ in range(28)]

        self.fade_surf = pygame.Surface((self.w, self.h))
        self.fade_surf.fill((0, 0, 0))
        self.vignette = self._build_vignette()

        button_w = self._s(220)
        button_h = self._s(56)
        margin = self._s(24)
        self.skip_button_rect = pygame.Rect(
            self.w - button_w - margin,
            margin,
            button_w,
            button_h,
        )

    def _s(self, value):
        return int(value * self.scale)

    def _build_vignette(self):
        surf = pygame.Surface((self.w, self.h), pygame.SRCALPHA)
        for i in range(18):
            alpha = int((i / 18) ** 2 * 135)
            pad_x = int(self.w * 0.025 * (18 - i))
            pad_y = int(self.h * 0.025 * (18 - i))
            rect = pygame.Rect(-pad_x, -pad_y, self.w + pad_x * 2, self.h + pad_y * 2)
            pygame.draw.rect(surf, (4, 6, 14, alpha), rect, width=max(2, int(24 * self.scale)))
        return surf

    def _glow(self, pos, radius, color, layers=5):
        if radius <= 2:
            return
        surf = pygame.Surface((radius * 2, radius * 2), pygame.SRCALPHA)
        for i in range(layers, 0, -1):
            r = int(radius * i / layers)
            alpha = int(45 * (1 - (i - 1) / layers))
            pygame.draw.circle(surf, (*color[:3], alpha), (radius, radius), r)
        self.screen.blit(surf, (int(pos[0] - radius), int(pos[1] - radius)))

    def _ring(self, center, radius, offset, color, active=True, broken=False):
        cx, cy = int(center[0]), int(center[1])
        if active:
            self._glow(center, int(radius * 1.25), (60, 190, 255), 6)
            pygame.draw.circle(self.screen, (25, 90, 150), (cx, cy), int(radius * 0.86), width=max(2, self._s(3)))
        for i in range(12):
            if broken and i in (2, 5, 6, 9, 10):
                continue
            a1 = offset + math.tau * i / 12 + 0.05
            a2 = offset + math.tau * (i + 1) / 12 - 0.05
            shift = math.sin(i * 1.7) * self._s(14) if broken else 0
            r = radius + shift
            rect = pygame.Rect(cx - r, cy - r, r * 2, r * 2)
            pygame.draw.arc(self.screen, color, rect, a1, a2, max(2, self._s(10)))

    def _ship(self, pos, angle, size, body, engine=(80, 210, 255)):
        s = size * self.scale
        points_local = [(s * 1.4, 0), (-s * 0.9, -s * 0.7), (-s * 0.45, 0), (-s * 0.9, s * 0.7)]
        ca, sa = math.cos(angle), math.sin(angle)
        points = [(pos[0] + x * ca - y * sa, pos[1] + x * sa + y * ca) for x, y in points_local]
        if engine:
            ex = pos[0] - ca * s * 0.8
            ey = pos[1] - sa * s * 0.8
            self._glow((ex, ey), int(s * 0.8), engine, 3)
        pygame.draw.polygon(self.screen, body, points)
        pygame.draw.polygon(self.screen, (220, 235, 250), points, width=1)

    def _station(self, pos, size, lit=True, rusty=False):
        cx, cy = int(pos[0]), int(pos[1])
        s = size * self.scale
        base = (125, 95, 78) if rusty else (110, 125, 145)
        accent = (240, 165, 70) if rusty else ((90, 220, 255) if lit else (55, 65, 80))
        pygame.draw.line(self.screen, base, (cx, int(cy - s * 1.2)), (cx, int(cy + s * 1.2)), max(2, int(s * 0.14)))
        pygame.draw.rect(self.screen, base, (int(cx - s * 0.9), int(cy - s * 0.25), int(s * 1.8), int(s * 0.5)), border_radius=4)
        pygame.draw.circle(self.screen, base, (cx, cy), int(s * 0.45))
        pygame.draw.circle(self.screen, (25, 32, 45), (cx, cy), int(s * 0.28))
        if lit:
            self._glow((cx, cy), int(s * 0.9), accent, 3)
        for dx in (-0.65, -0.35, 0.35, 0.65):
            pygame.draw.circle(self.screen, accent, (int(cx + s * dx), cy), max(2, int(s * 0.05)))

    def _draw_visual(self, visual, t, progress):
        zoom = 1.0 + progress * 0.12
        cx, cy = self.cx, self.cy

        if visual == "title_anomaly":
            pulse = 1 + 0.08 * math.sin(t * 2.2)
            self._glow((cx, cy), int(self._s(190) * pulse), (70, 130, 255), 7)
            self._glow((cx, cy), int(self._s(95) * pulse), (180, 110, 255), 5)
            title = self.font_big.render("ЭХО АНОМАЛИИ", True, (235, 245, 255))
            self.screen.blit(title, title.get_rect(center=(cx, cy)))

        elif visual == "gate_active":
            self._ring((cx, cy), int(self._s(145) * zoom), t * 0.35, (140, 175, 210), True)
            self._ring((cx, cy), int(self._s(108) * zoom), -t * 0.55, (95, 215, 255), True)

        elif visual == "ancients":
            self._glow((cx, cy), self._s(180), (60, 170, 190), 5)
            for i, dx in enumerate((-150, 0, 150)):
                h = self._s(180 if i == 1 else 135) * zoom
                w = self._s(44 if i == 1 else 32) * zoom
                y = cy - h / 2 + math.sin(t * 1.5 + i) * self._s(8)
                rect = pygame.Rect(int(cx + self._s(dx) - w / 2), int(y), int(w), int(h))
                pygame.draw.rect(self.screen, (35, 50, 68), rect)
                pygame.draw.rect(self.screen, (110, 230, 240), rect, width=2)

        elif visual == "golden_age":
            self._ring((cx - self._s(180), cy), self._s(95), t * 0.3, (140, 190, 230), True)
            self._station((cx + self._s(210), cy - self._s(20)), 75, True)
            for i in range(4):
                p = (progress * 1.4 + i * 0.25) % 1
                sx = cx - self._s(160) + p * self._s(350)
                sy = cy + math.sin(p * math.pi + i) * self._s(35)
                self._ship((sx, sy), 0, 11, (210, 225, 245), (100, 235, 255))

        elif visual == "gate_key":
            self._ring((cx + self._s(150), cy), self._s(110), t * 0.2, (110, 130, 155), False)
            kx = cx - self._s(130) + progress * self._s(110)
            ky = cy + math.sin(t * 3) * self._s(6)
            self._glow((kx, ky), self._s(75), (255, 200, 70), 5)
            pygame.draw.polygon(self.screen, (255, 225, 110), [(kx, ky - self._s(28)), (kx + self._s(18), ky), (kx, ky + self._s(28)), (kx - self._s(18), ky)])

        elif visual == "catastrophe":
            radius = int(self._s(40 + progress * 240))
            self._glow((cx, cy), radius, (255, 120, 60), 6)
            pygame.draw.circle(self.screen, (255, 210, 150), (cx, cy), max(4, int(self._s(50 * max(0, 1 - progress * 1.3)))))

        elif visual == "three_versions":
            for i, (dx, color) in enumerate(zip((-240, 0, 240), ((110,220,255), (170,150,140), (255,105,85)))):
                px = cx + self._s(dx)
                self._glow((px, cy), self._s(75), color, 4)
                pygame.draw.circle(self.screen, color, (px, cy), self._s(48), width=2)
                if i == 0:
                    pygame.draw.polygon(self.screen, color, [(px, cy-22), (px+16, cy+12), (px-16, cy+12)])
                elif i == 1:
                    pygame.draw.circle(self.screen, (90,95,105), (px,cy), self._s(20))
                else:
                    pygame.draw.line(self.screen, color, (px-22,cy-22), (px+22,cy+22), 3)
                    pygame.draw.line(self.screen, color, (px+22,cy-22), (px-22,cy+22), 3)

        elif visual == "gate_broken":
            self._ring((cx, cy), int(self._s(145) * zoom), t * 0.08, (105, 115, 130), False, True)

        elif visual == "ghost_station":
            self._station((cx, cy), int(115 * zoom), False)
            if int(t * 7) % 9 == 0:
                self._glow((cx, cy-self._s(85)), self._s(25), (255,80,70), 3)

        elif visual == "factions_birth":
            positions = [(-170,-70),(170,-70),(-170,70),(170,70)]
            colors = [(70,175,255),(255,145,60),(235,65,85),(120,215,165)]
            for (dx,dy), color in zip(positions, colors):
                px, py = cx+self._s(dx), cy+self._s(dy)
                self._glow((px,py), self._s(65), color, 4)
                pygame.draw.circle(self.screen, color, (px,py), self._s(26), width=2)

        elif visual in ("faction_helios", "faction_rebels"):
            color = (70,180,255) if visual == "faction_helios" else (255,145,55)
            self._glow((cx,cy), self._s(150), color, 5)
            if visual == "faction_helios":
                pts = [(cx + math.cos(i*math.pi/3)*self._s(75), cy + math.sin(i*math.pi/3)*self._s(75)) for i in range(6)]
                pygame.draw.polygon(self.screen, (25,45,70), pts)
                pygame.draw.polygon(self.screen, color, pts, width=3)
            else:
                pygame.draw.polygon(self.screen, color, [(cx,cy-self._s(75)),(cx+self._s(60),cy+self._s(55)),(cx,cy+self._s(25)),(cx-self._s(60),cy+self._s(55))], width=3)

        elif visual == "faction_pirates":
            color = (235,65,85)
            self._glow((cx,cy), self._s(140), color, 5)
            for ax, ay, ar in self.asteroids[:14]:
                px, py = cx+ax*self._s(340), cy+ay*self._s(150)
                pygame.draw.circle(self.screen,(75,68,72),(int(px),int(py)),self._s(ar))

        elif visual == "faction_loners":
            self._station((cx,cy), int(105*zoom), True, True)
            self._ship((cx-self._s(160)+math.sin(t)*self._s(20),cy+self._s(55)), -0.2, 13, (190,200,185), (120,215,165))

        elif visual == "mgd_legend":
            self._glow((cx,cy), self._s(170), (140,110,255), 6)
            for i in range(4):
                pygame.draw.circle(self.screen,(130,190,255),(cx,cy),self._s(45+i*26),width=1)

        elif visual == "mgd_rift":
            self._glow((cx,cy), self._s(180), (170,95,255), 6)
            pygame.draw.circle(self.screen,(90,170,255),(cx-self._s(210),cy),self._s(35),width=2)
            pygame.draw.circle(self.screen,(255,190,110),(cx+self._s(210),cy),self._s(35),width=2)
            pts=[]
            for i in range(13):
                k=i/12
                rx=cx-self._s(210)+k*self._s(420)
                ry=cy+math.sin(k*10+t*6)*self._s(24)*math.sin(k*math.pi)
                pts.append((rx,ry))
            pygame.draw.lines(self.screen,(220,180,255),False,pts,3)

        elif visual == "mgd_components":
            names=["Ядро питания","Навигация","Стабилизатор","Ключ-код"]
            colors=[(255,180,70),(80,210,255),(175,115,255),(110,240,175)]
            pygame.draw.circle(self.screen,(180,220,255),(cx,cy),self._s(24),width=2)
            for i in range(4):
                ang=t*0.6+i*math.pi/2
                px=cx+math.cos(ang)*self._s(135)
                py=cy+math.sin(ang)*self._s(95)
                pygame.draw.line(self.screen,(90,120,155),(cx,cy),(px,py),1)
                self._glow((px,py),self._s(42),colors[i],3)
                pygame.draw.circle(self.screen,colors[i],(int(px),int(py)),self._s(14))
                label=self.font_hint.render(names[i],True,(220,235,250))
                self.screen.blit(label,label.get_rect(center=(int(px),int(py+self._s(26)))))

        elif visual == "scattered_sector":
            for r in (70,130,190):
                pygame.draw.circle(self.screen,(45,70,100),(cx,cy),self._s(r),width=1)
            points=[(-140,-60,(70,180,255)),(150,-50,(175,115,255)),(-90,95,(255,180,70)),(120,85,(255,85,85))]
            for i,(dx,dy,color) in enumerate(points):
                px,py=cx+self._s(dx),cy+self._s(dy)
                pulse=int(self._s(10+5*math.sin(t*4+i)))
                self._glow((px,py),pulse*3,color,3)
                pygame.draw.circle(self.screen,color,(px,py),self._s(7))

        elif visual == "lost_ships":
            self._glow((cx,cy),self._s(160),(110,80,160),5)
            for dx,dy,ang in ((-170,-40,.5),(140,-70,2.3),(-80,75,-1.1),(180,60,1.8)):
                self._ship((cx+self._s(dx),cy+self._s(dy)),ang+math.sin(t*.5)*.1,16,(85,95,110),None)

        elif visual == "player_ship":
            sx=cx-self._s(120)+progress*self._s(160)
            sy=cy+self._s(35)-progress*self._s(45)
            self._glow((cx+self._s(260),cy-self._s(110)),self._s(120),(110,195,255),5)
            self._ship((sx,sy),-.26,24,(230,240,255),(90,225,255))

    def _wrap_text(self, text, max_width):
        words=text.split()
        lines=[]
        current=""
        for word in words:
            test=(current+" "+word).strip()
            if self.font_text.size(test)[0] <= max_width:
                current=test
            else:
                if current:
                    lines.append(current)
                current=word
        if current:
            lines.append(current)
        return lines

    def _draw_ui(self, scene, total_elapsed, total_duration, scene_elapsed, scene_duration):
        box_h=self._s(145)
        box_y=self.h-box_h-self._s(26)
        box_w=int(self.w*.82)
        box_x=(self.w-box_w)//2
        panel=pygame.Surface((box_w,box_h),pygame.SRCALPHA)
        pygame.draw.rect(panel,(8,12,24,205),(0,0,box_w,box_h),border_radius=12)
        pygame.draw.rect(panel,(70,130,190,120),(0,0,box_w,box_h),width=1,border_radius=12)
        self.screen.blit(panel,(box_x,box_y))

        title=self.font_title.render(f'{scene["id"]:02d} / {len(SCENES):02d}  {scene["title"]}',True,(115,210,255))
        self.screen.blit(title,(box_x+self._s(28),box_y+self._s(16)))

        for i,line in enumerate(self._wrap_text(scene["text"],box_w-self._s(56))):
            text=self.font_text.render(line,True,(235,240,248))
            self.screen.blit(text,(box_x+self._s(28),box_y+self._s(54+i*30)))

        prog=min(1.0,total_elapsed/max(.1,total_duration))
        pygame.draw.rect(self.screen,(30,45,70),(box_x,box_y+box_h+self._s(8),box_w,3))
        pygame.draw.rect(self.screen,(95,205,255),(box_x,box_y+box_h+self._s(8),int(box_w*prog),3))

        pygame.draw.rect(self.screen,(18,28,48),self.skip_button_rect,border_radius=self._s(10))
        pygame.draw.rect(self.screen,(95,205,255),self.skip_button_rect,width=max(1,self._s(2)),border_radius=self._s(10))
        skip_label=self.font_title.render("ПРОПУСТИТЬ",True,(235,240,248))
        self.screen.blit(skip_label,skip_label.get_rect(center=self.skip_button_rect.center))

    def run(self):
        clock=pygame.time.Clock()
        total_duration=sum(scene["duration"] for scene in SCENES)
        total_elapsed=0.0
        scene_index=0
        scene_elapsed=0.0

        while scene_index < len(SCENES):
            dt=min(clock.tick(60)/1000.0,0.1)
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    return False

                if event.type == pygame.MOUSEBUTTONDOWN:
                    if event.button == 1 and self.skip_button_rect.collidepoint(event.pos):
                        return True

                if event.type == pygame.FINGERDOWN:
                    touch_x = int(event.x * self.w)
                    touch_y = int(event.y * self.h)
                    if self.skip_button_rect.collidepoint(touch_x, touch_y):
                        return True

            scene=SCENES[scene_index]
            duration=max(.5,float(scene["duration"]))
            scene_elapsed += dt
            total_elapsed += dt

            if scene_elapsed >= duration:
                scene_elapsed -= duration
                scene_index += 1
                if scene_index >= len(SCENES):
                    break
                scene=SCENES[scene_index]
                duration=max(.5,float(scene["duration"]))

            progress=min(1.0,scene_elapsed/duration)

            self.screen.fill((5,8,17))
            for star in self.stars:
                star[0]-=star[3]*dt
                if star[0]<0:
                    star[0]=self.w
                b=star[4]
                pygame.draw.circle(self.screen,(b,b,min(255,b+15)),(int(star[0]),int(star[1])),star[2])

            self._draw_visual(scene["visual"],total_elapsed,progress)
            self.screen.blit(self.vignette,(0,0))
            self._draw_ui(scene,total_elapsed,total_duration,scene_elapsed,duration)

            fade_time=min(.75,duration*.22)
            alpha=0
            if scene_elapsed < fade_time:
                alpha=int(255*(1-scene_elapsed/fade_time))
            elif scene_elapsed > duration-fade_time:
                alpha=int(255*(scene_elapsed-(duration-fade_time))/fade_time)
            if alpha>0:
                self.fade_surf.set_alpha(max(0,min(255,alpha)))
                self.screen.blit(self.fade_surf,(0,0))

            pygame.display.flip()

        return True


def run_intro(screen):
    return IntroCutscene(screen).run()


if __name__ == "__main__":
    pygame.init()
    pygame.font.init()
    test_screen=pygame.display.set_mode((1280,720))
    pygame.display.set_caption("Эхо аномалии — Интро")
    run_intro(test_screen)
    pygame.quit()
