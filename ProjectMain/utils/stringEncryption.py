import re

def xor_decrypt(enc_list, key=42):
    try:
        return ''.join(chr(c^key) for c in enc_list)
    except Exception:
        return None

def detect_and_decrypt_strings(code: str, key=42):
    pattern = re.compile(r'[\[{]([0-9,\s]+)[\]}]')
    results=[]
    for match in pattern.finditer(code):
        str_bytes = match.group(1)
        try:
            enc_list = [int(b.strip()) for b in str_bytes.split(',') if b.strip().isdigit()]
            decrypted = xor_decrypt(enc_list, key)
            if decrypted and all(32 <= ord(ch) <= 126 for ch in decrypted):
                results.append({
                    "match": match.group(0),
                    "decrypted": decrypted,
                    "position": match.start()
                })
        except Exception:
            continue
    return results

def deobfuscate_strings(code: str, key=42) -> str:
    results = detect_and_decrypt_strings(code, key)
    for res in reversed(results):
        start_idx = code.find(res['match'])
        if start_idx != -1:
            code = code[:start_idx] + f'"{res["decrypted"]}"' + code[start_idx+len(res['match']):]
    return code
