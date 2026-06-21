import os
import json
import time
import threading
import websocket
from dotenv import load_dotenv
from token import get_approval_key

load_dotenv()

prices = {"futures": None, "call": None, "put": None}

STRIKE = 370.0
THRESHOLD = 0.5

FUTURES_CODE = ""101W2609"
CALL_CODE = "201W26091475"
PUT_CODE = "301W26091475"

TR_FUTURES = "H0IFCNT0"
TR_OPTION = "H0IOASP0"

APPROVAL_KEY = None


def make_ws_message(approval_key, tr_id, tr_key):
    return json.dumps({
        "header": {
            "approval_key": approval_key,
            "custtype": "P",
            "tr_type": "1",
            "content-type": "utf-8"
        },
        "body": {
            "input": {
                "tr_id": tr_id,
                "tr_key": tr_key
            }
        }
    })


def check_parity():
    f = prices["futures"]
    c = prices["call"]
    p = prices["put"]

    if f is None or c is None or p is None:
        return

    lhs = c - p
    rhs = f - STRIKE
    diff = abs(lhs - rhs)

    print(f"F: {f:.2f} | C: {c:.2f} | P: {p:.2f} | C-P: {lhs:.2f} | F-K: {rhs:.2f} | diff: {diff:.3f}", end="")

    if diff > THRESHOLD:
        print(f"  << 아비트라지 기회! >>")
    else:
        print()


def on_open(ws):
    print("연결 성공 - 구독 시작")
    ws.send(make_ws_message(APPROVAL_KEY, TR_FUTURES, FUTURES_CODE))
    time.sleep(0.1)
    ws.send(make_ws_message(APPROVAL_KEY, TR_OPTION, CALL_CODE))
    time.sleep(0.1)
    ws.send(make_ws_message(APPROVAL_KEY, TR_OPTION, PUT_CODE))


def on_message(ws, message):
    try:
        data = message.split("|")
        if len(data) < 4:
            return

        tr_id = data[1]
        tr_key = data[2]
        raw = data[3].split("^")

        if tr_id == TR_FUTURES:
            prices["futures"] = float(raw[2])
        elif tr_id == TR_OPTION:
            val = float(raw[1])
            if tr_key == CALL_CODE:
                prices["call"] = val
            elif tr_key == PUT_CODE:
                prices["put"] = val

        check_parity()

    except (IndexError, ValueError):
        pass


def on_error(ws, error):
    print(f"에러: {error}")


def on_close(ws, close_status_code, close_msg):
    print("연결 종료")


if __name__ == "__main__":
    APPROVAL_KEY = get_approval_key()

    wsa = websocket.WebSocketApp(
        "ws://ops.koreainvestment.com:21000",
        on_open=on_open,
        on_message=on_message,
        on_error=on_error,
        on_close=on_close
    )

    t = threading.Thread(target=wsa.run_forever)
    t.daemon = True
    t.start()

    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("종료")
