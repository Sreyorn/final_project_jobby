import subprocess
import json
import shutil

def parse_jd_sub(jd_text: str) -> dict:
    prompt = f"""Extract the following fields from this job description. Return raw JSON only — no markdown, no code blocks, no explanation.

Fields to extract:
- company
- role
- location
- salary (as a string, e.g. "90k-110k", or null if not mentioned)
- requirements (key qualifications as a short string)
- tech_stack (comma-separated tools/languages, or null if not mentioned)
- benefits (perks mentioned, or null)
- notes (2-3 sentence summary of the role)

Job description:
{jd_text}"""
    claude_bin = shutil.which('claude') or '/usr/bin/claude'
    result = subprocess.run(
        [claude_bin, '-p', prompt],
        capture_output=True,
        text=True
    )

    raw = result.stdout.strip()
    # strip markdown code blocks if Claude wraps the response
    if raw.startswith("```"):
        raw = raw.split("```")[1]
        if raw.startswith("json"):
            raw = raw[4:]
    raw = raw.strip()
    return json.loads(raw)
