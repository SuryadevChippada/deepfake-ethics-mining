import json, csv
u = json.load(open('unique.json'))
D = {}  # name -> (decision, note)
def inc(mt, names, note=""):
    for n in names: D[n] = ("include:"+mt, note)
def exc(code, names, note=""):
    for n in names: D[n] = ("exclude:"+code, note)
inc("face_swap", ["hacksider/Deep-Live-Cam","deepfakes/faceswap","iperov/DeepFaceLive","facefusion/facefusion","iperov/DeepFaceLab","neuralchen/SimSwap","sensity-ai/dot","shaoanlu/faceswap-GAN","idootop/MagicMirror","visomaster/VisoMaster","ai-forever/ghost","qiucheng025/zao-"])
D["wladradchenko/wunjo.wladradchenko.ru"] = ("include:face_swap","multi-type deepfake suite; assigned to first-listed function (face swap)")
inc("lip_sync", ["Rudrabha/Wav2Lip","OpenTalker/video-retalking","TMElyralab/MuseTalk","bytedance/LatentSync","ZiqiaoPeng/SyncTalk","YuanxunLu/LiveSpeechPortraits","YudongGuo/AD-NeRF"])
inc("portrait_animation", ["KlingAIResearch/LivePortrait","OpenTalker/SadTalker","fudan-generative-vision/hallo","Zejun-Yang/AniPortrait","antgroup/echomimic_v2","antgroup/echomimic","GVCLab/PersonaLive","yoyo-nb/Thin-Plate-Spline-Motion-Model","jixiaozhong/Sonic","tencent-ailab/V-Express","ali-vilab/dreamtalk","Fantasy-AMAP/fantasy-talking"])
inc("voice_cloning", ["debpalash/VoiceStudio","bilibili/GPT-SoVITS","jamiepine/voicebox","CorentinJ/Real-Time-Voice-Cloning","OpenBMB/VoxCPM","RVC-Project/Retrieval-based-Voice-Conversion-WebUI","myshell-ai/OpenVoice","svc-develop-team/so-vits-svc","index-tts/index-tts","QwenAudio/CosyVoice","k2-fsa/OmniVoice","QwenLM/Qwen3-TTS","abus-aikorea/voice-pro","Plachtaa/VALL-E-X","ysharma3501/LuxTTS","Plachtaa/VITS-fast-fine-tuning","OpenMOSS/MOSS-TTS-Nano","OpenMOSS/MOSS-TTS","metavoiceio/metavoice-src","IAHispano/Applio","andabi/deep-voice-conversion","Plachtaa/seed-vc","pnnbao97/VieNeu-TTS","KevinWang676/Bark-Voice-Cloning","PlayVoice/whisper-vits-svc","Camb-ai/MARS5-TTS","yxlllc/DDSP-SVC","prophesier/diff-svc","leemysw/yovoice","Aratako/Irodori-TTS","FireRedTeam/FireRedTTS3","tarpetos/mimvox","voice-cloning-app/Voice-Cloning-App","OpenMOSS/MOSS-TTSD","auspicious3000/autovc","Edresson/YourTTS"])
exc("E1", ["Daisy-Zhang/Awesome-Deepfakes-Detection","SCLBD/DeepfakeBench","MadryLab/photoguard"], "detection, benchmark or protection")
exc("E2", ["zzw922cn/awesome-speech-recognition-speech-synthesis-papers","harlanhong/awesome-talking-head-generation","aerophile/awesome-deepfakes","Kedreamix/Awesome-Talking-Head-Synthesis","jim-schwoebel/voice_datasets","coqui-ai/open-speech-corpora","garylab/MakeMoneyWithAI","FurkanGozukara/Stable-Diffusion"], "list, dataset or tutorial collection")
exc("E3", ["voicepaw/so-vits-svc-fork","High-Logic/Genie-TTS","numz/sd-wav2lip-uhq","ajay-sainy/Wav2Lip-GFPGAN","Zz-ww/SadTalker-Video-Lip-Sync","smthemex/ComfyUI_Sonic","VisoMasterFusion/VisoMaster-Fusion","Enemyx-net/VibeVoice-ComfyUI","devnen/Chatterbox-TTS-Server","Gourieff/ComfyUI-ReActor","diodiogod/TTS-Audio-Suite"], "fork, port or host-app plugin repackaging one other project")
exc("E4", ["coqui-ai/TTS","PaddlePaddle/PaddleSpeech","open-mmlab/Amphion","espnet/espnet","AIGC-Audio/AudioGPT","CSTR-Edinburgh/merlin","gitmylo/audio-webui","AutoArk/GPA","0xShug0/audio.cpp","ddalcu/mlx-serve"], "general-purpose speech/audio toolkit or runtime")
exc("E4", ["Anil-matcha/Open-Generative-AI","jub0t/Concat","DrewThomasson/ebook2audiobook","Huanshere/VideoLingo","denizsafak/abogen","buxuku/SmartSub","liuzhao1225/YouDub-Desktop","Vincentwei1021/video-talkcraft","andyhuo520/digital-human-koubo","Vibha-Ramprakash/claude-video-effects","kurbaitaev/ghost-editor","panyanyany/Twocast","Finrandojin/alexandria-audiobook","WhiskeyCoder/Qwen3-Audiobook-Converter","MiniMax-AI/MiniMax-MCP","WSTxda/SwitchAI","morettt/my-neuro","beiyege-01/dsh-voice-ai-girlfriend","stepfun-ai/Step-Audio-EditX"], "application whose main product is something else (dubbing, subtitles, audiobooks, editing, assistants, API client)")
exc("E4", ["lipku/LiveTalking","Kedreamix/Linly-Talker","Henry-23/VideoChat","Lynpoint/CyberVerse"], "interactive digital-human / agent system; synthesis is one component (borderline)")
exc("E5", ["yuyuyzl/EasyVtuber","DanielSWolf/rhubarb-lip-sync","pkhungurn/talking-head-anime-demo","pkhungurn/talking-head-anime-2-demo","pkhungurn/talking-head-anime-3-demo","met4citizen/TalkingHead","hecomi/uLipSync","livliv-dev/player","Voine/ChatWaifu_Mobile","TimoBolkart/voca"], "stylised, anime or 3D avatar; no photorealistic likeness")
exc("E6", ["multimodal-art-projection/YuE","jeeliz/jeelizFaceFilter"], "no synthesis of a specific person's likeness (music generation / AR face filter)")
missing = set(u) - set(D); extra = set(D) - set(u)
print("unscreened:", missing, "unknown:", extra)
rows=[]
for n,r in u.items():
    dec,note = D[n]
    rows.append(dict(repository=n, url=r['html_url'], stars=r['stargazers_count'], created=r['created_at'][:10], last_push=r['pushed_at'][:10], archived=r['archived'], fork=r['fork'], license=r['license'], query_media_types=";".join(sorted(set(r['hits']))), decision=dec, note=note, description=(r['description'] or '').replace('\n',' ')))
rows.sort(key=lambda x:(x['decision'],-x['stars']))
with open('screening_log.csv','w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
from collections import Counter
c=Counter(r['decision'] for r in rows); print(c)
json.dump(rows,open('screening.json','w'),indent=1)
