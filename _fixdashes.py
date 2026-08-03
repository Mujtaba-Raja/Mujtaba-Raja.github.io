import io, sys

path = "index.html"
with io.open(path, encoding="utf-8") as f:
    s = f.read()

pairs = [
    # ---- em dashes / restructure ----
    ("Mujtaba Mahmood Raja — AI &amp; Full-Stack Developer", "Mujtaba Mahmood Raja · AI &amp; Full Stack Developer"),
    ("Mujtaba Mahmood Raja — Full-stack & AI developer", "Mujtaba Mahmood Raja · Full stack & AI developer"),
    ("Hi, I'm Mujtaba — I build", "Hi, I'm Mujtaba, I build"),
    ("live App Store listing — two of my apps are already in users' hands.", "live App Store listing, and two of my apps are already in users' hands."),
    ("Real, working products — most with an AI core, a full backend, and a real business model.", "Real, working products, most with an AI core, a full backend, and a real business model."),
    ("structured written content — notes, blogs, emails, summaries — using OpenAI Whisper and GPT-4o-mini.", "structured written content (notes, blogs, emails, summaries) using OpenAI Whisper and GPT-4o-mini."),
    ("shared disposable film camera — friends shoot one roll together and the photos", "shared disposable film camera, where friends shoot one roll together and the photos"),
    ("MewMatch — Virtual Wardrobe", "MewMatch · Virtual Wardrobe"),
    ("room booking, check-in/out &amp; billing — built on OOP", "room booking, check in/out &amp; billing, built on OOP"),
    ("appointments &amp; billing — plus a normalized relational database version.", "appointments &amp; billing, plus a normalized relational database version."),
    ("I build AI-powered apps for mobile and web — and I take them all the way to launch", "I build AI powered apps for mobile and web, and I take them all the way to launch"),
    ("I work with data — Power BI and data analytics — and automation with n8n.", "I work with data (Power BI and data analytics) and automation with n8n."),
    ("Intermediate — Computer Science (ICS)", "Intermediate in Computer Science (ICS)"),
    # ---- hyphenated compound words in prose ----
    ("AI-powered products", "AI powered products"),
    ("Computer Science graduate and full-stack developer", "Computer Science graduate and full stack developer"),
    (">Full-stack<", ">Full stack<"),
    ("A cross-platform app that helps", "A cross platform app that helps"),
    ("Built end-to-end and shipped", "Built end to end and shipped"),
    ("AI Voice-to-Content App", "AI Voice to Content App"),
    ("A full-stack AI app that transcribes", "A full stack AI app that transcribes"),
    ("Shared Disposable-Camera App", "Shared Disposable Camera App"),
    ("A cross-platform social app", "A cross platform social app"),
    ("A computer-vision app that detects", "A computer vision app that detects"),
    ("body-weight exercises like push-ups and squats", "body weight exercises like push ups and squats"),
    ("give live on-screen form feedback", "give live on screen form feedback"),
    ("smart multi-model orchestration", "smart multi model orchestration"),
    ("for reliable, high-quality results", "for reliable, high quality results"),
    ("A full-stack React + Node web app", "A full stack React + Node web app"),
    ("computer-vision model for real-time face detection", "computer vision model for real time face detection"),
    ("logic gates, flip-flops &amp; an FSM", "logic gates, flip flops &amp; an FSM"),
]

missing = []
for old, new in pairs:
    if old in s:
        s = s.replace(old, new)
    else:
        missing.append(old)

with io.open(path, "w", encoding="utf-8") as f:
    f.write(s)

print("replacements applied:", len(pairs) - len(missing), "/", len(pairs))
if missing:
    print("NOT FOUND (check manually):")
    for m in missing:
        print("  -", m[:70])
