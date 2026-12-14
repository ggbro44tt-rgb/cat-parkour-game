import math
import random
import tkinter as tk

# Строки через \uXXXX гарантируют правильный русский текст в любой кодировке Windows / IDLE
TXT_TITLE = "\u041a\u043e\u0442-\u043f\u0430\u0440\u043a\u0443\u0440\u0449\u0438\u043a: \u043f\u043e\u0431\u0435\u0433 \u043e\u0442 \u0441\u043e\u0431\u0430\u043a \u0438 \u043c\u044f\u0442\u0430"
TXT_MENU_SUB = "\u041f\u0440\u044b\u0433\u0430\u0439 \u043f\u043e \u043a\u0440\u044b\u0448\u0430\u043c, \u0441\u043e\u0431\u0438\u0440\u0430\u0439 \u043c\u044f\u0442\u0443, \u0443\u0431\u0435\u0433\u0430\u0439 \u043e\u0442 \u0441\u043e\u0431\u0430\u043a \u0438 \u0432\u0435\u0440\u043d\u0438\u0441\u044c \u043a \u0445\u043e\u0437\u044f\u0439\u043a\u0435!"
TXT_MENU_START = "[ Enter / Space ] \u2014 \u041d\u0430\u0447\u0430\u0442\u044c \u0438\u0433\u0440\u0443"
TXT_MENU_SKIN = "[ C ] \u2014 \u0421\u043c\u0435\u043d\u0438\u0442\u044c \u0441\u043a\u0438\u043d \u043a\u043e\u0442\u0430"
TXT_MENU_FULL = "[ F11 ] \u2014 \u041f\u043e\u043b\u043d\u043e\u044d\u043a\u0440\u0430\u043d\u043d\u044b\u0439 \u0440\u0435\u0436\u0438\u043c"
TXT_MENU_CTRL = (
    "A/D \u0438\u043b\u0438 \u2190/\u2192 \u2014 \u0431\u0435\u0433   |   "
    "W/\u2191/Space \u2014 \u0434\u0432\u043e\u0439\u043d\u043e\u0439 \u043f\u0440\u044b\u0436\u043e\u043a   |   "
    "Shift/E \u2014 \u0440\u044b\u0432\u043e\u043a"
)

TXT_BOOST = "  |  \u041c\u042f\u0422\u0410 ({sec}\u0441)"
TXT_SEC = "\u0441"
TXT_BOSS_TAG = "\u0411\u041e\u0421\u0421-\u041f\u0401\u0421"
TXT_BOSS_WARN = "\u041e\u0421\u0422\u041e\u0420\u041e\u0416\u041d\u041e: \u041d\u0410 \u0423\u0420\u041e\u0412\u041d\u0415 \u0411\u041e\u0421\u0421! \u0421\u041e\u0411\u0415\u0420\u0418 \u0412\u0421\u042e \u041c\u042f\u0422\u0423 \u0418 \u041d\u0415 \u041f\u041e\u041f\u0410\u0414\u0410\u0419\u0421\u042f!"

TXT_HUD_FMT = (
    "\u0423\u0440\u043e\u0432\u0435\u043d\u044c: {level}/{total}   "
    "\u041e\u0447\u043a\u0438: {score}   "
    "\u0416\u0438\u0437\u043d\u0438: {hearts}   "
    "\u041c\u044f\u0442\u044b: {catnips}   "
    "\u0421\u043a\u0438\u043d [C]: {skin}{boost}"
)
TXT_HELP = (
    "A/D \u0438\u043b\u0438 \u2190/\u2192 \u2014 \u0431\u0435\u0433   |   "
    "W/\u2191/Space \u2014 \u043f\u0440\u044b\u0436\u043e\u043a (x2)   |   "
    "Shift/E \u2014 \u0440\u044b\u0432\u043e\u043a   |   "
    "C \u2014 \u0441\u043a\u0438\u043d   |   "
    "F11 \u2014 \u043f\u043e\u043b\u043d\u044b\u0439 \u044d\u043a\u0440\u0430\u043d   |   "
    "\u041f\u043e\u0433\u043e\u043d\u044f \u0441\u043e\u0431\u0430\u043a ~5.5 \u0441\u0435\u043a"
)
TXT_CLEAR_1 = "\u0412\u0441\u044f \u043c\u044f\u0442\u0430 \u0441\u043e\u0431\u0440\u0430\u043d\u0430! \u0423\u0440\u043e\u0432\u0435\u043d\u044c {level} \u043f\u0440\u043e\u0439\u0434\u0435\u043d!"
TXT_CLEAR_2 = "\u0413\u043e\u0442\u043e\u0432\u0438\u043c \u0441\u043b\u0435\u0434\u0443\u044e\u0449\u0438\u0439 \u0443\u0440\u043e\u0432\u0435\u043d\u044c..."
TXT_FINAL_CLEAR_1 = "\u041f\u043e\u0431\u0435\u0434\u0430! \u0412\u0441\u0435 \u0443\u0440\u043e\u0432\u043d\u0438 \u0438 \u0431\u043e\u0441\u0441 \u043f\u0440\u043e\u0439\u0434\u0435\u043d\u044b!"
TXT_FINAL_CLEAR_2 = "\u041a\u043e\u0442 \u0431\u0435\u0436\u0438\u0442 \u0434\u043e\u043c\u043e\u0439 \u043a \u0445\u043e\u0437\u044f\u0439\u043a\u0435..."
TXT_OVER_1 = "\u0421\u043e\u0431\u0430\u043a\u0438 \u0434\u043e\u0433\u043d\u0430\u043b\u0438 \u043a\u043e\u0442\u0430!"
TXT_OVER_2 = "\u0418\u0442\u043e\u0433\u043e\u0432\u044b\u0439 \u0441\u0447\u0451\u0442: {score}   |   \u0423\u0440\u043e\u0432\u0435\u043d\u044c: {level}"
TXT_OVER_3 = "\u041d\u0430\u0436\u043c\u0438\u0442\u0435 R \u0438\u043b\u0438 Space \u0434\u043b\u044f \u0440\u0435\u0441\u0442\u0430\u0440\u0442\u0430"

TXT_ROOM_TITLE = "\u041a\u043e\u043c\u043d\u0430\u0442\u0430 \u0445\u043e\u0437\u044f\u0439\u043a\u0438"
TXT_ROOM_HELP = (
    "A/D \u2014 \u043f\u0440\u043e\u0433\u0443\u043b\u043a\u0430 \u043f\u043e \u043a\u043e\u043c\u043d\u0430\u0442\u0435   |   "
    "E \u2014 \u043f\u043e\u0441\u043f\u0430\u0442\u044c \u043d\u0430 \u043a\u0440\u043e\u0432\u0430\u0442\u0438 / \u0441\u0442\u0430\u0442\u0438\u0441\u0442\u0438\u043a\u0430 \u043d\u0430 \u041f\u041a   |   "
    "C \u2014 \u0441\u043a\u0438\u043d   |   "
    "R \u2014 \u043d\u043e\u0432\u044b\u0439 \u0437\u0430\u0431\u0435\u0433   |   "
    "M \u2014 \u0432 \u043c\u0435\u043d\u044e"
)
TXT_BED_HINT = "[ E ] \u041f\u043e\u0441\u043f\u0430\u0442\u044c \u043d\u0430 \u043a\u0440\u043e\u0432\u0430\u0442\u0438 (\u0432\u043e\u0441\u0441\u0442\u0430\u043d\u043e\u0432\u0438\u0442\u044c \u0436\u0438\u0437\u043d\u0438)"
TXT_PC_HINT = "[ E ] \u041f\u043e\u0441\u043c\u043e\u0442\u0440\u0435\u0442\u044c \u0441\u0442\u0430\u0442\u0438\u0441\u0442\u0438\u043a\u0443 \u043d\u0430 \u041f\u041a"
TXT_SLEEPING = "\u041a\u043e\u0442 \u0441\u043b\u0430\u0434\u043a\u043e \u0441\u043f\u0438\u0442... \u0416\u0438\u0437\u043d\u0438 \u0432\u043e\u0441\u0441\u0442\u0430\u043d\u043e\u0432\u043b\u0435\u043d\u044b!"
TXT_CUDDLE_MSG = "\u0425\u043e\u0437\u044f\u0439\u043a\u0430 \u0432\u0437\u044f\u043b\u0430 \u043a\u043e\u0442\u0438\u043a\u0430 \u043d\u0430 \u0440\u0443\u043a\u0438 \u0438 \u0442\u0438\u0441\u043a\u0430\u0435\u0442! \u2665"

TXT_PC_HEADER = "\u041a\u041e\u041c\u041f\u042c\u042e\u0422\u0415\u0420 \u0425\u041e\u0417\u042f\u0419\u041a\u0418 \u2014 \u0421\u0422\u0410\u0422\u0418\u0421\u0422\u0418\u041a\u0410 \u0417\u0410\u0411\u0415\u0413\u0410"
TXT_PC_STAT_1 = "\u0421\u043e\u0431\u0440\u0430\u043d\u043e \u043a\u043e\u0448\u0430\u0447\u044c\u0435\u0439 \u043c\u044f\u0442\u044b: {total_mint}"
TXT_PC_STAT_2 = "\u041c\u0430\u043a\u0441. \u043a\u043e\u043c\u0431\u043e \u043c\u044f\u0442\u044b \u0431\u0435\u0437 \u0443\u0440\u043e\u043d\u0430: {max_combo}"
TXT_PC_STAT_3 = "\u0418\u0442\u043e\u0433\u043e\u0432\u044b\u0439 \u0441\u0447\u0451\u0442: {score}"
TXT_PC_CLOSE = "\u041d\u0430\u0436\u043c\u0438\u0442\u0435 E \u0438\u043b\u0438 Esc, \u0447\u0442\u043e\u0431\u044b \u0437\u0430\u043a\u0440\u044b\u0442\u044c"

CAT_SKINS = [
    {
        "name": "\u0420\u044b\u0436\u0438\u0439",
        "body": "#F5A623",
        "outline": "#9E5B00",
        "ear_inner": "#FFD1DC",
        "eye": "#111111",
        "stripe": "#D47A00",
    },
    {
        "name": "\u0427\u0451\u0440\u043d\u044b\u0439 \u043d\u0438\u043d\u0434\u0437\u044f",
        "body": "#262B36",
        "outline": "#0E1117",
        "ear_inner": "#5C677D",
        "eye": "#4DFF88",
        "stripe": "#3B4252",
    },
    {
        "name": "\u0411\u0435\u043b\u044b\u0439 \u0441\u043d\u0435\u0436\u043e\u043a",
        "body": "#F4F6FA",
        "outline": "#9AA5B8",
        "ear_inner": "#FFB7C5",
        "eye": "#38B6FF",
        "stripe": "#DCE3EE",
    },
    {
        "name": "\u0421\u0438\u0430\u043c\u0441\u043a\u0438\u0439",
        "body": "#E6D2B5",
        "outline": "#5C4033",
        "ear_inner": "#8D6E63",
        "eye": "#00D4FF",
        "stripe": "#5C4033",
    },
    {
        "name": "\u0421\u0435\u0440\u044b\u0439 \u043f\u043e\u043b\u043e\u0441\u0430\u0442\u0438\u043a",
        "body": "#8D99AE",
        "outline": "#4A5568",
        "ear_inner": "#F4ACB7",
        "eye": "#FFD166",
        "stripe": "#5C677D",
    },
]


class CatParkourGame:
    BASE_W = 1280
    BASE_H = 720
    FPS_MS = 16
    CHASE_DURATION_SEC = 5.5
    TOTAL_LEVELS = 3
    CATNIP_DURATION_FRAMES = 125  # ~2.0 секунды
    JUMP_DELAY_FRAMES = 6         # ~95 мс лёгкая задержка перед отрывом
    IDLE_CUDDLE_SEC = 60.0        # 1 минута бездействия в комнате хозяйки

    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title(TXT_TITLE)
        self.root.configure(bg="#121824")
        self.root.geometry(f"{self.BASE_W}x{self.BASE_H}")

        self.is_fullscreen = False
        self.canvas = tk.Canvas(
            root,
            width=self.BASE_W,
            height=self.BASE_H,
            bg="#1B2434",
            highlightthickness=0,
        )
        self.canvas.pack(fill=tk.BOTH, expand=True)

        self.keys = set()
        self.state = "menu"  # "menu", "play", "window_cutscene", "room"
        self.level = 1
        self.score = 0
        self.lives = 3
        self.skin_index = 0
        self.game_over = False
        self.level_clear_timer = 0
        self.tick = 0

        # Статистика забега для компьютера хозяйки
        self.total_catnip_collected = 0
        self.no_hit_catnip_combo = 0
        self.max_no_hit_catnip_combo = 0

        # Состояние анимации прыжка в окно и комнаты хозяйки
        self.cutscene_timer = 0
        self.room_sleeping = False
        self.room_pc_open = False
        self.room_idle_timer = 0.0

        # Состояние хозяйки (в стиле референса: розовые волосы, заколка-сердечко, синий пиджак, красный бант)
        self.owner = {
            "home_x": 270.0,
            "x": 270.0,
            "y": 465.0,
            "facing": 1,
            "state": "idle",  # "idle", "walk_to_cat", "pickup", "cuddle", "put_down", "walk_back"
            "walk_phase": 0.0,
            "anim_t": 0.0,
            "cuddle_timer": 0.0,
        }

        self.cat = {
            "x": 70.0,
            "y": 600.0,
            "w": 34,
            "h": 28,
            "vx": 0.0,
            "vy": 0.0,
            "facing": 1,
            "on_ground": False,
            "jumps_left": 2,
            "jump_windup": 0,
            "pending_double_jump": False,
            "dash_timer": 0,
            "dash_cooldown": 0,
            "invuln_timer": 0,
            "catnip_boost_timer": 0,
        }

        self.platforms = []
        self.catnips = []
        self.dogs = []
        self.particles = []

        self._bind_events()
        self._loop()

    def _bind_events(self):
        self.root.bind("<KeyPress>", self._on_key_down)
        self.root.bind("<KeyRelease>", self._on_key_up)
        self.root.bind("<F11>", self._toggle_fullscreen)
        self.root.bind("<Escape>", self._on_escape)

    def _toggle_fullscreen(self, event=None):
        self.is_fullscreen = not self.is_fullscreen
        self.root.attributes("-fullscreen", self.is_fullscreen)
        return "break"

    def _on_escape(self, event=None):
        if self.state == "room" and self.room_pc_open:
            self.room_pc_open = False
            return "break"
        if self.is_fullscreen:
            self.is_fullscreen = False
            self.root.attributes("-fullscreen", False)
        return "break"

    def _on_key_down(self, event):
        key = event.keysym.lower()
        self.keys.add(key)

        if key == "c":
            self.skin_index = (self.skin_index + 1) % len(CAT_SKINS)
            if self.state in ("play", "room"):
                self._spawn_particles(
                    self.cat["x"] + self.cat["w"] / 2,
                    self.cat["y"] + self.cat["h"] / 2,
                    CAT_SKINS[self.skin_index]["body"],
                    8,
                )
            return

        if self.state == "menu":
            if key in ("return", "space"):
                self.start_new_run()
            return

        if self.state == "room":
            if key == "m":
                self.state = "menu"
                self.room_pc_open = False
                self.room_sleeping = False
                return
            if key == "r":
                self.start_new_run()
                return
            if key == "e":
                self._handle_room_interact()
                return
            if self.room_pc_open and key in ("space", "return"):
                self.room_pc_open = False
                return
            if not self.room_pc_open and key in ("w", "up", "space"):
                self._interrupt_owner_cuddle()
                self._try_jump()
            return

        if self.state == "play":
            if self.game_over and key in ("r", "return", "space"):
                self.start_new_run()
                return
            if key in ("w", "up", "space"):
                self._try_jump()
            elif key in ("shift_l", "shift_r", "e", "down", "s"):
                self._try_dash()

    def _on_key_up(self, event):
        self.keys.discard(event.keysym.lower())

    def start_new_run(self):
        self.state = "play"
        self.level = 1
        self.score = 0
        self.lives = 3
        self.game_over = False
        self.level_clear_timer = 0
        self.total_catnip_collected = 0
        self.no_hit_catnip_combo = 0
        self.max_no_hit_catnip_combo = 0
        self.particles.clear()
        self._load_level(self.level)

    def _load_level(self, lvl: int):
        ground = (0, self.BASE_H - 44, self.BASE_W, 44)
        # Уровни выстроены ровными ярусами по высоте, чтобы собаки могли перепрыгивать за котом
        layouts = [
            # Уровень 1
            [
                ground,
                (70, 565, 290, 16),
                (430, 565, 310, 16),
                (820, 565, 370, 16),
                (150, 445, 300, 16),
                (530, 445, 310, 16),
                (910, 445, 290, 16),
                (80, 325, 280, 16),
                (440, 325, 320, 16),
                (840, 325, 340, 16),
                (260, 210, 320, 16),
                (670, 210, 330, 16),
            ],
            # Уровень 2
            [
                ground,
                (60, 565, 270, 16),
                (400, 565, 280, 16),
                (750, 565, 270, 16),
                (1060, 565, 170, 16),
                (180, 445, 280, 16),
                (530, 445, 290, 16),
                (890, 445, 310, 16),
                (70, 325, 270, 16),
                (410, 325, 290, 16),
                (770, 325, 290, 16),
                (230, 205, 300, 16),
                (630, 205, 310, 16),
            ],
            # Уровень 3: Арена Босса-пса
            [
                ground,
                (60, 565, 330, 16),
                (470, 565, 340, 16),
                (890, 565, 330, 16),
                (160, 445, 340, 16),
                (580, 445, 340, 16),
                (970, 445, 250, 16),
                (70, 325, 330, 16),
                (480, 325, 340, 16),
                (900, 325, 310, 16),
                (270, 205, 340, 16),
                (690, 205, 340, 16),
            ],
        ]
        self.platforms = layouts[(lvl - 1) % len(layouts)]

        self.cat["x"] = 60.0
        self.cat["y"] = float(self.BASE_H - 44 - self.cat["h"])
        self.cat["vx"] = 0.0
        self.cat["vy"] = 0.0
        self.cat["facing"] = 1
        self.cat["on_ground"] = True
        self.cat["jumps_left"] = 2
        self.cat["jump_windup"] = 0
        self.cat["pending_double_jump"] = False
        self.cat["dash_timer"] = 0
        self.cat["dash_cooldown"] = 0
        self.cat["invuln_timer"] = 50
        self.cat["catnip_boost_timer"] = 0

        self.catnips = []
        for idx, (px, py, pw, _) in enumerate(self.platforms):
            if idx == 0:
                continue
            count = 2 if pw >= 260 else 1
            for i in range(count):
                if count > 1:
                    cx = px + 45 + i * ((pw - 90) / (count - 1))
                else:
                    cx = px + pw / 2
                cy = py - 22
                self.catnips.append({"x": cx, "y": cy, "phase": random.uniform(0, math.tau)})

        self.dogs = []
        candidate_plats = self.platforms[1:]

        if lvl == self.TOTAL_LEVELS:
            # Босс-пёс на верхнем ярусе
            boss_plat = candidate_plats[-1]
            bpx, bpy, bpw, _ = boss_plat
            self.dogs.append(
                {
                    "x": bpx + bpw * 0.5,
                    "y": bpy - 40,
                    "w": 62,
                    "h": 40,
                    "vx": -3.1,
                    "vy": 0.0,
                    "facing": -1,
                    "plat_min_x": bpx + 8,
                    "plat_max_x": bpx + bpw - 70,
                    "base_speed": 2.85,
                    "jump_cd": 25,
                    "land_stun": 0,
                    "drop_through_y": 0.0,
                    "chase_timer": 0.0,
                    "last_known_x": bpx + bpw * 0.5,
                    "last_known_y": bpy - 40,
                    "is_boss": True,
                }
            )
            guard_count = 3
            speed_base = 2.15
        else:
            guard_count = 3 + lvl
            speed_base = 1.85 + lvl * 0.22

        for i in range(guard_count):
            plat = candidate_plats[(i * 2 + 1) % len(candidate_plats)]
            px, py, pw, _ = plat
            facing = 1 if i % 2 == 0 else -1
            start_x = px + pw * 0.5
            start_y = py - 24
            self.dogs.append(
                {
                    "x": start_x,
                    "y": start_y,
                    "w": 36,
                    "h": 24,
                    "vx": speed_base * facing,
                    "vy": 0.0,
                    "facing": facing,
                    "plat_min_x": px + 6,
                    "plat_max_x": px + pw - 42,
                    "base_speed": speed_base,
                    "jump_cd": random.randint(25, 60),
                    "land_stun": 0,
                    "drop_through_y": 0.0,
                    "chase_timer": 0.0,
                    "last_known_x": start_x,
                    "last_known_y": start_y,
                    "is_boss": False,
                }
            )

    def _start_window_cutscene(self):
        self.state = "window_cutscene"
        self.cutscene_timer = 0
        self.particles.clear()
        self.cat["x"] = 180.0
        self.cat["y"] = 580.0
        self.cat["vx"] = 0.0
        self.cat["vy"] = 0.0
        self.cat["facing"] = 1

    def _enter_owner_room(self):
        self.state = "room"
        self.room_sleeping = False
        self.room_pc_open = False
        self.room_idle_timer = 0.0
        self.cat["x"] = 1010.0
        self.cat["y"] = 552.0
        self.cat["vx"] = 0.0
        self.cat["vy"] = 0.0
        self.cat["facing"] = -1
        self.cat["on_ground"] = True
        self.cat["jumps_left"] = 2
        self.cat["jump_windup"] = 0
        self.owner["x"] = self.owner["home_x"]
        self.owner["y"] = 465.0
        self.owner["facing"] = 1
        self.owner["state"] = "idle"
        self.owner["walk_phase"] = 0.0
        self.owner["anim_t"] = 0.0
        self.owner["cuddle_timer"] = 0.0

    def _handle_room_interact(self):
        if self.room_pc_open:
            self.room_pc_open = False
            return
        self._interrupt_owner_cuddle()
        cat_cx = self.cat["x"] + self.cat["w"] / 2
        # Кровать слева-центр (x: 410..630)
        if 395 <= cat_cx <= 645:
            self.room_sleeping = not self.room_sleeping
            if self.room_sleeping:
                self.lives = 3
                self.cat["x"] = 505.0
                self.cat["y"] = 516.0
                self._spawn_particles(522, 510, "#A8E6CF", 12)
            else:
                self.cat["y"] = 552.0
            return
        # Компьютер хозяйки справа-центр (x: 710..870)
        if 695 <= cat_cx <= 885:
            self.room_sleeping = False
            self.room_pc_open = True
            return

    def _interrupt_owner_cuddle(self):
        self.room_idle_timer = 0.0
        if self.owner["state"] in ("walk_to_cat", "pickup", "cuddle"):
            if self.owner["state"] in ("pickup", "cuddle"):
                self.owner["state"] = "put_down"
                self.owner["anim_t"] = 0.0
            else:
                self.owner["state"] = "walk_back"

    def _try_jump(self):
        if self.game_over or self.level_clear_timer > 0 or self.room_sleeping:
            return
        if self.cat["jump_windup"] > 0:
            return
        if self.cat["jumps_left"] > 0:
            is_double = not self.cat["on_ground"] and self.cat["jumps_left"] == 1
            self.cat["jump_windup"] = self.JUMP_DELAY_FRAMES
            self.cat["pending_double_jump"] = is_double

    def _execute_jump(self):
        is_double = self.cat["pending_double_jump"]
        self.cat["vy"] = -10.3 if not is_double else -9.5
        self.cat["on_ground"] = False
        self.cat["jumps_left"] = max(0, self.cat["jumps_left"] - 1)
        self._spawn_particles(
            self.cat["x"] + self.cat["w"] / 2,
            self.cat["y"] + self.cat["h"],
            "#A8E6CF" if is_double else "#F6D365",
            6,
        )

    def _try_dash(self):
        if self.game_over or self.level_clear_timer > 0:
            return
        if self.cat["dash_cooldown"] <= 0 and self.cat["dash_timer"] <= 0:
            self.cat["dash_timer"] = 10
            self.cat["dash_cooldown"] = 36
            self.cat["vy"] = min(self.cat["vy"], -1.2)
            self._spawn_particles(
                self.cat["x"] + self.cat["w"] / 2,
                self.cat["y"] + self.cat["h"] / 2,
                "#74EBD5",
                8,
            )

    def _spawn_particles(self, x, y, color, count=6):
        for _ in range(count):
            ang = random.uniform(0, math.tau)
            spd = random.uniform(1.2, 4.0)
            self.particles.append(
                {
                    "x": x,
                    "y": y,
                    "vx": math.cos(ang) * spd,
                    "vy": math.sin(ang) * spd - 1.0,
                    "life": random.randint(14, 24),
                    "color": color,
                }
            )

    @staticmethod
    def _dog_sees_cat(dog, cat_cx, cat_cy) -> bool:
        dog_cx = dog["x"] + dog["w"] / 2
        dog_cy = dog["y"] + dog["h"] / 2
        dx = cat_cx - dog_cx
        dy = cat_cy - dog_cy

        in_front = (dx > 0 and dog["facing"] == 1) or (dx < 0 and dog["facing"] == -1)
        if not in_front:
            return False

        dist_x = abs(dx)
        is_hunting = dog["chase_timer"] > 0

        if dog["is_boss"]:
            max_dist = 490 if is_hunting else 310
            vert_base = 80 if is_hunting else 36
            vert_slope = 0.42 if is_hunting else 0.16
        elif is_hunting:
            max_dist = 410
            vert_base = 70
            vert_slope = 0.38
        else:
            # Режим спокойствия: видит хуже и ближе
            max_dist = 215
            vert_base = 28
            vert_slope = 0.13

        if dist_x > max_dist:
            return False

        max_vert_offset = vert_base + dist_x * vert_slope
        return abs(dy) <= max_vert_offset

    def _find_platform_under(self, cx, bottom_y):
        best = None
        for idx, (px, py, pw, _) in enumerate(self.platforms):
            if px <= cx <= px + pw and abs(bottom_y - py) <= 10:
                best = (idx, px, py, pw)
                break
        return best

    def _choose_step_platform_up(self, dog_cx, dog_bottom, target_x, target_y):
        # Ищем достижимую платформу выше текущей, ведущую к коту
        best_plat = None
        best_score = 1e9
        for idx, (px, py, pw, _) in enumerate(self.platforms):
            if idx == 0:
                continue
            dy_up = dog_bottom - py
            if 35 <= dy_up <= 165:
                plat_cx = px + pw / 2
                horiz_gap = max(0.0, max(px - dog_cx, dog_cx - (px + pw)))
                if horiz_gap <= 260:
                    score = abs(plat_cx - target_x) + abs(py - target_y) * 0.7 + horiz_gap * 0.6
                    if score < best_score:
                        best_score = score
                        best_plat = (px, py, pw)
        return best_plat

    def _update(self):
        dt = self.FPS_MS / 1000.0
        self.tick += 1
        self._update_particles()

        if self.state == "menu":
            return

        if self.state == "window_cutscene":
            self._update_window_cutscene()
            return

        if self.state == "room":
            self._update_owner_room(dt)
            return

        # state == "play"
        if self.game_over:
            return

        if self.level_clear_timer > 0:
            self.level_clear_timer -= 1
            if self.level_clear_timer == 0:
                if self.level < self.TOTAL_LEVELS:
                    self.level += 1
                    self._load_level(self.level)
                else:
                    self._start_window_cutscene()
            return

        c = self.cat
        if c["dash_cooldown"] > 0:
            c["dash_cooldown"] -= 1
        if c["invuln_timer"] > 0:
            c["invuln_timer"] -= 1
        if c["catnip_boost_timer"] > 0:
            c["catnip_boost_timer"] -= 1

        if c["jump_windup"] > 0:
            c["jump_windup"] -= 1
            if c["jump_windup"] == 0:
                self._execute_jump()

        move_dir = 0
        if "a" in self.keys or "left" in self.keys:
            move_dir -= 1
        if "d" in self.keys or "right" in self.keys:
            move_dir += 1

        if move_dir != 0:
            c["facing"] = move_dir

        # Ослабленный эффект мяты (+18% к скорости)
        boost_mult = 1.18 if c["catnip_boost_timer"] > 0 else 1.0
        base_run_speed = 5.4 * boost_mult

        if c["dash_timer"] > 0:
            c["dash_timer"] -= 1
            c["vx"] = c["facing"] * 12.2
        else:
            c["vx"] = move_dir * base_run_speed

        c["vy"] = min(c["vy"] + 0.56, 13.5)

        c["x"] += c["vx"]
        if c["x"] < 8:
            c["x"] = 8.0
        elif c["x"] + c["w"] > self.BASE_W - 8:
            c["x"] = float(self.BASE_W - 8 - c["w"])

        prev_bottom = c["y"] + c["h"]
        c["y"] += c["vy"]
        c["on_ground"] = False

        if c["vy"] >= 0:
            new_bottom = c["y"] + c["h"]
            for px, py, pw, _ in self.platforms:
                within_x = (c["x"] + c["w"] - 6) > px and (c["x"] + 6) < (px + pw)
                crossed_top = prev_bottom <= py + 6 and new_bottom >= py
                if within_x and crossed_top:
                    c["y"] = float(py - c["h"])
                    c["vy"] = 0.0
                    c["on_ground"] = True
                    c["jumps_left"] = 2
                    break

        cat_cx = c["x"] + c["w"] / 2
        cat_cy = c["y"] + c["h"] / 2
        cat_bottom = c["y"] + c["h"]
        cat_plat = self._find_platform_under(cat_cx, cat_bottom)

        remaining_catnip = []
        for item in self.catnips:
            dist = math.hypot(cat_cx - item["x"], cat_cy - item["y"])
            if dist < 28:
                self.score += 100 * self.level
                self.total_catnip_collected += 1
                self.no_hit_catnip_combo += 1
                if self.no_hit_catnip_combo > self.max_no_hit_catnip_combo:
                    self.max_no_hit_catnip_combo = self.no_hit_catnip_combo
                c["catnip_boost_timer"] = self.CATNIP_DURATION_FRAMES
                self._spawn_particles(item["x"], item["y"], "#52D681", 10)
            else:
                remaining_catnip.append(item)
        self.catnips = remaining_catnip

        if not self.catnips:
            self.score += 250 * self.level
            self.level_clear_timer = 75
            return

        for d in self.dogs:
            if d["jump_cd"] > 0:
                d["jump_cd"] -= 1
            if d["land_stun"] > 0:
                d["land_stun"] -= 1

            sees_cat = self._dog_sees_cat(d, cat_cx, cat_cy)
            if sees_cat:
                d["chase_timer"] = self.CHASE_DURATION_SEC
                d["last_known_x"] = cat_cx
                d["last_known_y"] = cat_cy
            elif d["chase_timer"] > 0:
                d["chase_timer"] = max(0.0, d["chase_timer"] - dt)
                if math.hypot(cat_cx - d["last_known_x"], cat_cy - d["last_known_y"]) < 170:
                    d["last_known_x"] = cat_cx
                    d["last_known_y"] = cat_cy

            dog_cx = d["x"] + d["w"] / 2
            dog_cy = d["y"] + d["h"] / 2
            dog_bottom = d["y"] + d["h"]
            dog_plat = self._find_platform_under(dog_cx, dog_bottom)

            if sees_cat or d["chase_timer"] > 0:
                target_x = cat_cx if sees_cat else d["last_known_x"]
                target_y = cat_cy if sees_cat else d["last_known_y"]
                dx = target_x - dog_cx
                dy = target_y - dog_cy
                speed = d["base_speed"] * (1.42 if sees_cat else 1.28)

                if d["vy"] == 0:
                    # Цель ниже собаки -> спускаемся вниз (только если кот в зоне видимости)
                    if sees_cat and dy > 34 and dog_plat is not None and dog_plat[0] > 0:
                        if abs(dx) > 10:
                            d["facing"] = 1 if dx > 0 else -1
                        d["vx"] = d["facing"] * speed * 1.15
                        if abs(dx) < 130:
                            d["drop_through_y"] = dog_plat[2] + 6
                            d["vy"] = 1.8
                    # Цель выше собаки -> выбираем платформу-ступеньку и запрыгиваем на неё
                    elif dy < -28:
                        step_plat = (
                            (cat_plat[1], cat_plat[2], cat_plat[3])
                            if (cat_plat is not None and 30 <= (dog_bottom - cat_plat[2]) <= 165)
                            else self._choose_step_platform_up(dog_cx, dog_bottom, target_x, target_y)
                        )
                        if step_plat is not None:
                            spx, spy, spw = step_plat
                            aim_x = max(spx + 24, min(spx + spw - 24, target_x))
                            aim_dx = aim_x - dog_cx
                            if abs(aim_dx) > 8:
                                d["facing"] = 1 if aim_dx > 0 else -1
                            d["vx"] = d["facing"] * speed
                            horiz_dist = abs(aim_dx)
                            if d["jump_cd"] == 0 and horiz_dist <= 230:
                                dy_up = max(40.0, dog_bottom - spy)
                                d["vy"] = -min(12.2, max(8.8, math.sqrt(2 * 0.52 * (dy_up + 34))))
                                d["vx"] = d["facing"] * max(speed * 1.25, min(6.6, horiz_dist / 24.0))
                                d["jump_cd"] = 34
                        else:
                            if abs(dx) > 8:
                                d["facing"] = 1 if dx > 0 else -1
                            d["vx"] = d["facing"] * speed
                    # Цель на том же ярусе -> бежим по пятам и перепрыгиваем разрыв между платформами
                    else:
                        if abs(dx) > 8:
                            d["facing"] = 1 if dx > 0 else -1
                        d["vx"] = d["facing"] * speed
                        near_edge = (
                            (d["facing"] == 1 and d["x"] >= d["plat_max_x"] - 14)
                            or (d["facing"] == -1 and d["x"] <= d["plat_min_x"] + 14)
                        )
                        if near_edge and d["jump_cd"] == 0 and abs(dx) > 30:
                            d["vy"] = -8.6
                            d["vx"] = d["facing"] * max(speed * 1.3, 5.2)
                            d["jump_cd"] = 32
                else:
                    # В полёте подруливаем в сторону цели, не перелетая выше неё
                    if abs(dx) > 10:
                        d["facing"] = 1 if dx > 0 else -1
                        d["vx"] = d["facing"] * max(abs(d["vx"]), speed * 1.15)
            else:
                # Режим спокойствия (патруль)
                speed = d["base_speed"] * 0.82
                if d["x"] <= d["plat_min_x"]:
                    d["facing"] = 1
                elif d["x"] >= d["plat_max_x"]:
                    d["facing"] = -1
                d["vx"] = d["facing"] * speed

            d["vy"] = min(d["vy"] + 0.52, 12.5)
            d["x"] += d["vx"]
            d["y"] += d["vy"]

            if d["x"] < 8:
                d["x"] = 8.0
                d["facing"] = 1
            elif d["x"] + d["w"] > self.BASE_W - 8:
                d["x"] = float(self.BASE_W - 8 - d["w"])
                d["facing"] = -1

            d_prev_b = dog_bottom
            d_new_b = d["y"] + d["h"]
            if d["vy"] >= 0:
                for px, py, pw, _ in self.platforms:
                    if py < d["drop_through_y"]:
                        continue
                    if (d["x"] + d["w"] - 4) > px and (d["x"] + 4) < (px + pw):
                        if d_prev_b <= py + 6 and d_new_b >= py:
                            if d["vy"] > 2.5:
                                # Короткая задержка после приземления, чтобы не кусал мгновенно
                                d["land_stun"] = 20
                            d["y"] = float(py - d["h"])
                            d["vy"] = 0.0
                            d["drop_through_y"] = 0.0
                            d["plat_min_x"] = px + 6
                            d["plat_max_x"] = px + pw - d["w"] - 6
                            break

            if self._rects_overlap(
                c["x"] + 4,
                c["y"] + 4,
                c["w"] - 8,
                c["h"] - 6,
                d["x"] + 3,
                d["y"] + 3,
                d["w"] - 6,
                d["h"] - 5,
            ):
                if c["catnip_boost_timer"] > 0:
                    self.score += 50
                    d["facing"] *= -1
                    d["vx"] = d["facing"] * d["base_speed"] * 1.4
                    self._spawn_particles(d["x"] + d["w"] / 2, d["y"] + d["h"] / 2, "#F6D365", 8)
                elif c["invuln_timer"] <= 0 and d["land_stun"] <= 0:
                    self.lives -= 1
                    self.no_hit_catnip_combo = 0
                    c["invuln_timer"] = 85
                    c["vy"] = -7.2
                    self._spawn_particles(cat_cx, cat_cy, "#FF6B6B", 14)
                    if self.lives <= 0:
                        self.game_over = True
                        return

    def _update_window_cutscene(self):
        self.cutscene_timer += 1
        t = self.cutscene_timer
        # Фаза 1 (0..55): кот подбегает к дому хозяйки
        if t <= 55:
            self.cat["x"] = 180.0 + (t / 55.0) * 520.0
            self.cat["y"] = 580.0 - abs(math.sin(t * 0.35)) * 8.0
        # Фаза 2 (56..115): кот совершает красивый прыжок в открытое окно второго этажа
        elif t <= 115:
            p = (t - 55) / 60.0
            self.cat["x"] = 700.0 + p * 215.0
            self.cat["y"] = 580.0 - 245.0 * p - math.sin(p * math.pi) * 145.0
            if t % 4 == 0:
                self._spawn_particles(self.cat["x"] + 16, self.cat["y"] + 16, "#FFD1DC", 2)
        # Фаза 3 (116..150): приземление на подоконник, переход в комнату
        elif t >= 150:
            self._enter_owner_room()

    def _update_owner_room(self, dt: float):
        c = self.cat
        o = self.owner

        if self.room_pc_open or self.room_sleeping:
            self.room_idle_timer = 0.0
            return

        move_dir = 0
        if "a" in self.keys or "left" in self.keys:
            move_dir -= 1
        if "d" in self.keys or "right" in self.keys:
            move_dir += 1

        if move_dir != 0 or c["jump_windup"] > 0 or not c["on_ground"]:
            self._interrupt_owner_cuddle()
        else:
            if o["state"] == "idle":
                self.room_idle_timer += dt
                if self.room_idle_timer >= self.IDLE_CUDDLE_SEC:
                    o["state"] = "walk_to_cat"
                    o["anim_t"] = 0.0

        # Если хозяйка держит кота на руках — движение кота заблокировано до нажатия клавиши
        if o["state"] not in ("pickup", "cuddle", "put_down"):
            if c["jump_windup"] > 0:
                c["jump_windup"] -= 1
                if c["jump_windup"] == 0:
                    self._execute_jump()

            if move_dir != 0:
                c["facing"] = move_dir
            c["vx"] = move_dir * 4.8
            c["vy"] = min(c["vy"] + 0.56, 13.0)
            c["x"] = max(130.0, min(1110.0, c["x"] + c["vx"]))
            c["y"] += c["vy"]
            if c["y"] >= 552.0:
                c["y"] = 552.0
                c["vy"] = 0.0
                c["on_ground"] = True
                c["jumps_left"] = 2

        # Логика анимации хозяйки (ходьба + взятие на руки + тискание)
        if o["state"] == "walk_to_cat":
            target_x = c["x"] - 36 if c["x"] > o["x"] else c["x"] + 36
            dx = target_x - o["x"]
            if abs(dx) > 4:
                o["facing"] = 1 if dx > 0 else -1
                o["x"] += o["facing"] * 2.6
                o["walk_phase"] += 0.22
            else:
                o["facing"] = 1 if (c["x"] + c["w"] / 2) >= o["x"] else -1
                o["state"] = "pickup"
                o["anim_t"] = 0.0
                o["walk_phase"] = 0.0

        elif o["state"] == "pickup":
            o["anim_t"] = min(1.0, o["anim_t"] + 0.045)
            # Плавный подъём кота на руки к груди хозяйки
            hold_x = o["x"] + (10 if o["facing"] == 1 else -22)
            hold_y = o["y"] + 46
            c["x"] += (hold_x - c["x"]) * 0.22
            c["y"] += (hold_y - c["y"]) * 0.22
            if o["anim_t"] >= 1.0:
                o["state"] = "cuddle"
                o["cuddle_timer"] = 0.0

        elif o["state"] == "cuddle":
            o["cuddle_timer"] += dt
            sway = math.sin(o["cuddle_timer"] * 4.2) * 3.0
            c["x"] = o["x"] + (10 if o["facing"] == 1 else -22) + sway
            c["y"] = o["y"] + 46 + abs(math.cos(o["cuddle_timer"] * 4.2)) * 2.0
            if self.tick % 16 == 0:
                self._spawn_particles(c["x"] + 16, c["y"] - 6, "#FF85A1", 2)

        elif o["state"] == "put_down":
            o["anim_t"] = min(1.0, o["anim_t"] + 0.06)
            c["y"] += (552.0 - c["y"]) * 0.25
            if o["anim_t"] >= 1.0:
                c["y"] = 552.0
                o["state"] = "walk_back"

        elif o["state"] == "walk_back":
            dx = o["home_x"] - o["x"]
            if abs(dx) > 4:
                o["facing"] = 1 if dx > 0 else -1
                o["x"] += o["facing"] * 2.4
                o["walk_phase"] += 0.20
            else:
                o["x"] = o["home_x"]
                o["facing"] = 1
                o["walk_phase"] = 0.0
                o["state"] = "idle"

    def _update_particles(self):
        alive = []
        for p in self.particles:
            p["x"] += p["vx"]
            p["y"] += p["vy"]
            p["vy"] += 0.12
            p["life"] -= 1
            if p["life"] > 0:
                alive.append(p)
        self.particles = alive

    @staticmethod
    def _rects_overlap(ax, ay, aw, ah, bx, by, bw, bh) -> bool:
        return ax < bx + bw and ax + aw > bx and ay < by + bh and ay + ah > by

    def _draw_cat(self, x, y, w, h, facing, boost=False, squash=0):
        skin = CAT_SKINS[self.skin_index]
        cat_color = "#74EBD5" if boost else skin["body"]
        outline_color = "#FFFFFF" if boost else skin["outline"]
        ear_inner = "#FFFFFF" if boost else skin["ear_inner"]
        eye_color = skin["eye"]

        y_top = y + squash
        tail_x = x - 6 if facing == 1 else x + w + 6
        self.canvas.create_line(
            x + (4 if facing == 1 else w - 4),
            y + h - 8,
            tail_x,
            y_top + 4,
            fill=cat_color,
            width=4,
            capstyle="round",
        )
        self.canvas.create_oval(x, y_top + 4, x + w, y + h, fill=cat_color, outline=outline_color)
        hx = x + w - 11 if facing == 1 else x - 1
        self.canvas.create_oval(hx, y_top - 4, hx + 13, y_top + 10, fill=cat_color, outline=outline_color)
        self.canvas.create_polygon(
            hx + 1, y_top - 3, hx + 3, y_top - 10, hx + 6, y_top - 3,
            fill=cat_color, outline=outline_color
        )
        self.canvas.create_polygon(
            hx + 2, y_top - 3, hx + 3, y_top - 8, hx + 5, y_top - 3,
            fill=ear_inner, outline=""
        )
        self.canvas.create_polygon(
            hx + 7, y_top - 3, hx + 10, y_top - 10, hx + 12, y_top - 3,
            fill=cat_color, outline=outline_color
        )
        self.canvas.create_polygon(
            hx + 8, y_top - 3, hx + 10, y_top - 8, hx + 11, y_top - 3,
            fill=ear_inner, outline=""
        )
        ex = hx + (8 if facing == 1 else 3)
        self.canvas.create_oval(ex, y_top + 1, ex + 3, y_top + 4, fill=eye_color, outline="")

    def _draw_pink_owner(self, ox, oy, facing, state, walk_phase, anim_t, cuddle_timer):
        # Стиль референса: длинные розовые волосы с чёлкой и заколкой-сердечком,
        # большие розово-малиновые глаза, румянец, тёмно-синий пиджак, красный бант, клетчатая бордовая юбка
        is_walking = state in ("walk_to_cat", "walk_back")
        is_holding = state in ("pickup", "cuddle", "put_down")

        step = math.sin(walk_phase) * 7.0 if is_walking else 0.0
        bob = abs(math.cos(walk_phase)) * 2.5 if is_walking else (
            math.sin(cuddle_timer * 4.2) * 1.8 if state == "cuddle" else 0.0
        )
        bend = 6.0 * math.sin(anim_t * math.pi) if state in ("pickup", "put_down") else 0.0

        base_y = oy + bob + bend

        # Тень на полу
        self.canvas.create_oval(ox - 24, oy + 108, ox + 24, oy + 118, fill="#1F1926", outline="")

        # Задние пряди длинных розовых волос
        hair_sway = math.sin(walk_phase) * 3.0 if is_walking else 0.0
        self.canvas.create_polygon(
            ox - 21, base_y + 10,
            ox + 21, base_y + 10,
            ox + 25 + hair_sway, base_y + 72,
            ox - 25 + hair_sway, base_y + 72,
            fill="#F48FB1", outline="#AD4E72"
        )

        # Ноги, тёмно-синие гольфы и коричневые туфельки
        left_foot_x = ox - 8 - step
        right_foot_x = ox + 8 + step
        # Ноги
        self.canvas.create_line(ox - 6, base_y + 78, left_foot_x, oy + 96, fill="#FFE5D9", width=5)
        self.canvas.create_line(ox + 6, base_y + 78, right_foot_x, oy + 96, fill="#FFE5D9", width=5)
        # Тёмные гольфы
        self.canvas.create_line(
            ox - 6 - step * 0.5, base_y + 88, left_foot_x, oy + 108, fill="#1D263B", width=5
        )
        self.canvas.create_line(
            ox + 6 + step * 0.5, base_y + 88, right_foot_x, oy + 108, fill="#1D263B", width=5
        )
        # Коричневые туфельки
        self.canvas.create_oval(left_foot_x - 6, oy + 105, left_foot_x + 7, oy + 113, fill="#6D4C41", outline="#3E2723")
        self.canvas.create_oval(right_foot_x - 6, oy + 105, right_foot_x + 7, oy + 113, fill="#6D4C41", outline="#3E2723")

        # Бордово-красная клетчатая юбка
        self.canvas.create_polygon(
            ox - 13, base_y + 60,
            ox + 13, base_y + 60,
            ox + 22, base_y + 84,
            ox - 22, base_y + 84,
            fill="#8E3B46", outline="#4A1C23"
        )
        self.canvas.create_line(ox - 7, base_y + 62, ox - 11, base_y + 83, fill="#A84A57", width=1)
        self.canvas.create_line(ox + 7, base_y + 62, ox + 11, base_y + 83, fill="#A84A57", width=1)
        self.canvas.create_line(ox - 18, base_y + 74, ox + 18, base_y + 74, fill="#63252E", width=1)

        # Тёмно-синий школьный пиджак
        self.canvas.create_polygon(
            ox - 14, base_y + 28,
            ox + 14, base_y + 28,
            ox + 16, base_y + 61,
            ox - 16, base_y + 61,
            fill="#24344D", outline="#121B29"
        )
        # Белый воротничок и красный бант
        self.canvas.create_polygon(ox - 6, base_y + 28, ox + 6, base_y + 28, ox, base_y + 39, fill="#FFFFFF", outline="")
        self.canvas.create_polygon(ox - 8, base_y + 31, ox, base_y + 34, ox - 7, base_y + 38, fill="#E53935", outline="#8E1917")
        self.canvas.create_polygon(ox + 8, base_y + 31, ox, base_y + 34, ox + 7, base_y + 38, fill="#E53935", outline="#8E1917")
        self.canvas.create_oval(ox - 2, base_y + 32, ox + 2, base_y + 36, fill="#FF5252", outline="")
        # Золотые пуговицы
        self.canvas.create_oval(ox - 2, base_y + 45, ox + 2, base_y + 49, fill="#FFD54F", outline="")
        self.canvas.create_oval(ox - 2, base_y + 52, ox + 2, base_y + 56, fill="#FFD54F", outline="")

        # Голова и лицо
        self.canvas.create_oval(ox - 15, base_y - 2, ox + 15, base_y + 28, fill="#FFE5D9", outline="#C99E8C")
        # Румянец
        self.canvas.create_oval(ox - 11, base_y + 15, ox - 5, base_y + 19, fill="#FF9AA2", outline="")
        self.canvas.create_oval(ox + 5, base_y + 15, ox + 11, base_y + 19, fill="#FF9AA2", outline="")

        # Крупные выразительные глаза
        eye_shift = 2 if facing == 1 else -2
        for ex_off in (-6, 6):
            ex = ox + ex_off + eye_shift
            self.canvas.create_oval(ex - 3, base_y + 9, ex + 3, base_y + 16, fill="#9C1D4E", outline="#3B091D")
            self.canvas.create_oval(ex - 2, base_y + 10, ex, base_y + 12, fill="#FFFFFF", outline="")
        # Улыбка
        self.canvas.create_arc(
            ox - 3 + eye_shift, base_y + 17, ox + 3 + eye_shift, base_y + 22,
            start=200, extent=140, style=tk.ARC, outline="#8E3B46", width=1.5
        )

        # Розовые волосы сверху, рваная чёлка и боковые пряди
        self.canvas.create_arc(
            ox - 17, base_y - 6, ox + 17, base_y + 24,
            start=0, extent=180, fill="#FF9EC4", outline="#AD4E72"
        )
        # Боковые длинные пряди
        self.canvas.create_polygon(
            ox - 17, base_y + 6, ox - 11, base_y + 6, ox - 12, base_y + 56, ox - 18, base_y + 52,
            fill="#FF9EC4", outline="#AD4E72"
        )
        self.canvas.create_polygon(
            ox + 11, base_y + 6, ox + 17, base_y + 6, ox + 18, base_y + 52, ox + 12, base_y + 56,
            fill="#FF9EC4", outline="#AD4E72"
        )
        # Чёлка
        self.canvas.create_polygon(
            ox - 13, base_y + 3, ox - 8, base_y + 11, ox - 4, base_y + 4,
            ox, base_y + 12, ox + 4, base_y + 4, ox + 9, base_y + 11, ox + 13, base_y + 3,
            fill="#FF9EC4", outline="#AD4E72"
        )
        # Заколка-сердечко на волосах
        hx = ox + 10
        hy = base_y + 1
        self.canvas.create_oval(hx - 4, hy - 3, hx, hy + 1, fill="#FF4D6D", outline="")
        self.canvas.create_oval(hx - 1, hy - 3, hx + 3, hy + 1, fill="#FF4D6D", outline="")
        self.canvas.create_polygon(hx - 4, hy, hx + 3, hy, hx - 0.5, hy + 4, fill="#FF4D6D", outline="")

        # Руки (опущены при ходьбе или обнимают котика при тискании)
        if is_holding:
            arm_dir = 1 if facing == 1 else -1
            self.canvas.create_line(
                ox - 12, base_y + 33, ox + arm_dir * 16, base_y + 52,
                fill="#24344D", width=6, capstyle="round"
            )
            self.canvas.create_line(
                ox + 12, base_y + 33, ox + arm_dir * 20, base_y + 54,
                fill="#24344D", width=6, capstyle="round"
            )
            self.canvas.create_oval(
                ox + arm_dir * 14 - 3, base_y + 50, ox + arm_dir * 14 + 3, base_y + 56,
                fill="#FFE5D9", outline=""
            )
        else:
            arm_swing = -step * 0.8
            self.canvas.create_line(
                ox - 14, base_y + 32, ox - 18 + arm_swing, base_y + 57,
                fill="#24344D", width=5, capstyle="round"
            )
            self.canvas.create_line(
                ox + 14, base_y + 32, ox + 18 - arm_swing, base_y + 57,
                fill="#24344D", width=5, capstyle="round"
            )

    def _draw_menu(self):
        self.canvas.delete("all")
        self.canvas.configure(bg="#151D2B")

        for i in range(36):
            sx = (i * 107 + self.tick // 6) % self.BASE_W
            sy = 30 + ((i * 71) % 620)
            self.canvas.create_oval(sx, sy, sx + 2, sy + 2, fill="#384A69", outline="")

        cx = self.BASE_W / 2
        self.canvas.create_text(cx, 130, fill="#F5A623", font=("Segoe UI", 28, "bold"), text=TXT_TITLE)
        self.canvas.create_text(cx, 178, fill="#B8C7DC", font=("Segoe UI", 13), text=TXT_MENU_SUB)

        # Превью-карточка выбора скина
        self.canvas.create_rectangle(cx - 220, 225, cx + 220, 385, fill="#1E293B", outline="#475569", width=2)
        skin = CAT_SKINS[self.skin_index]
        self._draw_cat(cx - 17, 275, 34, 28, 1 if (self.tick // 45) % 2 == 0 else -1)
        self.canvas.create_text(
            cx,
            332,
            fill="#FFFFFF",
            font=("Segoe UI", 14, "bold"),
            text=f"{skin['name']} ({self.skin_index + 1}/{len(CAT_SKINS)})",
        )
        self.canvas.create_text(cx, 360, fill="#94A3B8", font=("Segoe UI", 10), text=TXT_MENU_SKIN)

        # Кнопки-подсказки
        self.canvas.create_rectangle(cx - 220, 415, cx + 220, 470, fill="#244E38", outline="#52D681", width=2)
        self.canvas.create_text(cx, 442, fill="#52D681", font=("Segoe UI", 15, "bold"), text=TXT_MENU_START)

        self.canvas.create_text(cx, 505, fill="#CBD5E1", font=("Segoe UI", 11), text=TXT_MENU_FULL)
        self.canvas.create_text(cx, 565, fill="#94A3B8", font=("Segoe UI", 11), text=TXT_MENU_CTRL)

    def _draw_window_cutscene(self):
        self.canvas.delete("all")
        self.canvas.configure(bg="#192338")

        # Луна и звёзды
        self.canvas.create_oval(160, 80, 230, 150, fill="#FFF3B0", outline="")
        self.canvas.create_rectangle(0, 608, self.BASE_W, self.BASE_H, fill="#2E3B4E", outline="")

        # Уютный дом хозяйки справа
        self.canvas.create_rectangle(820, 210, 1180, 608, fill="#5C4742", outline="#3B2C29", width=3)
        self.canvas.create_polygon(790, 210, 1000, 105, 1210, 210, fill="#8E3B46", outline="#4A1C23", width=3)

        # Тёплое открытое окно второго этажа (x: 895..985, y: 295..385)
        self.canvas.create_rectangle(895, 295, 985, 385, fill="#FFE8A3", outline="#3B2C29", width=4)
        self.canvas.create_line(940, 295, 940, 385, fill="#3B2C29", width=3)

        # Силуэт хозяйки в окне, ждущей котика
        self.canvas.create_oval(948, 322, 972, 346, fill="#FFE5D9", outline="")
        self.canvas.create_arc(946, 318, 974, 344, start=0, extent=180, fill="#FF9EC4", outline="")
        self.canvas.create_rectangle(946, 346, 974, 383, fill="#24344D", outline="")

        # Кот бежит и запрыгивает в окно
        self._draw_cat(self.cat["x"], self.cat["y"], self.cat["w"], self.cat["h"], 1)

        for p in self.particles:
            r = max(2, p["life"] // 4)
            self.canvas.create_oval(p["x"] - r, p["y"] - r, p["x"] + r, p["y"] + r, fill=p["color"], outline="")

        self.canvas.create_text(
            self.BASE_W / 2,
            60,
            fill="#FFD1DC",
            font=("Segoe UI", 18, "bold"),
            text=TXT_FINAL_CLEAR_2,
        )

    def _draw_owner_room(self):
        self.canvas.delete("all")
        # Тёплая уютная комната хозяйки
        self.canvas.create_rectangle(0, 0, self.BASE_W, 580, fill="#F7E6D4", outline="")
        self.canvas.create_rectangle(0, 580, self.BASE_W, self.BASE_H, fill="#8D6E63", outline="#5D4037", width=3)
        # Ковёр
        self.canvas.create_oval(330, 566, 960, 610, fill="#F4ACB7", outline="#B56576", width=2)

        # Окно справа, через которое запрыгнул кот
        self.canvas.create_rectangle(975, 200, 1125, 370, fill="#28385E", outline="#5D4037", width=5)
        self.canvas.create_line(1050, 200, 1050, 370, fill="#5D4037", width=4)
        self.canvas.create_line(975, 285, 1125, 285, fill="#5D4037", width=4)
        self.canvas.create_oval(1070, 225, 1102, 257, fill="#FFF3B0", outline="")

        # Кровать слева-центр (x: 400..640)
        self.canvas.create_rectangle(400, 495, 418, 580, fill="#5D4037", outline="")
        self.canvas.create_rectangle(624, 520, 640, 580, fill="#5D4037", outline="")
        self.canvas.create_rectangle(412, 535, 632, 568, fill="#FFCAD4", outline="#B56576", width=2)
        self.canvas.create_oval(420, 520, 475, 542, fill="#FFFFFF", outline="#CBD5E1")

        # Стол и компьютер хозяйки (x: 710..870)
        self.canvas.create_rectangle(715, 515, 865, 528, fill="#6D4C41", outline="")
        self.canvas.create_rectangle(725, 528, 738, 580, fill="#5D4037", outline="")
        self.canvas.create_rectangle(842, 528, 855, 580, fill="#5D4037", outline="")
        # Монитор ПК
        self.canvas.create_rectangle(755, 452, 825, 502, fill="#1E293B", outline="#0F172A", width=3)
        self.canvas.create_rectangle(761, 458, 819, 496, fill="#38BDF8", outline="")
        self.canvas.create_rectangle(784, 502, 796, 515, fill="#475569", outline="")

        # Хозяйка
        o = self.owner
        self._draw_pink_owner(
            o["x"], o["y"], o["facing"], o["state"], o["walk_phase"], o["anim_t"], o["cuddle_timer"]
        )

        # Кот
        c = self.cat
        squash = 4 if c["jump_windup"] > 0 else 0
        self._draw_cat(c["x"], c["y"], c["w"], c["h"], c["facing"], squash=squash)

        for p in self.particles:
            r = max(2, p["life"] // 4)
            self.canvas.create_oval(p["x"] - r, p["y"] - r, p["x"] + r, p["y"] + r, fill=p["color"], outline="")

        # Контекстные подсказки у кровати и ПК
        cat_cx = c["x"] + c["w"] / 2
        if not self.room_pc_open and o["state"] not in ("pickup", "cuddle"):
            if 395 <= cat_cx <= 645:
                self.canvas.create_text(520, 470, fill="#4A1C23", font=("Segoe UI", 11, "bold"), text=TXT_BED_HINT)
            elif 695 <= cat_cx <= 885:
                self.canvas.create_text(790, 428, fill="#1E293B", font=("Segoe UI", 11, "bold"), text=TXT_PC_HINT)

        if self.room_sleeping:
            self.canvas.create_text(520, 445, fill="#1B5E20", font=("Segoe UI", 13, "bold"), text=TXT_SLEEPING)

        if o["state"] == "cuddle":
            self.canvas.create_text(
                o["x"], o["y"] - 32, fill="#AD1457", font=("Segoe UI", 12, "bold"), text=TXT_CUDDLE_MSG
            )

        # Верхний HUD в комнате
        hearts = "\u2665" * max(self.lives, 0) + "\u2661" * max(3 - self.lives, 0)
        self.canvas.create_rectangle(0, 0, self.BASE_W, 66, fill="#1B2434", outline="")
        self.canvas.create_text(
            18,
            14,
            anchor="nw",
            fill="#FFFFFF",
            font=("Segoe UI", 12, "bold"),
            text=f"{TXT_ROOM_TITLE}   |   \u0416\u0438\u0437\u043d\u0438: {hearts}   |   \u0421\u043a\u0438\u043d [C]: {CAT_SKINS[self.skin_index]['name']}",
        )
        self.canvas.create_text(18, 40, anchor="nw", fill="#CBD5E1", font=("Segoe UI", 9), text=TXT_ROOM_HELP)

        # Модальное окно компьютера хозяйки со статистикой
        if self.room_pc_open:
            cx = self.BASE_W / 2
            cy = self.BASE_H / 2
            self.canvas.create_rectangle(
                cx - 280, cy - 125, cx + 280, cy + 125, fill="#0F172A", outline="#38BDF8", width=3
            )
            self.canvas.create_text(
                cx, cy - 85, fill="#38BDF8", font=("Segoe UI", 14, "bold"), text=TXT_PC_HEADER
            )
            self.canvas.create_text(
                cx,
                cy - 30,
                fill="#FFFFFF",
                font=("Segoe UI", 13),
                text=TXT_PC_STAT_1.format(total_mint=self.total_catnip_collected),
            )
            self.canvas.create_text(
                cx,
                cy + 10,
                fill="#52D681",
                font=("Segoe UI", 13, "bold"),
                text=TXT_PC_STAT_2.format(max_combo=self.max_no_hit_catnip_combo),
            )
            self.canvas.create_text(
                cx,
                cy + 50,
                fill="#F5A623",
                font=("Segoe UI", 13),
                text=TXT_PC_STAT_3.format(score=self.score),
            )
            self.canvas.create_text(cx, cy + 95, fill="#94A3B8", font=("Segoe UI", 10), text=TXT_PC_CLOSE)

    def _draw(self):
        if self.state == "menu":
            self._draw_menu()
            return
        if self.state == "window_cutscene":
            self._draw_window_cutscene()
            return
        if self.state == "room":
            self._draw_owner_room()
            return

        self.canvas.delete("all")
        self.canvas.configure(bg="#1B2434")

        for i in range(28):
            sx = (i * 113 + self.tick // 8) % self.BASE_W
            sy = 35 + ((i * 67) % 340)
            self.canvas.create_oval(sx, sy, sx + 2, sy + 2, fill="#384A69", outline="")

        for idx, (px, py, pw, ph) in enumerate(self.platforms):
            color = "#3A495E" if idx == 0 else "#5A6E8C"
            top_color = "#6E85A8" if idx > 0 else "#4F6380"
            self.canvas.create_rectangle(px, py, px + pw, py + ph, fill=color, outline="")
            self.canvas.create_rectangle(px, py, px + pw, py + 4, fill=top_color, outline="")

        for item in self.catnips:
            bob = math.sin(self.tick * 0.1 + item["phase"]) * 3.5
            x, y = item["x"], item["y"] + bob
            self.canvas.create_oval(x - 11, y - 11, x + 11, y + 11, fill="#244E38", outline="")
            self.canvas.create_oval(x - 7, y - 5, x + 7, y + 5, fill="#52D681", outline="#B8F2C8")
            self.canvas.create_line(x - 7, y, x + 7, y, fill="#1E5631", width=1)

        cat_cx = self.cat["x"] + self.cat["w"] / 2
        cat_cy = self.cat["y"] + self.cat["h"] / 2

        for d in self.dogs:
            x, y, w, h = d["x"], d["y"], d["w"], d["h"]
            facing = d["facing"]
            sees_cat = self._dog_sees_cat(d, cat_cx, cat_cy)
            chasing = sees_cat or d["chase_timer"] > 0

            # Поле зрения невидимо для игрока ("палочки" убраны)
            body_col = "#7A2021" if d["is_boss"] else "#B5653B"
            head_col = "#9B2C2C" if d["is_boss"] else "#C97446"
            out_col = "#3B0D0C" if d["is_boss"] else "#6E391D"

            self.canvas.create_rectangle(x, y + 5, x + w, y + h, fill=body_col, outline=out_col)
            head_w = 18 if d["is_boss"] else 12
            head_x = x + w - head_w + 2 if facing == 1 else x - 2
            self.canvas.create_rectangle(head_x, y - 3, head_x + head_w, y + h * 0.55, fill=head_col, outline=out_col)
            ear_x = head_x + (head_w - 5 if facing == 1 else 2)
            self.canvas.create_polygon(
                ear_x, y - 3, ear_x + 4, y - 10, ear_x + 8, y - 3, fill=out_col, outline=""
            )
            eye_x = head_x + (head_w - 5 if facing == 1 else 3)
            self.canvas.create_oval(
                eye_x,
                y + 2,
                eye_x + (4 if d["is_boss"] else 3),
                y + (6 if d["is_boss"] else 5),
                fill="#FF3B30" if (chasing or d["is_boss"]) else "#FFE66D",
                outline="",
            )

            if d["is_boss"]:
                self.canvas.create_text(
                    x + w / 2, y - 28, fill="#FF6B6B", font=("Segoe UI", 9, "bold"), text=TXT_BOSS_TAG
                )

            if chasing:
                badge = "!" if sees_cat else f"{d['chase_timer']:.1f}{TXT_SEC}"
                self.canvas.create_text(
                    x + w / 2,
                    y - 14,
                    fill="#FF6B6B" if sees_cat else "#FFB347",
                    font=("Segoe UI", 9, "bold"),
                    text=badge,
                )

        c = self.cat
        blink_skip = c["invuln_timer"] > 0 and (c["invuln_timer"] // 4) % 2 == 0
        if not blink_skip:
            squash = 4 if c["jump_windup"] > 0 else 0
            self._draw_cat(
                c["x"],
                c["y"],
                c["w"],
                c["h"],
                c["facing"],
                boost=c["catnip_boost_timer"] > 0,
                squash=squash,
            )

        for p in self.particles:
            r = max(2, p["life"] // 4)
            self.canvas.create_oval(p["x"] - r, p["y"] - r, p["x"] + r, p["y"] + r, fill=p["color"], outline="")

        hearts = "\u2665" * max(self.lives, 0) + "\u2661" * max(3 - self.lives, 0)
        boost_txt = (
            TXT_BOOST.format(sec=f"{c['catnip_boost_timer'] * self.FPS_MS / 1000.0:.1f}")
            if c["catnip_boost_timer"] > 0
            else ""
        )
        self.canvas.create_text(
            18,
            16,
            anchor="nw",
            fill="#FFFFFF",
            font=("Segoe UI", 12, "bold"),
            text=TXT_HUD_FMT.format(
                level=self.level,
                total=self.TOTAL_LEVELS,
                score=self.score,
                hearts=hearts,
                catnips=len(self.catnips),
                skin=CAT_SKINS[self.skin_index]["name"],
                boost=boost_txt,
            ),
        )
        self.canvas.create_text(18, 40, anchor="nw", fill="#A8B8D0", font=("Segoe UI", 9), text=TXT_HELP)

        if self.level == self.TOTAL_LEVELS and self.tick < 220:
            self.canvas.create_text(
                self.BASE_W / 2, 74, fill="#FF6B6B", font=("Segoe UI", 11, "bold"), text=TXT_BOSS_WARN
            )

        if self.level_clear_timer > 0:
            cx = self.BASE_W / 2
            cy = self.BASE_H / 2
            self.canvas.create_rectangle(
                cx - 255, cy - 55, cx + 255, cy + 55, fill="#121824", outline="#52D681", width=2
            )
            t1 = TXT_FINAL_CLEAR_1 if self.level == self.TOTAL_LEVELS else TXT_CLEAR_1.format(level=self.level)
            t2 = TXT_FINAL_CLEAR_2 if self.level == self.TOTAL_LEVELS else TXT_CLEAR_2
            self.canvas.create_text(cx, cy - 15, fill="#52D681", font=("Segoe UI", 17, "bold"), text=t1)
            self.canvas.create_text(cx, cy + 22, fill="#E0E6F0", font=("Segoe UI", 12), text=t2)

        if self.game_over:
            cx = self.BASE_W / 2
            cy = self.BASE_H / 2
            self.canvas.create_rectangle(
                cx - 245, cy - 75, cx + 245, cy + 75, fill="#121824", outline="#FF6B6B", width=2
            )
            self.canvas.create_text(cx, cy - 35, fill="#FF6B6B", font=("Segoe UI", 20, "bold"), text=TXT_OVER_1)
            self.canvas.create_text(
                cx,
                cy + 3,
                fill="#FFFFFF",
                font=("Segoe UI", 13),
                text=TXT_OVER_2.format(score=self.score, level=self.level),
            )
            self.canvas.create_text(cx, cy + 41, fill="#A8E6CF", font=("Segoe UI", 11, "bold"), text=TXT_OVER_3)

    def _loop(self):
        self._update()
        self._draw()
        self.root.after(self.FPS_MS, self._loop)


if __name__ == "__main__":
    root = tk.Tk()
    game = CatParkourGame(root)
    root.mainloop()
