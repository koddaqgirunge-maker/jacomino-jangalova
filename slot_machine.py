import random

SYMBOLS = ["🍋", "🔔", "⭐", "7️⃣"]

PAYOUT_TABLE = {
    "🍋": 50,
    "🔔": 80,
    "⭐": 150,
    "7️⃣": 500,
}

SPIN_COST = 10
START_COINS = 150


def spin_once(coins: int | None = None, max_coins: int | None = None) -> dict:
    current_coins = START_COINS if coins is None else int(coins)
    best_coins = current_coins if max_coins is None else max(int(max_coins), current_coins)

    if current_coins < SPIN_COST:
        return {
            "ok": False,
            "coins": current_coins,
            "max_coins": best_coins,
            "reels": ["💀", "💀", "💀"],
            "payout": 0,
            "message": f"코인이 부족합니다! (현재 {current_coins}코인 / 최고 기록 {best_coins}코인)",
        }

    # 한 판 비용 차감
    current_coins -= SPIN_COST

    # 3칸 뽑기
    reels = [random.choice(SYMBOLS) for _ in range(3)]

    # 기본 상금 계산
    if reels[0] == reels[1] == reels[2]:
        payout = PAYOUT_TABLE[reels[0]]
    elif reels[0] == reels[1] or reels[1] == reels[2] or reels[0] == reels[2]:
        payout = 20
    else:
        payout = 0

    bonus_text = ""
    if reels[0] == reels[1] == reels[2] == "7️⃣":
        payout += 1000
        bonus_text = " + 777잭팟 보너스 1000코인!"

    current_coins += payout
    if current_coins > best_coins:
        best_coins = current_coins

    if reels[0] == reels[1] == reels[2]:
        status = f"🎉 잭팟!! {reels[0]} 3개 → +{payout} 코인{bonus_text}"
    elif payout == 20:
        status = "😊 2개 일치! +20 코인"
    else:
        status = "😢 꽝..."

    message = (
        f"[ {' | '.join(reels)} ]\n"
        f"{status}\n"
        f"현재 코인: {current_coins} | 최고 기록: {best_coins}"
    )

    return {
        "ok": True,
        "coins": current_coins,
        "max_coins": best_coins,
        "reels": reels,
        "payout": payout,
        "message": message,
    }