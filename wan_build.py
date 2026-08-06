"""Build Wan 2.2 TI2V-5B workflow graphs from the SAME scene prompts used for MiniMax H3.

H3 takes a six-section prompt (subject_definitions / summary / retention_analysis /
detailed_description / overall_soundscape / non_diegetic_music) in ONE field and generates its own
audio. Wan 2.2 takes plain prose, has no audio, and has a separate negative prompt — so the six
sections have to be flattened, not pasted.
"""
import json, re, sys, os

# Wan 2.2 TI2V-5B is a 704x1280-class model; length must satisfy 4n+1.
W, H = 704, 1280
LENGTH = 361               # 4*90+1 = 15.04 s at 24 fps, matching H3's 15.08 s
NEG = ("blurry, low quality, distorted anatomy, extra fingers, deformed hands, warped tools, "
       "text, watermark, logo, cartoon, illustration, 3d render, plastic skin, smooth airbrushed skin, "
       "oversaturated, cinematic color grade, slow motion, static frozen frame, morphing objects")


def flatten(h3_prompt: str) -> str:
    """Six H3 sections -> one prose block Wan can use.

    Keeps subject + scene + action. Drops the audio sections (Wan is silent) and drops
    retention_analysis (an H3-specific script-supervisor field with no Wan equivalent).
    """
    def section(name, text):
        m = re.search(rf'{name}\s*:\s*(.*?)(?=\n\s*(?:subject_definitions|summary|retention_analysis|'
                      rf'detailed_description)\s*:|\|\||\Z)', text, re.S | re.I)
        return (m.group(1).strip() if m else '')

    subj = section('subject_definitions', h3_prompt)
    detail = section('detailed_description', h3_prompt)
    if not detail:                       # not in six-section form — use as-is
        return h3_prompt.split('||')[0].strip()

    # <Subject 1> is the woman in this shot — ...  ->  plain description
    subj = re.sub(r'<Subject\s*1>\s*is\s*the\s*woman\s*in\s*this\s*shot\s*[—-]\s*', '', subj, flags=re.I)
    subj = re.sub(r'\bLock:\s*[^.]*\.?', '', subj, flags=re.I).strip()
    # H3 dialogue tags mean nothing to a silent model; keep the delivery beat, drop the tag.
    detail = re.sub(r'<d>\s*\[English\]\s*(.*?)</d>', r'she speaks briefly', detail, flags=re.I | re.S)
    detail = re.sub(r'\s*<[^>]+>\s*', ' ', detail)
    out = f"{subj}\n\n{detail}"
    return re.sub(r'[ \t]+', ' ', out).strip()


def graph(prompt: str, seed: int, prefix: str, width=W, height=H, length=LENGTH):
    return {
        "1":  {"class_type": "UNETLoader", "inputs": {"unet_name": "wan2.2_ti2v_5B_fp16.safetensors", "weight_dtype": "default"}},
        "2":  {"class_type": "CLIPLoader", "inputs": {"clip_name": "umt5_xxl_fp8_e4m3fn_scaled.safetensors", "type": "wan", "device": "default"}},
        "3":  {"class_type": "VAELoader", "inputs": {"vae_name": "wan2.2_vae.safetensors"}},
        "4":  {"class_type": "CLIPTextEncode", "inputs": {"clip": ["2", 0], "text": prompt}},
        "5":  {"class_type": "CLIPTextEncode", "inputs": {"clip": ["2", 0], "text": NEG}},
        "6":  {"class_type": "ModelSamplingSD3", "inputs": {"model": ["1", 0], "shift": 8.0}},
        "7":  {"class_type": "Wan22ImageToVideoLatent", "inputs": {"vae": ["3", 0], "width": width, "height": height,
                                                                   "length": length, "batch_size": 1}},
        "8":  {"class_type": "KSampler", "inputs": {"model": ["6", 0], "positive": ["4", 0], "negative": ["5", 0],
                                                     "latent_image": ["7", 0], "seed": seed, "steps": 20, "cfg": 5.0,
                                                     "sampler_name": "euler", "scheduler": "simple", "denoise": 1.0}},
        "9":  {"class_type": "VAEDecode", "inputs": {"samples": ["8", 0], "vae": ["3", 0]}},
        "10": {"class_type": "CreateVideo", "inputs": {"images": ["9", 0], "fps": 24}},
        "11": {"class_type": "SaveVideo", "inputs": {"video": ["10", 0], "filename_prefix": prefix,
                                                      "format": "auto", "codec": "auto"}},
    }


if __name__ == '__main__':
    src = sys.argv[1] if len(sys.argv) > 1 else 'scenes.json'
    scenes = json.load(open(src))
    for i, sc in enumerate(scenes):
        p = flatten(sc['prompt'])
        g = graph(p, 9000 + i * 11, f"video/wan_{sc['key']}")
        json.dump(g, open(f"wf_wan_{sc['key']}.json", 'w'), indent=1)
        print(f"{sc['key']:<16} h3 {len(sc['prompt']):5d} -> wan {len(p):5d} chars")
