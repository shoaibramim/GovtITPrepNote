import json

transcript_path = r"C:\Users\shoai\.gemini\antigravity\brain\c7474da2-1269-497a-9acb-49dfda259ace\.system_generated\logs\transcript_full.jsonl"

found = None
with open(transcript_path, 'r', encoding='utf-8') as f:
    for line in f:
        line = line.strip()
        if not line:
            continue
        try:
            obj = json.loads(line)
        except Exception:
            continue
        s = json.dumps(obj)
        if "Emerging Technologies and Modern Software Engineering" in s:
            # Extract the user text
            content = obj.get("content", "")
            if isinstance(content, str) and "Emerging Technologies and Modern Software Engineering" in content:
                found = content
            elif isinstance(obj, dict):
                # search recursively for string containing the title
                def find_str(x):
                    if isinstance(x, str) and "Emerging Technologies and Modern Software Engineering" in x:
                        return x
                    if isinstance(x, list):
                        for item in x:
                            r = find_str(item)
                            if r:
                                return r
                    if isinstance(x, dict):
                        for v in x.values():
                            r = find_str(v)
                            if r:
                                return r
                    return None
                res = find_str(obj)
                if res:
                    found = res

if found:
    with open('scratch/ch_emerging_raw.txt', 'w', encoding='utf-8') as out:
        out.write(found)
    print(f"Extracted {len(found)} chars, {len(found.splitlines())} lines to scratch/ch_emerging_raw.txt")
else:
    print("ERROR: Could not find Emerging Technologies prompt in transcript_full.jsonl")
