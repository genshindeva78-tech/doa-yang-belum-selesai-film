import asyncio, ssl, os, sys
import edge_tts, edge_tts.communicate as comm
ctx = ssl.create_default_context(cafile="/run/hatch/egress-tls/ca-bundle.pem")
comm.SSL_CTX = ctx
async def main():
    voice, text, out = sys.argv[1], sys.argv[2], sys.argv[3]
    c = edge_tts.Communicate(text, voice, proxy=os.environ.get("https_proxy"))
    await c.save(out)
asyncio.run(main())
