import os
import json
import websocket
from dotenv import load_dotenv
from token import get_approval_key

load_dotenv()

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


def on_open(ws):
    print("연결 성공")
    ws.send(make_ws_message(APPROVAL_KEY, "H0STCNT0", "005930"))
    print("삼성전자 실시간 시세 구독 시작")


def on_message(ws, message):
    data = message.split("|")
    if len(data) >= 4:
        raw = data[3].split("^")
        if len(raw) >= 3:
            print(f"[{raw[1]}] {raw[0]} | 현재가: {raw[2]}")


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

    try:
        wsa.run_forever()
    except KeyboardInterrupt:
        print("종료")
