import re

def detect_fake_conditions(code: str):
    """Detect fake/unreachable conditions including numeric 0/1 and contradictory ranges."""
    patterns = [
        # Python
        r'\bif\s+False\b',
        r'\bif\s+True\b',
        r'if\s+False\s*:',
        r'if\s+True\s*:',
        r'if\s+[^\n]*>\s*\d+\s+and\s+[^\n]*<\s*\d+\s*:',
        # C/C++/Java/Kotlin
        r'if\s*\(\s*false\s*\)',
        r'if\s*\(\s*true\s*\)',
        r'if\s*\(\s*0\s*\)',
        r'if\s*\(\s*1\s*\)',
        r'if\s*\([^)]*>\s*\d+\s*&&\s*[^)]*<\s*\d+\)'
    ]
    findings = []
    for pattern in patterns:
        for match in re.finditer(pattern, code, flags=re.IGNORECASE):
            findings.append({
                "condition": match.group(0).strip(),
                "position": match.start()
            })
    return findings


def remove_c_like_block_or_line(code: str, start_idx: int) -> str:
    """Remove a block { ... } or a single statement following an if."""
    i = start_idx
    while i < len(code) and code[i].isspace():
        i += 1

    if i < len(code) and code[i] == '{':
        # Remove entire braced block
        stack = ['{']
        end = i + 1
        while stack and end < len(code):
            if code[end] == '{':
                stack.append('{')
            elif code[end] == '}':
                stack.pop()
            end += 1
        return code[:start_idx] + code[end:]
    else:
        # Single statement (ends with ; or newline)
        end = i
        while end < len(code) and code[end] not in (';', '\n'):
            end += 1
        if end < len(code) and code[end] == ';':
            end += 1
        return code[:start_idx] + code[end:]


def deobfuscate_control_flow(code: str) -> str:
    """Remove fake/unreachable control flow, including numeric 0/1, with or without braces."""
    
    # ---------- Python ----------
    code = re.sub(r'if\s+False\s*:([ \t]*\n(?:[ \t]+.*\n?)*)', '', code)
    code = re.sub(r'if\s+[^\n]*>\s*\d+\s+and\s+[^\n]*<\s*\d+\s*:([ \t]*\n(?:[ \t]+.*\n?)*)', '', code)
    code = re.sub(r'if\s+True\s*:\s*', '', code)

    # ---------- C / C++ / Java / Kotlin ----------
    # False conditions: false or 0 → remove block or line
    pattern_false = re.compile(r'if\s*\(\s*(false|0)\s*\)', re.IGNORECASE)
    while True:
        match = pattern_false.search(code)
        if not match:
            break
        code = remove_c_like_block_or_line(code, match.start())

    # True conditions: true or 1 → keep body, remove if(...) part
    pattern_true = re.compile(r'if\s*\(\s*(true|1)\s*\)', re.IGNORECASE)
    while True:
        match = pattern_true.search(code)
        if not match:
            break
        start = match.start()
        end = match.end()
        code = code[:start] + code[end:]

    # Contradictory ranges like if(x>1000 && x<500) → remove block or line
    pattern_contra = re.compile(r'if\s*\([^)]*>\s*\d+\s*&&\s*[^)]*<\s*\d+\)', re.IGNORECASE)
    while True:
        match = pattern_contra.search(code)
        if not match:
            break
        code = remove_c_like_block_or_line(code, match.start())

    return code
