import os
import random

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
WORDLIST_PATH = os.path.join(BASE_DIR, "단어장.txt")


def load_words(path: str = WORDLIST_PATH) -> list[str]:
    if not os.path.exists(path):
        return []
    with open(path, "r", encoding="utf-8") as f:
        return [line.strip() for line in f if line.strip()]


def save_learned_words(remaining_words: list[str], used_words: list[str], path: str = WORDLIST_PATH) -> None:
    merged = []
    for w in remaining_words + used_words:
        w = w.strip()
        if w and w not in merged:
            merged.append(w)
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(merged) + ("\n" if merged else ""))


def start_game() -> dict:
    words = load_words()
    if not words:
        return {
            "ok": False,
            "game_over": True,
            "score": 0,
            "current_word": "",
            "words": [],
            "used_words": [],
            "message": "단어장.txt가 비어 있거나 찾을 수 없습니다.",
        }

    first_com = random.choice(words)
    words.remove(first_com)
    used_words = [first_com]

    return {
        "ok": True,
        "game_over": False,
        "score": 0,
        "current_word": first_com,
        "words": words,
        "used_words": used_words,
        "message": f"🤖 컴퓨터가 먼저 시작할게!\n🤖 컴퓨터: {first_com}\n'{first_com[-1]}'(으)로 시작하는 단어를 입력해줘! (포기/항복/그민 입력 시 종료)",
    }


def play_turn(
    user_word: str,
    current_word: str,
    words: list[str],
    used_words: list[str],
    score: int,
) -> dict:
    mine = (user_word or "").strip()
    words = [w.strip() for w in words if w.strip()]
    used_words = [w.strip() for w in used_words if w.strip()]

    if not mine:
        return {
            "ok": True,
            "game_over": False,
            "score": score,
            "current_word": current_word,
            "words": words,
            "used_words": used_words,
            "message": f"⚠️ 뭐라도 입력해줘! (현재 제시어: {current_word}, 끝 글자: {current_word[-1]})",
        }

    if mine in ("포기", "항복", "그민"):
        save_learned_words(words, used_words)
        return {
            "ok": True,
            "game_over": True,
            "score": score,
            "current_word": current_word,
            "words": words,
            "used_words": used_words,
            "message": f"🏳️ 컴퓨터 승리!\n최종 점수: {score}점\n(단어장이 저장되었습니다. 새 게임 버튼을 눌러 다시 시작하세요.)",
        }

    if mine in used_words:
        return {
            "ok": True,
            "game_over": False,
            "score": score,
            "current_word": current_word,
            "words": words,
            "used_words": used_words,
            "message": f"⚠️ '{mine}'은(는) 이미 나온 단어라 다시 쓸 수 없어! (끝 글자: {current_word[-1]})",
        }

    if current_word and mine[0] != current_word[-1]:
        return {
            "ok": True,
            "game_over": False,
            "score": score,
            "current_word": current_word,
            "words": words,
            "used_words": used_words,
            "message": f"⚠️ 첫 글자가 '{current_word[-1]}' 이어야 해! (입력한 단어: {mine})",
        }

    # 유효한 내 단어 등록 및 학습
    if mine not in words:
        words.append(mine)
    used_words.append(mine)
    score += 1

    # 내 단어의 끝 글자로 시작하는 컴퓨터 단어 찾기
    candidates = [w for w in words if w and w[0] == mine[-1]]
    if not candidates:
        save_learned_words(words, used_words)
        return {
            "ok": True,
            "game_over": True,
            "score": score,
            "current_word": "",
            "words": words,
            "used_words": used_words,
            "message": f"🙋 나: {mine}\n🤖 컴퓨터: ...못 찾겠어! 네가 이겼다!\n최종 점수: {score}점",
        }

    com_word = random.choice(candidates)
    words.remove(com_word)
    used_words.append(com_word)
    save_learned_words(words, used_words)

    return {
        "ok": True,
        "game_over": False,
        "score": score,
        "current_word": com_word,
        "words": words,
        "used_words": used_words,
        "message": (
            f"🙋 나: {mine}\n"
            f"🤖 컴퓨터: {com_word}\n"
            f"현재 점수: {score}점 | 다음 첫 글자: '{com_word[-1]}'"
        ),
    }