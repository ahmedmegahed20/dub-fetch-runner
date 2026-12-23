import base64, os, subprocess, time
os.makedirs('out', exist_ok=True)
def deref(name):
    b64 = open('refs/%s.mp3.b64' % name).read().strip()
    open('refs/%s.mp3' % name, 'wb').write(base64.b64decode(b64))
    subprocess.run(['ffmpeg','-y','-v','error','-i','refs/%s.mp3'%name,'-ac','1','-ar','22050','refs/%s.wav'%name], check=True)
    return 'refs/%s.wav' % name
host = deref('host'); sheikh = deref('sheikh')
TEXT = ("I am debating someone who considers himself one of the lions of the Sunnah. "
        "The one full of hatred and loathing for Jesus, the observer and the debater. "
        "This is God's religion. He never made a Christian religion nor commanded it. "
        "Christ, by the Qur'an, is created, not the Creator. He is in heaven and will return. "
        "First, I have dozens of debates with priests, and every day I invite priests to debate. "
        "I tell them, and not one of them accepts.")
from TTS.api import TTS
t0 = time.time()
tts = TTS('tts_models/multilingual/multi-dataset/xtts_v2').to('cpu')
print('model loaded in %.0fs' % (time.time() - t0), flush=True)
for name, ref in (('host', host), ('sheikh', sheikh)):
    t1 = time.time()
    tts.tts_to_file(text=TEXT, speaker_wav=ref, language='en', file_path='out/%s_xtts.wav' % name)
    print('%s rendered in %.0fs' % (name, time.time() - t1), flush=True)
print('DONE')
