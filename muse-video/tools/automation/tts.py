import sys, asyncio, certifi
certifi.where = lambda: "/root/.ccr/ca-bundle.crt"
import edge_tts
from edge_tts import communicate as c
import ssl; c.SSL_CTX = ssl.create_default_context(cafile="/root/.ccr/ca-bundle.crt")
async def go(voice, text, out, rate="+0%", pitch="+0Hz"):
    await edge_tts.Communicate(text, voice, rate=rate, pitch=pitch).save(out)
if __name__ == "__main__":
    v, t, o = sys.argv[1:4]; r = sys.argv[4] if len(sys.argv) > 4 else "+0%"; p = sys.argv[5] if len(sys.argv) > 5 else "+0Hz"
    asyncio.run(go(v, t, o, r, p))
