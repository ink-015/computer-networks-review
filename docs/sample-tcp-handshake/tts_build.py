# -*- coding: utf-8 -*-
"""生成样片配音 + 句级时间轴（edge-tts，0 积分）。"""
import asyncio, json, sys, re, os
import edge_tts

OUT = os.path.dirname(os.path.abspath(__file__))

# 朗读文本（口播稿，英文缩写按字母读）
SAY = [
    "TCP 是面向连接的协议，在传输数据之前，双方必须先完成三次握手。",
    "第一次握手，客户端发送 SYN 置位的报文段，序号为 x，进入 SYN SENT 状态。意思是：我要发起连接，我的初始序号是 x。",
    "第二次握手，服务器回复 SYN 和 ACK 都置位的报文段，确认号为 x 加一，同时带上自己的初始序号 y，进入 SYN RCVD 状态。",
    "第三次握手，客户端回送 ACK，确认号为 y 加一。这时双方都进入 ESTABLISHED 状态，连接建立完成。",
    "注意，前两次报文段不携带数据，但各自消耗一个序号。",
    "为什么不能只握两次？因为服务器无法确认客户端的接收能力，也挡不住滞留在网络里的旧连接请求。一旦旧请求被误当成新连接，就会留下半开连接，白白占用资源。",
    "所以三次握手，缺一不可。",
]
# 屏幕字幕文本（展示规范写法）
SHOW = [
    "TCP 是面向连接的协议，在传输数据之前，双方必须先完成三次握手。",
    "第一次握手：客户端发送 SYN 置位的报文段，seq = x，进入 SYN_SENT 状态——我要发起连接，初始序号是 x。",
    "第二次握手：服务器回复 SYN=1、ACK=1 的报文段，seq = y，ack = x + 1，进入 SYN_RCVD 状态。",
    "第三次握手：客户端回送 ACK，ack = y + 1；双方进入 ESTABLISHED 状态，连接建立完成。",
    "注意：前两次报文段不携带数据，但各自消耗一个序号。",
    "为什么不能只握两次？服务器无法确认客户端的接收能力，也挡不住滞留网络中的旧连接请求——误当成新连接就会留下半开连接，白白占用资源。",
    "所以：三次握手，缺一不可。",
]

VOICE = sys.argv[1] if len(sys.argv) > 1 else "zh-CN-YunxiNeural"
RATE = sys.argv[2] if len(sys.argv) > 2 else "+3%"
TAG = sys.argv[3] if len(sys.argv) > 3 else "yunxi"
PITCH = sys.argv[4] if len(sys.argv) > 4 else "+0Hz"


def norm(s: str) -> str:
    return "".join(ch for ch in s if ch.isalnum())


async def synth():
    text = "\n".join(SAY)
    comm = edge_tts.Communicate(text, VOICE, rate=RATE, pitch=PITCH, boundary="WordBoundary")
    audio = bytearray()
    words = []
    async for chunk in comm.stream():
        if chunk["type"] == "audio":
            audio.extend(chunk["data"])
        elif chunk["type"] == "WordBoundary":
            words.append({
                "t": chunk["offset"] / 1e7,
                "d": chunk["duration"] / 1e7,
                "text": chunk["text"],
            })
    mp3 = os.path.join(OUT, f"narration_{TAG}.mp3")
    with open(mp3, "wb") as f:
        f.write(audio)

    # 用归一化字符给词边界建索引，再定位每句起点
    full_norm = norm(text)
    pos_map = []  # 归一化字符 -> 原文字符下标
    for i, ch in enumerate(text):
        if ch.isalnum():
            pos_map.append(i)

    # 每个 wb 在归一化串中的起始位置
    wb_pos = []
    cur = 0
    for w in words:
        wn = norm(w["text"])
        if not wn:
            continue
        wb_pos.append((cur, w["t"], w["d"], w["text"]))
        cur += len(wn)

    # 每句在全文中的原文字符起点 -> 归一化位置
    sent_start = []
    idx = 0
    for s in SAY:
        first_norm = idx  # 指向 cur 计数前的归一化位置（因为按顺序累计）
        # 找到该句第一个非标点字符在归一化串中的位置
        # 直接累计之前句子的归一化长度
        sent_start.append(len(norm("\n".join(SAY[:len(sent_start)]))))
    # 逐句找时间的起点：句子首字对应的归一化位置
    starts = []
    for k, s in enumerate(SAY):
        sn = norm(s)
        # 该句起点归一化位置：前面所有句子的归一化长度之和
        base = sum(len(norm(x)) for x in SAY[:k])
        target = base  # 句首第 0 个字符
        t0 = None
        for (pos, t, d, txt) in wb_pos:
            if pos <= target < pos + len(norm(txt)):
                # 句子从词中间开始时，按比例插值
                frac = (target - pos) / max(1, len(norm(txt)))
                t0 = t + d * frac
                break
            if pos > target:
                break
        if t0 is None:
            t0 = 0.0
        starts.append(t0)

    meta = {"voice": VOICE, "rate": RATE, "pitch": PITCH, "sent_starts": starts, "show": SHOW, "say": SAY,
            "words": words}
    with open(os.path.join(OUT, f"timing_{TAG}.json"), "w", encoding="utf-8") as f:
        json.dump(meta, f, ensure_ascii=False, indent=1)
    print("saved", mp3, "bytes=", len(audio))
    print("sent_starts=", [round(x, 2) for x in starts])
    print("pos_map_len=", len(pos_map))


if __name__ == "__main__":
    asyncio.run(synth())
