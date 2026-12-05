import os
import random
import uuid

몬스터목록 = [
    {"이름": "🟢 슬라임", "체력": 30,  "공격력": 10,  "방어력": 0, "경험치": "쉬움"},
    {"이름": "🦇 박쥐",   "체력": 40,  "공격력": 10, "방어력": 2, "경험치": "쉬움"},
    {"이름": "👺 고블린", "체력": 60,  "공격력": 15, "방어력": 5, "경험치": "보통"},
    {"이름": "🐺 늑대",   "체력": 80,  "공격력": 20, "방어력": 10, "경험치": "보통"},
    {"이름": "🧟 좀비",   "체력": 100, "공격력": 18, "방어력": 17, "경험치": "어려움"},
    {"이름": "🧙‍♂️ 위저드",   "체력": 125, "공격력": 20, "방어력": 25, "경험치": "어려움"},
    {"이름": "🐉 드래곤", "체력": 200, "공격력": 30, "방어력": 30, "경험치": "보스"},
]

GAMES = {}


class 캐릭터:
    def __init__(self, 이름, 체력, 공격력, 방어력, is_player=False):
        self.이름 = 이름
        self.체력 = 체력
        self.최대체력 = 체력
        self.공격력 = 공격력
        self.방어력 = 방어력
        self.레벨 = 1
        self.is_player = is_player

    def 공격하다(self, 대상, logs):
            if 대상.이름 == "???":
                if random.random() >= 0.5:
                    삼배피해 = self.공격력 * 3
                    대상.체력 = max(0, 대상.체력 - 삼배피해)
                    logs.append({"text": "마지막이라는 의지가 용사에게 힘을 실어준다!", "delay": 500})
                    logs.append({"text": f"  ⚔️ {self.이름} → {대상.이름} 에게 {삼배피해} 피해!", "delay": 0})
                    return

            if 대상.is_player:
                공격 = self.공격력 - 대상.방어력 - random.randint(0, 5)
            else:
                공격 = self.공격력 - 대상.방어력

            if 공격 <= 0:
                logs.append({"text": f"  ⚔️ {self.이름} → {대상.이름} 에게 공격!", "delay": 0})
                logs.append({"text": "...하지만 아무 일도 일어나지 않았다.", "delay": 0})
                return

            대상.체력 = max(0, 대상.체력 - 공격)
            logs.append({"text": f"  ⚔️ {self.이름} → {대상.이름} 에게 {공격} 피해!", "delay": 0})
    def 필살기(self, 대상, logs):
        공격 = int(self.공격력 * 1.5)
        대상.체력 = max(0, 대상.체력 - 공격)
        logs.append({"text": f"  ⚔️ 필살기 사용!! {self.이름} → {대상.이름} 에게 {공격} 피해!", "delay": 0})

    def 회복하다(self, 양, logs):
        self.체력 = min(self.최대체력, self.체력 + 양)
        logs.append({"text": f"  💚 {self.이름} 체력 회복! (현재 {self.체력})", "delay": 0})

    def 레벨업(self, logs):
        self.레벨 += 1
        self.최대체력 += 10
        self.체력 = self.최대체력
        self.공격력 += 5
        self.방어력 += 1
        logs.append({"text": f"  ✨ 레벨 업! {self.이름} 이제 레벨 {self.레벨}", "delay": 0})

    def 살아있나(self):
        return self.체력 > 0

    def to_dict(self):
        return {
            "이름": self.이름,
            "체력": self.체력,
            "최대체력": self.최대체력,
            "공격력": self.공격력,
            "방어력": self.방어력,
            "레벨": self.레벨,
        }


def 몬스터만들기(층):
    후보 = 몬스터목록[:min(층, len(몬스터목록))]
    고른것 = random.choice(후보)
    if 층 == 20:
        고른것 = {"이름": "???", "체력": 2000, "공격력": 50, "방어력": 40, "경험치": "최종보스"}
    return 캐릭터(고른것["이름"], 고른것["체력"], 고른것["공격력"], 고른것["방어력"], is_player=False)


def _전투시작로그(몬스터, logs):
    logs.append({"text": "=" * 40, "delay": 0})
    logs.append({"text": f"  ⚔️  {몬스터.이름} 이(가) 나타났다!", "delay": 0})
    logs.append({"text": "=" * 40, "delay": 0})
    if 몬스터.이름 == "???":
        logs.append({"text": "왠지 마지막인 것만 같은 느낌이 든다.", "delay": 800})


def _읽기_엔딩파일(파일명):
    경로 = os.path.join(os.path.dirname(os.path.abspath(__file__)), 파일명)
    with open(경로, "r", encoding="utf-8") as f:
        return [line.rstrip("\n") for line in f]


def _엔딩로그생성(분기점, 이름, logs):
    if 분기점 == "y":
        for line in _읽기_엔딩파일("엔딩1.txt"):
            logs.append({"text": line, "delay": 2000})
        logs.append({"text": f"용사{이름}, 새로운 ⦿␦??<가 되신 것을 축하합니다!", "delay": 2000})
        logs.append({"text": "용사'   ', 새로운 ♛✚?<가 되신 것을 축하합니다!", "delay": 700})
        logs.append({"text": "???, 새로운 ⦿␦☽?<가 되신 것을 축하합니다!", "delay": 1000})
        logs.append({"text": "당신은 새 용사를 기다립니다.", "delay": 500})
        logs.append({"text": "???은 새 용사를 기다립니다.", "delay": 1500})
        logs.append({"text": "영원히.", "delay": 0})
    elif 분기점 == "n":
        for line in _읽기_엔딩파일("엔딩2.txt"):
            logs.append({"text": line, "delay": 2000})


def _상태응답(game_id, state, logs):
    return {
        "ok": True,
        "game_id": game_id,
        "phase": state["phase"],
        "floor": state["floor"],
        "potions": state["potions"],
        "special": state["special"],
        "hero": state["hero"].to_dict(),
        "monster": state["monster"].to_dict() if state["monster"] else None,
        "logs": logs,
    }


def start_rpg(name):
    이름 = (name or "").strip() or "이름없는용사"
    hero = 캐릭터(이름, 50, 10, 2, is_player=True)
    monster = 몬스터만들기(1)

    logs = [{"text": f"  🗡  {hero.이름}의 모험이 시작된다!", "delay": 0}]
    _전투시작로그(monster, logs)

    game_id = str(uuid.uuid4())
    state = {
        "hero": hero,
        "monster": monster,
        "floor": 1,
        "potions": 2,
        "special": 1,
        "phase": "battle",  # battle | next_floor | floor21_choice | ended
    }
    GAMES[game_id] = state
    return _상태응답(game_id, state, logs)


def step_rpg(game_id, choice):
    state = GAMES.get(game_id)
    if not state:
        return {"ok": False, "error": "진행 중인 게임을 찾을 수 없습니다. 새 모험을 시작해 주세요."}

    hero = state["hero"]
    monster = state["monster"]
    choice = (choice or "").strip().lower()
    logs = []

    if state["phase"] == "ended":
        logs.append({"text": "이미 종료된 모험입니다. 새 모험을 시작해 주세요.", "delay": 0})
        return _상태응답(game_id, state, logs)

    # 1) 전투 단계
    if state["phase"] == "battle":
        if choice == "1":
            if random.random() < 0.05:
                logs.append({"text": "공격이 빗나갔다!", "delay": 0})
            else:
                hero.공격하다(monster, logs)
        elif choice == "2":
            if state["potions"] > 0:
                state["potions"] -= 1
                hero.회복하다(30, logs)
            else:
                logs.append({"text": "  ⚠️ 포션이 없어!", "delay": 0})
                return _상태응답(game_id, state, logs)
        elif choice == "3":
            if monster.이름 == "???":
                logs.append({"text": "...", "delay": 1000})
                logs.append({"text": "마지막이다.", "delay": 1000})
                return _상태응답(game_id, state, logs)
            if random.random() < 0.3:
                logs.append({"text": "  🏃 도망쳤다!", "delay": 0})
                logs.append({"text": "=" * 40, "delay": 0})
                logs.append({"text": f"  🏕  모험 종료 — 최고 {state['floor'] - 1}층", "delay": 0})
                logs.append({"text": "=" * 40, "delay": 0})
                state["phase"] = "ended"
                return _상태응답(game_id, state, logs)
            else:
                logs.append({"text": "  ❌ 도망 실패!", "delay": 0})
        elif choice == "4":
            if state["special"] > 0:
                hero.필살기(monster, logs)
                state["special"] = 0
            else:
                logs.append({"text": "기를 다 써서 필살기에 실패했다..", "delay": 0})
        else:
            logs.append({"text": "  ⚠️ 1, 2, 3, 4 중에 골라줘", "delay": 0})
            return _상태응답(game_id, state, logs)

        # 몬스터 반격 또는 처치 판정
        if monster.살아있나():
            monster.공격하다(hero, logs)
            if not hero.살아있나():
                logs.append({"text": "=" * 40, "delay": 400})
                logs.append({"text": f"  💀 {hero.이름}은(는) {state['floor']}층에서 쓰러졌다...", "delay": 0})
                logs.append({"text": f"     최종 레벨 {hero.레벨}", "delay": 0})
                logs.append({"text": "=" * 40, "delay": 0})
                state["phase"] = "ended"
        else:
            logs.append({"text": f"  🎉 {monster.이름} 을(를) 물리쳤다!", "delay": 0})
            hero.레벨업(logs)
            state["floor"] += 1
            state["potions"] += 1
            logs.append({"text": "포션 1개 획득!", "delay": 0})

            if state["floor"] == 21:
                logs.append({"text": "던전의 어두운 공기가 점차 밝아진다..", "delay": 2000})
                logs.append({"text": "주변을 둘러보니 몬스터들이 보이지 않는다.", "delay": 0})
                logs.append({"text": "그 무언가가 사라진 자리, 다음 층으로 가는 문이 보인다.", "delay": 4000})
                logs.append({"text": "내려가시겠습니까? (y/n)", "delay": 0})
                state["phase"] = "floor21_choice"
            else:
                logs.append({"text": f"  {state['floor']}층으로 내려갈까? (y/n)", "delay": 0})
                state["phase"] = "next_floor"

        return _상태응답(game_id, state, logs)

    # 2) 다음 층 이동 여부 (y/n)
    if state["phase"] == "next_floor":
        if choice == "y":
            if state["floor"] == 20:
                logs.append({"text": "끝이다.", "delay": 1000})
                logs.append({"text": "다시는 되돌아올 수 없음을 느끼며, 당신은 내려갔다.", "delay": 2500})
            state["monster"] = 몬스터만들기(state["floor"])
            state["special"] = 1
            state["phase"] = "battle"
            _전투시작로그(state["monster"], logs)
        else:
            logs.append({"text": f"  🏕  {hero.이름}은(는) 마을로 돌아갔다. (최고 {state['floor'] - 1}층)", "delay": 0})
            logs.append({"text": "=" * 40, "delay": 0})
            logs.append({"text": f"  🏕  모험 종료 — 최고 {state['floor'] - 1}층", "delay": 0})
            logs.append({"text": "=" * 40, "delay": 0})
            state["phase"] = "ended"
        return _상태응답(game_id, state, logs)

    # 3) 21층 엔딩 분기점 (y/n)
    if state["phase"] == "floor21_choice":
        if choice not in ("y", "n"):
            logs.append({"text": "무언가 다른 말을 하고 싶었지만 입이 열리지 않는다.", "delay": 1500})
            logs.append({"text": "선택의 시간이다.", "delay": 3000})
            logs.append({"text": "내려가시겠습니까? (y/n)", "delay": 0})
            return _상태응답(game_id, state, logs)

        _엔딩로그생성(choice, hero.이름, logs)
        state["phase"] = "ended"
        return _상태응답(game_id, state, logs)

    return _상태응답(game_id, state, logs)