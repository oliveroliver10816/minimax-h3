# -*- coding: utf-8 -*-
"""Turn scenes_v16.json into one ComfyUI API graph per scene.

Same graph as v10 — the only things that change per clip are the prompt, the seed and the output
prefix. 768x1344 x 362 frames = 15.08 s at 24 fps, 14 steps (measured 26 min/clip on this card;
20 steps cost 29% more for no visible gain, 10 steps softened the hands).
"""
import json, hashlib

W, H, LENGTH, STEPS = 768, 1344, 362, 14

scenes = json.load(open('scenes_v16.json'))
index = []
for i, s in enumerate(scenes):
    key = s['key']
    # deterministic per-scene seed so a re-run reproduces the same clip exactly
    seed = int(hashlib.sha256(f"v16:{key}".encode()).hexdigest()[:8], 16) % 100000
    g = {
     "1": {"class_type": "UNETLoader",
           "inputs": {"unet_name": "minimax_h3_fl2va_pruned_int8_convrot.safetensors",
                      "weight_dtype": "default"}},
     "2": {"class_type": "CLIPLoader",
           "inputs": {"clip_name": "qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors",
                      "type": "minimax", "device": "default"}},
     "3": {"class_type": "VAELoader", "inputs": {"vae_name": "minimax_h3_video_vae_fp16.safetensors"}},
     "4": {"class_type": "VAELoader", "inputs": {"vae_name": "minimax_h3_audio_vae_fp32.safetensors"}},
     "5": {"class_type": "MiniMaxH3ImageToVideo",
           "inputs": {"clip": ["2", 0], "vae": ["3", 0], "prompt": s['prompt'],
                      "width": W, "height": H, "length": LENGTH}},
     "6": {"class_type": "BasicGuider", "inputs": {"model": ["1", 0], "conditioning": ["5", 0]}},
     "7": {"class_type": "KSamplerSelect", "inputs": {"sampler_name": "res_multistep"}},
     "8": {"class_type": "BasicScheduler",
           "inputs": {"model": ["1", 0], "scheduler": "simple", "steps": STEPS, "denoise": 1.0}},
     "9": {"class_type": "RandomNoise", "inputs": {"noise_seed": seed}},
     "10": {"class_type": "SamplerCustomAdvanced",
            "inputs": {"noise": ["9", 0], "guider": ["6", 0], "sampler": ["7", 0],
                       "sigmas": ["8", 0], "latent_image": ["5", 1]}},
     "11": {"class_type": "VAEDecode", "inputs": {"samples": ["10", 0], "vae": ["3", 0]}},
     "12": {"class_type": "VAEDecodeAudio", "inputs": {"samples": ["10", 0], "vae": ["4", 0]}},
     "13": {"class_type": "CreateVideo", "inputs": {"images": ["11", 0], "audio": ["12", 0], "fps": 24}},
     "14": {"class_type": "SaveVideo",
            "inputs": {"video": ["13", 0], "filename_prefix": f"video/v16_{key}",
                       "format": "auto", "codec": "auto"}},
    }
    path = f"wf_v16_{key}.json"
    json.dump(g, open(path, 'w'), indent=1)
    index.append({"key": key, "wf": path, "seed": seed, "prompt_chars": len(s['prompt'])})
    print(f"  {key:<16} seed {seed:<6} {len(s['prompt']):5d} chars -> {path}")

json.dump(index, open('v16_index.json', 'w'), indent=1)
print(f"\n{len(index)} workflows written · {W}x{H} · {LENGTH}f = {LENGTH/24:.2f}s @24fps · {STEPS} steps")
