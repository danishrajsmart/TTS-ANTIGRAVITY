import asyncio
import edge_tts
import sys
import os

async def generate_tts(text, voice, output_path, rate="+0%", pitch="+0Hz"):
    communicate = edge_tts.Communicate(text, voice, rate=rate, pitch=pitch)
    await communicate.save(output_path)

if __name__ == "__main__":
    if len(sys.argv) < 4:
        print("Usage: python tts_bridge.py <text> <voice> <output_path> [rate] [pitch]")
        sys.exit(1)

    text = sys.argv[1]
    voice = sys.argv[2]
    output_path = sys.argv[3]
    rate = sys.argv[4] if len(sys.argv) > 4 else "+0%"
    pitch = sys.argv[5] if len(sys.argv) > 5 else "+0Hz"

    asyncio.run(generate_tts(text, voice, output_path, rate, pitch))
