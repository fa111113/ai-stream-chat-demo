import asyncio
import json
import websockets

async def chat_handler(websocket):
    print("有浏览器连接进来了")
    try:
        async for message in websocket:
            data = json.loads(message)
            user_text = data.get("text", "").strip()
            if not user_text:
                await websocket.send(json.dumps({"type": "done"}, ensure_ascii=False))
                continue
            reply = (
                f"你刚才说：{user_text}。"
                "这是本地流式回复，文字会一段一段出现。"
                "之后可以把这里替换成 Ollama 本地大模型。"
            )
            for char in reply:
                await websocket.send(json.dumps({"type": "chunk", "text": char}, ensure_ascii=False))
                await asyncio.sleep(0.03)
            await websocket.send(json.dumps({"type": "done"}, ensure_ascii=False))
    except websockets.exceptions.ConnectionClosed:
        print("浏览器断开了连接")

async def main():
    server = await websockets.serve(chat_handler, "127.0.0.1", 8765)
    print("后端已经启动：ws://127.0.0.1:8765")
    print("这个窗口不要关，按 Ctrl+C 可以停止")
    await server.wait_closed()

if __name__ == "__main__":
    asyncio.run(main())
