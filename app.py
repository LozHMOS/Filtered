"""
FILTERED — Co-Parenting Communication Platform
Streamlit Web Prototype
"""
import streamlit as st
import re
import time
import calendar as cal_module
from datetime import datetime, date, timedelta

# ── Page config ────────────────────────────────────────────────
st.set_page_config(
    page_title="Filtered | Co-Parenting Communication",
    page_icon="🔮",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── CSS ────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');
html,body,[class*="css"]{font-family:'Inter',sans-serif;}
#MainMenu{visibility:hidden;}footer{visibility:hidden;}header{visibility:hidden;}
[data-testid="stSidebar"]{background:linear-gradient(180deg,#150E2B 0%,#1F1535 100%);}
[data-testid="stSidebar"] .stButton>button{background:transparent!important;color:#C4B5FD!important;border:none!important;text-align:left!important;width:100%!important;padding:10px 14px!important;border-radius:8px!important;font-size:14px!important;font-weight:500!important;box-shadow:none!important;transition:all .18s ease!important;}
[data-testid="stSidebar"] .stButton>button:hover{background:rgba(124,58,237,.25)!important;color:#fff!important;}
[data-testid="stSidebar"] .stMarkdown p{color:#C4B5FD;}
.main .block-container{padding:20px 28px;max-width:1080px;}
.card{background:#fff;border:1px solid #EDE9FE;border-radius:12px;padding:20px 24px;margin-bottom:14px;box-shadow:0 1px 4px rgba(109,40,217,.06);}
.card-link{background:#fff;border:1px solid #EDE9FE;border-radius:12px;padding:16px 20px;margin-bottom:10px;cursor:pointer;transition:all .18s ease;}
.card-link:hover{border-color:#7C3AED;box-shadow:0 4px 14px rgba(124,58,237,.12);}
.badge{display:inline-block;padding:2px 10px;border-radius:20px;font-size:11px;font-weight:600;letter-spacing:.3px;}
.b-purple{background:#EDE9FE;color:#5B21B6;}.b-green{background:#D1FAE5;color:#065F46;}.b-red{background:#FEE2E2;color:#991B1B;}
.b-amber{background:#FEF3C7;color:#92400E;}.b-blue{background:#DBEAFE;color:#1E40AF;}.b-grey{background:#F3F4F6;color:#4B5563;}.b-teal{background:#CCFBF1;color:#0F766E;}
.page-header{background:linear-gradient(135deg,#6D28D9 0%,#7C3AED 60%,#9D50DE 100%);color:#fff;padding:20px 26px;border-radius:14px;margin-bottom:22px;}
.page-header h2{color:#fff!important;margin:0;font-size:22px;font-weight:700;}
.page-header p{color:rgba(255,255,255,.82);margin:4px 0 0;font-size:13px;}
.banner-info{background:#EFF6FF;border:1px solid #BFDBFE;border-left:4px solid #3B82F6;border-radius:8px;padding:12px 16px;margin:10px 0;}
.banner-success{background:#ECFDF5;border:1px solid #A7F3D0;border-left:4px solid #10B981;border-radius:8px;padding:12px 16px;margin:10px 0;}
.banner-warning{background:#FFFBEB;border:1px solid #FDE68A;border-left:4px solid #F59E0B;border-radius:8px;padding:12px 16px;margin:10px 0;}
.banner-error{background:#FEF2F2;border:1px solid #FECACA;border-left:4px solid #EF4444;border-radius:8px;padding:12px 16px;margin:10px 0;}
.banner-phase2{background:linear-gradient(135deg,#EDE9FE,#F5F0FF);border:1px solid #C4B5FD;border-radius:12px;padding:20px 24px;margin-bottom:18px;}
.activity-row{display:flex;align-items:center;gap:12px;padding:10px 0;border-bottom:1px solid #F3F0FF;}
.activity-icon{width:36px;height:36px;border-radius:50%;background:#EDE9FE;display:flex;align-items:center;justify-content:center;font-size:16px;flex-shrink:0;}
.cal-wrap{border:1px solid #EDE9FE;border-radius:12px;overflow:hidden;}
.cal-grid{display:grid;grid-template-columns:repeat(7,1fr);}
.cal-dow{background:#F5F0FF;text-align:center;padding:8px 4px;font-size:11px;font-weight:700;color:#5B21B6;border-bottom:1px solid #EDE9FE;}
.cal-cell{min-height:72px;padding:5px;border:1px solid #F3F0FF;background:#fff;vertical-align:top;}
.cal-cell.today{background:#F5F0FF;}.cal-cell.other{background:#FAFAFA;color:#C4B5FD;}
.cal-num{font-size:12px;font-weight:600;color:#374151;margin-bottom:3px;}
.cal-evt{font-size:10px;padding:2px 5px;border-radius:4px;margin:1px 0;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;cursor:pointer;}
.evt-shared{background:#EDE9FE;color:#5B21B6;}.evt-private{background:#F3F4F6;color:#4B5563;}
.msg-bubble-out{background:#EDE9FE;border-radius:14px 14px 2px 14px;padding:12px 16px;margin:6px 0;max-width:85%;margin-left:auto;}
.msg-bubble-in{background:#F3F4F6;border-radius:14px 14px 14px 2px;padding:12px 16px;margin:6px 0;max-width:85%;}
.ai-blocked{background:#FEF2F2;border:1px solid #FECACA;border-radius:12px;padding:18px;margin:12px 0;}
.ai-approved{background:#ECFDF5;border:1px solid #A7F3D0;border-radius:12px;padding:18px;margin:12px 0;}
.ai-rewrite{background:#F0FDF4;border:2px solid #10B981;border-radius:12px;padding:18px;margin:12px 0;}
.tl-wrap{border-left:2px solid #EDE9FE;padding-left:16px;margin-left:6px;}
.tl-item{position:relative;padding:8px 12px;background:#F9F8FF;border-radius:8px;margin-bottom:8px;font-size:13px;}
.tl-item::before{content:'';position:absolute;left:-22px;top:12px;width:8px;height:8px;border-radius:50%;background:#7C3AED;}
.qa-card{background:#fff;border:1.5px solid #EDE9FE;border-radius:16px;padding:22px 14px;text-align:center;cursor:pointer;transition:all .2s ease;}
.qa-card:hover{border-color:#7C3AED;box-shadow:0 6px 18px rgba(124,58,237,.14);transform:translateY(-2px);}
.qa-icon{font-size:30px;margin-bottom:9px;}.qa-label{font-size:14px;font-weight:600;color:#1F1A2E;}.qa-sub{font-size:11px;color:#6B7280;margin-top:2px;}
.safe-banner{background:#1F1535;color:#EDE9FE;border-radius:12px;padding:20px 24px;margin-bottom:18px;}
.safe-banner h3{color:#C4B5FD!important;margin:0 0 8px;}
.sec-label{font-size:11px;font-weight:700;color:#7C3AED;letter-spacing:.8px;text-transform:uppercase;margin-bottom:10px;}
hr{border:none;border-top:1px solid #EDE9FE;margin:18px 0;}
</style>
""", unsafe_allow_html=True)

# ── Dummy Data ─────────────────────────────────────────────────
TODAY = date.today()

USERS = {
    "alex": {"id":"alex","name":"Alex Morgan","initials":"AM","email":"alex.morgan@email.com","phone":"07700 900 100","role":"Parent A","plan":"Standard","address_visible":False,"phone_visible":False,"email_visible":True,"twofa_enabled":True,"case_id":"CASE-2024-0471"},
    "sam":  {"id":"sam", "name":"Sam Taylor", "initials":"ST","email":"sam.taylor@email.com", "phone":"07700 900 200","role":"Parent B","plan":"Standard","address_visible":False,"phone_visible":True, "email_visible":True,"twofa_enabled":False,"case_id":"CASE-2024-0471"},
}

CHILDREN_INIT = [
    {"id":"c1","name":"Olivia","dob":"2016-04-12","age":8,"school":"Greenfield Primary School","year_group":"Year 4","medical":"Mild nut allergy — carries EpiPen. Prescribed antihistamine (Cetirizine) as needed.","emergency_contact":"Grandma Rose — 07700 900 300","notes":"Enjoys swimming and art club on Thursdays."},
    {"id":"c2","name":"Noah","dob":"2019-09-03","age":5,"school":"Sunflower Nursery","year_group":"Reception","medical":"No known conditions.","emergency_contact":"Grandma Rose — 07700 900 300","notes":"Attends speech therapy fortnightly on Wednesdays."},
]

MESSAGES_INIT = [
    {"id":"MSG-001","from_user":"sam","to_user":"alex","topic":"Education","title":"Olivia's Parents' Evening — 14 May","body":"Hi, I wanted to let you know that Olivia's school parents' evening is on Tuesday 14 May at 6:30 pm. I have booked a slot. Please confirm if you are able to attend.","timestamp":"2025-05-01 09:14","response_type":"Confirmation Required","status":"Confirmed","ai_status":"Approved","read_by":["sam","alex"],"replies":[{"from_user":"alex","text":"Confirmed — I will be there.","timestamp":"2025-05-01 10:02"}],"timeline":[("2025-05-01 09:14","Message sent by Sam Taylor"),("2025-05-01 09:14","AI Filter: Approved"),("2025-05-01 10:02","Alex Morgan confirmed attendance")],"calendar_linked":True},
    {"id":"MSG-002","from_user":"alex","to_user":"sam","topic":"Medical","title":"Olivia's Dentist Check-up — 20 May","body":"Olivia has a routine dentist check-up booked for 20 May at 10:00 am. This falls in your care week. Please confirm you are able to take her.","timestamp":"2025-05-03 14:22","response_type":"Confirmation Required","status":"Pending","ai_status":"Approved","read_by":["alex"],"replies":[],"timeline":[("2025-05-03 14:22","Message sent by Alex Morgan"),("2025-05-03 14:22","AI Filter: Approved")],"calendar_linked":False},
    {"id":"MSG-003","from_user":"sam","to_user":"alex","topic":"Financial","title":"School Trip Contribution — 5 June","body":"The school has requested a contribution of £35 for Olivia's upcoming day trip on 5 June. Could we agree to split this equally? Please confirm your agreement.","timestamp":"2025-05-05 11:30","response_type":"Response Required","status":"Agreed","ai_status":"Approved","read_by":["sam","alex"],"replies":[{"from_user":"alex","text":"Agreed — I will transfer my half by Friday.","timestamp":"2025-05-05 13:15"}],"timeline":[("2025-05-05 11:30","Message sent by Sam Taylor"),("2025-05-05 11:30","AI Filter: Approved"),("2025-05-05 13:15","Alex Morgan agreed")],"calendar_linked":False},
    {"id":"MSG-004","from_user":"alex","to_user":"sam","topic":"Appointments","title":"Noah's Speech Therapy — 7 May","body":"Just a reminder that Noah has his fortnightly speech therapy session on Wednesday 7 May at 3:30 pm. I will collect him from nursery and take him.","timestamp":"2025-05-06 08:55","response_type":"No Response Required","status":"Sent","ai_status":"Approved","read_by":["alex","sam"],"replies":[],"timeline":[("2025-05-06 08:55","Message sent by Alex Morgan"),("2025-05-06 08:55","AI Filter: Approved")],"calendar_linked":False},
    {"id":"MSG-005","from_user":"sam","to_user":"alex","topic":"Travel","title":"Summer Holiday — 24–31 August","body":"I would like to take Olivia and Noah on a family holiday from 24 to 31 August. This would be during my allocated care period. Please confirm your agreement.","timestamp":"2025-05-08 16:40","response_type":"Response Required","status":"Pending","ai_status":"Approved","read_by":["sam"],"replies":[],"timeline":[("2025-05-08 16:40","Message sent by Sam Taylor"),("2025-05-08 16:40","AI Filter: Approved")],"calendar_linked":False},
    {"id":"MSG-006","from_user":"alex","to_user":"sam","topic":"Out of School Activities","title":"After-School Drama Club — Starting 12 May","body":"Olivia has expressed a strong interest in joining the after-school drama club, which starts on Monday 12 May and runs weekly. The cost is £8 per session. I would like us to agree to this and split the cost. Please let me know your thoughts.","timestamp":"2025-05-09 10:20","response_type":"Response Required","status":"Pending","ai_status":"Approved","read_by":["alex"],"replies":[],"timeline":[("2025-05-09 10:20","Message sent by Alex Morgan"),("2025-05-09 10:20","AI Filter: Approved")],"calendar_linked":False},
]

ROSTER_INIT = [
    {"id":"RST-001","from_user":"alex","to_user":"sam","title":"Care swap — weekend 17–18 May","date_type":"Range","start_date":"2025-05-17","end_date":"2025-05-18","reason":"I have a work commitment that weekend and would like to swap with the following weekend (24–25 May).","timestamp":"2025-05-04 10:15","status":"Accepted","ai_status":"Approved","response_reason":"","alternative_date":"","timeline":[("2025-05-04 10:15","Request created by Alex Morgan"),("2025-05-04 10:15","AI Filter: Approved"),("2025-05-04 11:40","Sam Taylor accepted the request"),("2025-05-04 11:40","Shared calendar updated")],"calendar_linked":True},
    {"id":"RST-002","from_user":"sam","to_user":"alex","title":"Additional overnight — Friday 23 May","date_type":"Single","start_date":"2025-05-23","end_date":None,"reason":"My family are visiting from out of town and it would be beneficial for the children to spend Friday evening with us.","timestamp":"2025-05-09 09:30","status":"Pending","ai_status":"Approved","response_reason":"","alternative_date":"","timeline":[("2025-05-09 09:30","Request created by Sam Taylor"),("2025-05-09 09:30","AI Filter: Approved")],"calendar_linked":False},
    {"id":"RST-003","from_user":"alex","to_user":"sam","title":"Schedule swap — week of 2 June","date_type":"Range","start_date":"2025-06-02","end_date":"2025-06-06","reason":"Due to planned maintenance works at my property, I would like to swap care weeks with the week of 9 June.","timestamp":"2025-05-10 14:05","status":"Rejected","ai_status":"Approved","response_reason":"I have existing commitments during the week of 9 June that prevent a swap at this time.","alternative_date":"2025-06-16","timeline":[("2025-05-10 14:05","Request created by Alex Morgan"),("2025-05-10 14:05","AI Filter: Approved"),("2025-05-10 18:22","Sam Taylor rejected the request"),("2025-05-10 18:22","Alternative date proposed: 16 June")],"calendar_linked":False},
]

_t = TODAY
CALENDAR_INIT = [
    {"id":"EVT-001","title":"Olivia with Alex (care week)","date":_t.replace(day=max(1,_t.day-3)).isoformat(),"end_date":(_t+timedelta(days=4)).isoformat(),"type":"Shared","category":"Care Arrangement","source":"RST-001","owner":None,"all_day":True},
    {"id":"EVT-002","title":"Olivia's Parents' Evening","date":_t.isoformat(),"end_date":None,"type":"Shared","category":"Education","source":"MSG-001","owner":None,"all_day":False,"time":"18:30"},
    {"id":"EVT-003","title":"Olivia — Dentist Check-up","date":(_t+timedelta(days=3)).isoformat(),"end_date":None,"type":"Shared","category":"Medical","source":"MSG-002","owner":None,"all_day":False,"time":"10:00"},
    {"id":"EVT-004","title":"Noah — Speech Therapy","date":(_t+timedelta(days=5)).isoformat(),"end_date":None,"type":"Shared","category":"Medical","source":"MSG-004","owner":None,"all_day":False,"time":"15:30"},
    {"id":"EVT-005","title":"School Trip — Payment Due","date":(_t+timedelta(days=8)).isoformat(),"end_date":None,"type":"Shared","category":"Financial","source":"MSG-003","owner":None,"all_day":True},
    {"id":"EVT-006","title":"Personal: Work conference","date":(_t+timedelta(days=2)).isoformat(),"end_date":(_t+timedelta(days=3)).isoformat(),"type":"Private","category":"Personal","source":None,"owner":"alex","all_day":True},
    {"id":"EVT-007","title":"Personal: GP appointment","date":(_t+timedelta(days=10)).isoformat(),"end_date":None,"type":"Private","category":"Personal","source":None,"owner":"sam","all_day":False,"time":"09:00"},
    {"id":"EVT-008","title":"Olivia — Drama Club starts","date":(_t+timedelta(days=7)).isoformat(),"end_date":None,"type":"Shared","category":"Out of School Activities","source":"MSG-006","owner":None,"all_day":False,"time":"15:45"},
]

AUDIT_INIT = [
    {"id":"AUD-001","timestamp":"2025-05-01 09:14","user":"sam","action":"Message sent","ref":"MSG-001","type":"Message","status":"Approved"},
    {"id":"AUD-002","timestamp":"2025-05-01 10:02","user":"alex","action":"Message confirmed","ref":"MSG-001","type":"Message","status":"Confirmed"},
    {"id":"AUD-003","timestamp":"2025-05-03 14:22","user":"alex","action":"Message sent","ref":"MSG-002","type":"Message","status":"Approved"},
    {"id":"AUD-004","timestamp":"2025-05-04 10:15","user":"alex","action":"Roster request created","ref":"RST-001","type":"Roster","status":"Accepted"},
    {"id":"AUD-005","timestamp":"2025-05-04 11:40","user":"sam","action":"Roster request accepted","ref":"RST-001","type":"Roster","status":"Accepted"},
    {"id":"AUD-006","timestamp":"2025-05-05 11:30","user":"sam","action":"Message sent","ref":"MSG-003","type":"Message","status":"Approved"},
    {"id":"AUD-007","timestamp":"2025-05-05 13:15","user":"alex","action":"Message agreed","ref":"MSG-003","type":"Message","status":"Agreed"},
    {"id":"AUD-008","timestamp":"2025-05-06 08:55","user":"alex","action":"Message sent","ref":"MSG-004","type":"Message","status":"Approved"},
    {"id":"AUD-009","timestamp":"2025-05-08 16:40","user":"sam","action":"Message sent","ref":"MSG-005","type":"Message","status":"Approved"},
    {"id":"AUD-010","timestamp":"2025-05-09 09:30","user":"sam","action":"Roster request created","ref":"RST-002","type":"Roster","status":"Pending"},
    {"id":"AUD-011","timestamp":"2025-05-09 10:20","user":"alex","action":"Message sent","ref":"MSG-006","type":"Message","status":"Approved"},
    {"id":"AUD-012","timestamp":"2025-05-10 14:05","user":"alex","action":"Roster request created","ref":"RST-003","type":"Roster","status":"Rejected"},
    {"id":"AUD-013","timestamp":"2025-05-10 18:22","user":"sam","action":"Roster request rejected","ref":"RST-003","type":"Roster","status":"Rejected"},
]

SAFEGUARDED_INIT = [
    {"id":"SGD-001","timestamp":"2025-04-18 19:42","user":"alex","original_draft":"This is getting ridiculous. You never stick to the schedule and it's always my fault when things go wrong.","ai_reason":"Accusatory and emotionally charged language detected ('ridiculous', 'you never', 'my fault').","action":"Blocked — not sent","topic":"Scheduling"},
    {"id":"SGD-002","timestamp":"2025-04-22 11:15","user":"sam","original_draft":"I can't believe you're doing this again. It's completely unreasonable and you know it.","ai_reason":"Emotional and confrontational language detected ('can't believe', 'unreasonable').","action":"Blocked — not sent","topic":"General"},
    {"id":"SGD-003","timestamp":"2025-05-02 20:08","user":"alex","original_draft":"Once again you've ignored what we agreed. This is typical.","ai_reason":"Dismissive and accusatory tone detected ('once again', 'typical').","action":"Blocked — revised and resubmitted successfully","topic":"Arrangements"},
]

DOCUMENTS_INIT = [
    {"id":"DOC-001","title":"Parenting Plan 2024","type":"Parenting Agreement","uploaded_by":"alex","uploaded":"2024-11-10","status":"Approved","approved_by":["alex","sam"]},
    {"id":"DOC-002","title":"Financial Agreement","type":"Financial Agreement","uploaded_by":"sam","uploaded":"2024-11-12","status":"Approved","approved_by":["alex","sam"]},
    {"id":"DOC-003","title":"Mediation Summary — April 2025","type":"Mediation Outcome","uploaded_by":"alex","uploaded":"2025-04-28","status":"Pending Approval","approved_by":["alex"]},
]

AI_BUDDY_CONTEXT = {
    "default": "I am here to support you with guidance on constructive co-parenting communication. You can ask me about tone, message structure, scheduling language, or how Filtered works.",
    "tone": "When composing a message, aim for a neutral, factual tone. Focus on logistics and outcomes rather than emotions. A clear subject line, brief body, and specific ask make messages easier to respond to constructively.",
    "schedule": "When requesting a schedule change, provide clear dates, a practical reason, and — if possible — an alternative arrangement. This gives the other party everything they need to respond without ambiguity.",
    "conflict": "If you feel frustrated before writing, pause before composing. The AI filter will catch any language that could escalate the situation. Every blocked message becomes a safeguarded record — not sent to the other party.",
    "children": "Keeping the focus on the children's practical needs is the most effective way to maintain constructive communication. Frame requests around what benefits the children rather than personal preferences.",
    "legal": "Filtered maintains a complete, immutable audit trail of all communication. If records are required for mediation or legal proceedings, your history is structured and timestamped. Please consult a qualified legal professional for specific advice.",
    "agreement": "When both parties agree to a message, the outcome is recorded in shared history and can be linked to the shared calendar automatically. This creates a reliable record of all agreed arrangements.",
    "how": "Filtered reviews every message before it is sent. The AI evaluates tone, language, and intent. If the message meets the communication standard, it is sent immediately. If not, you receive a neutral rewrite to review and edit before resubmitting.",
    "avoid": "Language to avoid includes accusatory phrases ('you always', 'you never', 'your fault'), emotional escalators ('furious', 'ridiculous', 'unbelievable'), and dismissive phrases ('as usual', 'typical', 'once again'). The AI filter will flag these before delivery.",
}


# ── AI Filter Engine ───────────────────────────────────────────
HOSTILE_KW = [
    "ridiculous","stupid","useless","pathetic","disgusting","idiot","lazy","selfish",
    "liar","lying","hate","terrible","hopeless","horrible","awful","unbelievable",
    "outrageous","furious","livid","sick of","fed up","how dare","this is getting",
    "as usual","typical","once again","can't believe","cannot believe","never cared",
    "enough is enough","stop it",
]
HOSTILE_PAT = [
    r"\byou\s+(never|always|constantly|keep|never\s+bother)\b",
    r"\byour\s+fault\b",r"\bblame\s+you\b",r"\byou're\s+(being|acting|so)\b",
    r"\bthis\s+is\s+(ridiculous|unacceptable|outrageous|typical)\b",
    r"\b(stop|quit)\s+(being|acting|doing)\b",r"\bno\s+surprise\b",r"\bonce\s+again\b",
]
REWRITE_MAP = [
    (r"\byou\s+never\b","I would appreciate if we could"),
    (r"\byou\s+always\b","I have noticed that"),
    (r"\byou're\s+being\b","I feel the situation is"),
    (r"\bthis\s+is\s+ridiculous\b","I would like to resolve this"),
    (r"\byour\s+fault\b","a shared responsibility"),
    (r"\bblame\s+you\b","hope we can work through this"),
    (r"\bas\s+usual\b",""),(r"\btypical\b",""),
    (r"\bonce\s+again\b",""),
    (r"\bcan't\s+believe\b","I am surprised that"),
    (r"\bcannot\s+believe\b","I am surprised that"),
    (r"\bfurious\b","concerned"),(r"\blivid\b","concerned"),
    (r"\bsick\s+of\b","concerned about"),(r"\bfed\s+up\b","concerned"),
    (r"\bhow\s+dare\b","I would like to discuss"),
    (r"\bstop\s+it\b","I would appreciate a change here"),
    (r"\bunbelievable\b","unexpected"),(r"\boutrageous\b","unexpected"),
    (r"\bstupid\b",""),(r"\bselfish\b",""),(r"\bpathetic\b",""),
    (r"\bhopeless\b",""),(r"\bterrible\b",""),(r"\bawful\b",""),(r"\bhorrible\b",""),
    (r"\blying\b","inconsistent"),(r"\bliar\b",""),
    (r"\bhate\b","am concerned about"),(r"\bnever\s+cared\b",""),
]
REJECT_REASONS = {
    "accusatory":"Your message contains accusatory language. The AI filter suggests reframing around the specific practical need.",
    "emotional":"Your message contains emotionally charged language that may escalate the situation. A calmer, factual version has been suggested.",
    "hostile":"Your message includes language that could be perceived as hostile or disrespectful. A neutral version has been prepared for you to review.",
    "dismissive":"Your message contains dismissive or sarcastic phrasing. The AI filter has suggested a more constructive approach.",
}

def ai_filter(text):
    tl = text.lower()
    flagged = []
    for kw in HOSTILE_KW:
        if kw in tl:
            flagged.append(kw)
    for pat in HOSTILE_PAT:
        m = re.search(pat, tl)
        if m:
            flagged.append(m.group(0))
    if not flagged:
        return {"status":"Approved","reason":None,"flagged":[],"rewrite":None}
    accusatory = any(t in tl for t in ["fault","blame","you never","you always"])
    emotional  = any(t in tl for t in ["furious","livid","hate","sick of","fed up"])
    dismissive = any(t in tl for t in ["as usual","typical","once again","no surprise"])
    rk = "accusatory" if accusatory else ("emotional" if emotional else ("dismissive" if dismissive else "hostile"))
    rewritten = text
    for pat,rep in REWRITE_MAP:
        if isinstance(pat,str):
            rewritten = re.sub(pat, rep, rewritten, flags=re.IGNORECASE)
    rewritten = re.sub(r"\s{2,}"," ",rewritten).strip()
    starters = ("hi","i would","i am","i have","could","please","regarding")
    if not rewritten.lower().startswith(starters):
        rewritten = "I would like to raise the following: " + rewritten[0].lower() + rewritten[1:]
    rewritten = rewritten[0].upper() + rewritten[1:] if rewritten else rewritten
    return {"status":"Not Approved","reason":REJECT_REASONS[rk],"flagged":list(set(flagged)),"rewrite":rewritten}

def highlight_flagged(text, flagged):
    result = text
    for term in sorted(flagged, key=len, reverse=True):
        result = re.compile(re.escape(term), re.IGNORECASE).sub(
            f'<mark style="background:#FEF08A;padding:1px 3px;border-radius:3px;font-weight:600;">{term}</mark>', result)
    return result

def buddy_respond(q):
    ql = q.lower()
    if any(w in ql for w in ["tone","language","word","sound","write","phrase"]):
        return AI_BUDDY_CONTEXT["tone"]
    if any(w in ql for w in ["avoid","should not","shouldn't","don't say"]):
        return AI_BUDDY_CONTEXT["avoid"]
    if any(w in ql for w in ["schedule","swap","change","roster","date","weekend"]):
        return AI_BUDDY_CONTEXT["schedule"]
    if any(w in ql for w in ["conflict","angry","upset","frustrated","argument","difficult"]):
        return AI_BUDDY_CONTEXT["conflict"]
    if any(w in ql for w in ["child","children","kids","wellbeing"]):
        return AI_BUDDY_CONTEXT["children"]
    if any(w in ql for w in ["legal","court","mediation","solicitor","lawyer","evidence"]):
        return AI_BUDDY_CONTEXT["legal"]
    if any(w in ql for w in ["agree","agreement","confirm","calendar"]):
        return AI_BUDDY_CONTEXT["agreement"]
    if any(w in ql for w in ["how","work","filter","ai","process","system"]):
        return AI_BUDDY_CONTEXT["how"]
    return AI_BUDDY_CONTEXT["default"]


# ── Session State Init ─────────────────────────────────────────
def init_state():
    defs = {
        "logged_in": False, "user_id": None, "page": "login",
        "messages": [m.copy() for m in MESSAGES_INIT],
        "roster": [r.copy() for r in ROSTER_INIT],
        "cal_events": [e.copy() for e in CALENDAR_INIT],
        "audit": [a.copy() for a in AUDIT_INIT],
        "safeguarded": [s.copy() for s in SAFEGUARDED_INIT],
        "documents": [d.copy() for d in DOCUMENTS_INIT],
        "users": {k: v.copy() for k,v in USERS.items()},
        "children": [c.copy() for c in CHILDREN_INIT],
        "compose_draft": {}, "ai_result": None, "compose_step": "form",
        "viewing_msg_id": None, "viewing_rst_id": None, "viewing_evt_id": None,
        "cal_year": TODAY.year, "cal_month": TODAY.month,
        "cal_adding": False,
        "buddy_history": [{"role":"assistant","text":"Hello! I am your AI Buddy — here to help you communicate calmly and constructively. How can I assist you today?"}],
        "notif_msgs": 2, "notif_roster": 1,
        "roster_step": "form", "roster_draft": {}, "roster_ai_result": None,
    }
    for k, v in defs.items():
        if k not in st.session_state:
            st.session_state[k] = v

init_state()

# ── Helpers ────────────────────────────────────────────────────
def nav(p):
    st.session_state.page = p
    st.rerun()

def cu():
    return st.session_state.users.get(st.session_state.user_id, {})

def ou_id():
    return "sam" if st.session_state.user_id == "alex" else "alex"

def ou():
    return st.session_state.users[ou_id()]

def bdg(label, cls="b-grey"):
    return f'<span class="badge {cls}">{label}</span>'

TOPIC_CLS = {"Financial":"b-green","Appointments":"b-blue","Education":"b-purple","Travel":"b-teal","Medical":"b-red","Out of School Activities":"b-amber"}
STATUS_CLS = {"Approved":"b-green","Not Approved":"b-red","Pending":"b-amber","Confirmed":"b-green","Agreed":"b-green","Sent":"b-blue","Rejected":"b-red","Accepted":"b-green","Blocked":"b-red","Responded":"b-teal"}
RT_CLS = {"No Response Required":"b-grey","Confirmation Required":"b-blue","Response Required":"b-purple"}

def tbdg(t): return bdg(t, TOPIC_CLS.get(t,"b-grey"))
def sbdg(s): return bdg(s, STATUS_CLS.get(s,"b-grey"))
def rbdg(r): return bdg(r, RT_CLS.get(r,"b-grey"))

def fmt_dt(s):
    for fmt in ("%Y-%m-%d %H:%M","%Y-%m-%d"):
        try:
            dt = datetime.strptime(s, fmt)
            if fmt == "%Y-%m-%d %H:%M": return dt.strftime("%-d %b %Y, %H:%M")
            return dt.strftime("%-d %b %Y")
        except: pass
    return s

def uname(uid):
    return st.session_state.users.get(uid,{}).get("name", uid)

def add_audit(user, action, ref, rtype, status):
    n = f"AUD-{len(st.session_state.audit)+1:03d}"
    st.session_state.audit.append({"id":n,"timestamp":datetime.now().strftime("%Y-%m-%d %H:%M"),"user":user,"action":action,"ref":ref,"type":rtype,"status":status})


# ── Sidebar ────────────────────────────────────────────────────
def sidebar():
    uid = st.session_state.user_id
    u = cu()
    with st.sidebar:
        st.markdown(f"""
        <div style="padding:20px 16px 14px;">
          <div style="font-size:22px;font-weight:800;color:#fff;letter-spacing:-0.5px;">🔮 Filtered</div>
          <div style="font-size:11px;color:#9CA3AF;margin-top:3px;">Co-Parenting Communication</div>
        </div>
        <div style="margin:0 12px 14px;background:rgba(124,58,237,.22);border-radius:10px;padding:10px 12px;display:flex;align-items:center;gap:10px;">
          <div style="width:32px;height:32px;border-radius:50%;background:#7C3AED;display:flex;align-items:center;justify-content:center;font-size:13px;font-weight:700;color:#fff;flex-shrink:0;">{u.get("initials","?")}</div>
          <div>
            <div style="color:#fff;font-size:13px;font-weight:600;">{u.get("name","")}</div>
            <div style="color:#A78BFA;font-size:11px;">{u.get("role","")} · {u.get("plan","")} plan</div>
          </div>
        </div>
        """, unsafe_allow_html=True)
        nm = "🔴 " if st.session_state.notif_msgs > 0 else ""
        nr = "🔴 " if st.session_state.notif_roster > 0 else ""
        nav_items = [
            ("🏠", "Dashboard", "dashboard"),
            ("💬", f"{nm}Messages", "messages"),
            ("📅", f"{nr}Roster", "roster"),
            ("🗓️", "Calendar", "calendar"),
            ("🤖", "AI Buddy", "ai_buddy"),
            ("📊", "Reports", "reports"),
        ]
        for icon, label, pg in nav_items:
            if st.button(f"{icon}  {label}", key=f"nav_{pg}"):
                if pg == "messages": st.session_state.notif_msgs = 0
                if pg == "roster": st.session_state.notif_roster = 0
                nav(pg)
        st.markdown('<hr style="border-color:rgba(255,255,255,.08);margin:8px 12px;"/>', unsafe_allow_html=True)
        if st.button("👤  Profile & Settings", key="nav_profile"): nav("profile")
        if st.button("🔒  Case Setup", key="nav_case"): nav("case_setup")
        if st.button("📁  Agreements", key="nav_agreements"): nav("agreements")
        st.markdown('<hr style="border-color:rgba(255,255,255,.08);margin:8px 12px;"/>', unsafe_allow_html=True)
        st.markdown('<div style="padding:0 12px 5px;font-size:10px;font-weight:700;color:#7C3AED;letter-spacing:.8px;text-transform:uppercase;">Demo: Switch View</div>', unsafe_allow_html=True)
        other = ou()
        if st.button(f"↔  Switch to {other['name']}", key="nav_switch"):
            st.session_state.user_id = ou_id()
            st.session_state.page = "dashboard"
            st.session_state.notif_msgs = 2
            st.session_state.notif_roster = 1
            st.rerun()
        if st.button("⬅  Sign Out", key="nav_signout"):
            for k in list(st.session_state.keys()): del st.session_state[k]
            init_state()
            st.rerun()
        st.markdown('<div style="padding:16px 12px 0;font-size:10px;color:#4B3A6B;">Filtered v1.0 · Prototype</div>', unsafe_allow_html=True)


# ── Login Page ─────────────────────────────────────────────────
def page_login():
    _, col, _ = st.columns([1,1.8,1])
    with col:
        st.markdown('<div style="height:40px;"></div>', unsafe_allow_html=True)
        st.markdown("""
        <div style="text-align:center;margin-bottom:28px;">
          <div style="font-size:44px;margin-bottom:8px;">🔮</div>
          <div style="font-size:30px;font-weight:800;color:#1F1A2E;letter-spacing:-0.5px;">Filtered</div>
          <div style="font-size:14px;color:#6B7280;margin-top:5px;">Co-Parenting Communication, Redefined</div>
        </div>
        """, unsafe_allow_html=True)
        tab_li, tab_reg = st.tabs(["Sign In", "Create Account"])
        with tab_li:
            st.markdown('<div style="height:8px;"></div>', unsafe_allow_html=True)
            email_in = st.text_input("Email address", placeholder="your@email.com", key="li_email")
            pwd_in   = st.text_input("Password", type="password", placeholder="Enter password", key="li_pwd")
            c1, c2 = st.columns(2)
            with c1:
                if st.button("Sign In", type="primary", use_container_width=True):
                    matched = None
                    for uid, u in USERS.items():
                        if u["email"].lower() == email_in.lower() and pwd_in == "demo123":
                            matched = uid
                    if matched:
                        st.session_state.logged_in = True
                        st.session_state.user_id = matched
                        nav("dashboard")
                    else:
                        st.error("Email or password not recognised.")
            with c2:
                st.button("Forgot password?", use_container_width=True)
            st.markdown("<hr/>", unsafe_allow_html=True)
            st.markdown('<div style="font-size:11px;font-weight:700;color:#7C3AED;letter-spacing:.5px;text-transform:uppercase;margin-bottom:8px;">Demo Accounts — click to sign in instantly</div>', unsafe_allow_html=True)
            da, db = st.columns(2)
            with da:
                if st.button("👤 Alex Morgan\n(Parent A)", use_container_width=True):
                    st.session_state.logged_in = True; st.session_state.user_id = "alex"; nav("dashboard")
            with db:
                if st.button("👤 Sam Taylor\n(Parent B)", use_container_width=True):
                    st.session_state.logged_in = True; st.session_state.user_id = "sam"; nav("dashboard")
            st.markdown('<div style="font-size:11px;color:#9CA3AF;text-align:center;margin-top:8px;">Demo password for manual login: <code>demo123</code></div>', unsafe_allow_html=True)
        with tab_reg:
            st.markdown('<div style="height:8px;"></div>', unsafe_allow_html=True)
            r_name  = st.text_input("Full name", placeholder="Your full name", key="rn")
            r_email = st.text_input("Email address", placeholder="your@email.com", key="re")
            r_pwd   = st.text_input("Password", type="password", placeholder="Create a password (min 8 chars)", key="rp")
            r_pwd2  = st.text_input("Confirm password", type="password", placeholder="Repeat password", key="rp2")
            if st.button("Create Account", type="primary", use_container_width=True):
                if not r_name or not r_email or not r_pwd:
                    st.error("Please complete all fields.")
                elif r_pwd != r_pwd2:
                    st.error("Passwords do not match.")
                elif len(r_pwd) < 8:
                    st.error("Password must be at least 8 characters.")
                else:
                    st.markdown('<div class="banner-success">✅ Account created successfully. Please sign in to continue.</div>', unsafe_allow_html=True)
        st.markdown("<hr/>", unsafe_allow_html=True)
        st.markdown('<div style="text-align:center;font-size:11px;color:#9CA3AF;">End-to-end encrypted · GDPR compliant · Secure</div>', unsafe_allow_html=True)


# ── Dashboard ──────────────────────────────────────────────────
def page_dashboard():
    uid = st.session_state.user_id
    u = cu()
    st.markdown(f"""
    <div class="page-header">
      <h2>Welcome back, {u["name"].split()[0]} 👋</h2>
      <p>Case {u["case_id"]} · {datetime.now().strftime("%A, %-d %B %Y")}</p>
    </div>
    """, unsafe_allow_html=True)

    msgs = st.session_state.messages
    my_msgs = [m for m in msgs if m["from_user"]==uid or m["to_user"]==uid]
    pending = sum(1 for m in my_msgs if m["status"]=="Pending")
    r_pending = sum(1 for r in st.session_state.roster if r["to_user"]==uid and r["status"]=="Pending")
    upcoming = sum(1 for e in st.session_state.cal_events if e["date"]>=TODAY.isoformat() and (e["type"]=="Shared" or e.get("owner")==uid))

    c1,c2,c3,c4 = st.columns(4)
    for col,(val,lbl,icon) in zip([c1,c2,c3,c4],[
        (len(my_msgs),"Total Messages","💬"),
        (pending,"Awaiting Response","⏳"),
        (r_pending,"Roster Requests","📅"),
        (upcoming,"Upcoming Events","🗓️"),
    ]):
        with col:
            st.markdown(f"""
            <div class="card" style="text-align:center;padding:18px 12px;">
              <div style="font-size:24px;margin-bottom:6px;">{icon}</div>
              <div style="font-size:28px;font-weight:700;color:#7C3AED;">{val}</div>
              <div style="font-size:12px;color:#6B7280;margin-top:3px;">{lbl}</div>
            </div>
            """, unsafe_allow_html=True)

    st.markdown('<div class="sec-label" style="margin-top:6px;">Quick Access</div>', unsafe_allow_html=True)
    qa_cols = st.columns(4)
    qa_items = [("💬","Messages","Send or view messages","messages"),("📅","Roster","Manage arrangements","roster"),("🤖","AI Buddy","Communication guidance","ai_buddy"),("🗓️","Calendar","View shared schedule","calendar")]
    for col,(icon,lbl,sub,dest) in zip(qa_cols, qa_items):
        with col:
            st.markdown(f"""
            <div class="qa-card">
              <div class="qa-icon">{icon}</div>
              <div class="qa-label">{lbl}</div>
              <div class="qa-sub">{sub}</div>
            </div>
            """, unsafe_allow_html=True)
            if st.button(f"Open {lbl}", key=f"qa_{dest}", use_container_width=True): nav(dest)

    st.markdown("<hr/>", unsafe_allow_html=True)
    col_l, col_r = st.columns([1.6,1])
    with col_l:
        st.markdown('<div class="sec-label">Recent Activity</div>', unsafe_allow_html=True)
        recent = sorted(st.session_state.audit, key=lambda x: x["timestamp"], reverse=True)[:8]
        ticons = {"Message":"💬","Roster":"📅","Calendar":"🗓️"}
        for item in recent:
            ic = ticons.get(item["type"],"📌")
            st.markdown(f"""
            <div class="activity-row">
              <div class="activity-icon">{ic}</div>
              <div style="flex:1;">
                <div style="font-size:13px;font-weight:500;color:#1F1A2E;">{item["action"]} — {item["ref"]}</div>
                <div style="font-size:11px;color:#9CA3AF;">{uname(item["user"])} · {item["timestamp"]}</div>
              </div>
              {sbdg(item["status"])}
            </div>
            """, unsafe_allow_html=True)
    with col_r:
        st.markdown('<div class="sec-label">Upcoming Events</div>', unsafe_allow_html=True)
        evts = sorted([e for e in st.session_state.cal_events if e["date"]>=TODAY.isoformat() and (e["type"]=="Shared" or e.get("owner")==uid)], key=lambda x: x["date"])[:5]
        if evts:
            for e in evts:
                tcls = "evt-shared" if e["type"]=="Shared" else "evt-private"
                tstr = e.get("time","All day") if not e.get("all_day") else "All day"
                st.markdown(f"""
                <div class="card" style="padding:12px 14px;margin-bottom:8px;">
                  <div style="font-size:12px;font-weight:700;color:#7C3AED;">{fmt_dt(e["date"])}</div>
                  <div style="font-size:13px;font-weight:500;margin:3px 0;">{e["title"]}</div>
                  <span class="cal-evt {tcls}">{e["category"]}</span>
                  <span style="font-size:11px;color:#9CA3AF;margin-left:6px;">{tstr}</span>
                </div>
                """, unsafe_allow_html=True)
        else:
            st.markdown('<div class="banner-info">No upcoming events.</div>', unsafe_allow_html=True)


# ── Messages Inbox ─────────────────────────────────────────────
def page_messages():
    uid = st.session_state.user_id
    st.markdown('<div class="page-header"><h2>💬 Messages</h2><p>All messages are reviewed by the AI filter before delivery to ensure calm, constructive communication.</p></div>', unsafe_allow_html=True)
    cc, cf = st.columns([1,3])
    with cc:
        if st.button("✏️  Compose Message", type="primary", use_container_width=True):
            st.session_state.compose_step = "form"
            st.session_state.compose_draft = {}
            st.session_state.ai_result = None
            nav("compose")
    with cf:
        ftopic = st.selectbox("Filter", ["All Topics","Financial","Appointments","Education","Travel","Medical","Out of School Activities"], key="mf", label_visibility="collapsed")
    st.markdown("<hr/>", unsafe_allow_html=True)
    t_all, t_in, t_sent = st.tabs(["All","Inbox","Sent"])
    all_msgs = [m for m in st.session_state.messages if m["from_user"]==uid or m["to_user"]==uid]
    inbox = [m for m in all_msgs if m["to_user"]==uid]
    sent  = [m for m in all_msgs if m["from_user"]==uid]
    def render_msgs(lst, lbl):
        filtered = [m for m in lst if ftopic=="All Topics" or m["topic"]==ftopic]
        if not filtered:
            st.markdown('<div class="banner-info">No messages to display.</div>', unsafe_allow_html=True); return
        for m in sorted(filtered, key=lambda x: x["timestamp"], reverse=True):
            unread = uid not in m.get("read_by",[])
            bl = "border-left:4px solid #7C3AED;" if unread else ""
            oname = uname(m["from_user"] if m["from_user"]!=uid else m["to_user"])
            direction = "From" if m["from_user"]!=uid else "To"
            unread_tag = '<strong style="font-size:11px;color:#7C3AED;">● New</strong>' if unread else ""
            st.markdown(f"""
            <div class="card card-link" style="{bl}">
              <div style="display:flex;align-items:flex-start;justify-content:space-between;gap:12px;">
                <div style="flex:1;">
                  <div style="display:flex;gap:7px;flex-wrap:wrap;margin-bottom:5px;">{tbdg(m["topic"])} {rbdg(m["response_type"])} {sbdg(m["status"])} {unread_tag}</div>
                  <div style="font-size:15px;font-weight:600;color:#1F1A2E;">{m["title"]}</div>
                  <div style="font-size:12px;color:#6B7280;margin-top:3px;">{direction}: {oname} · {fmt_dt(m["timestamp"])}</div>
                </div>
                <div style="font-size:11px;color:#9CA3AF;text-align:right;">{m["id"]}</div>
              </div>
            </div>
            """, unsafe_allow_html=True)
            if st.button(f"Open → {m['title'][:40]}", key=f"om_{m['id']}_{lbl}"):
                st.session_state.viewing_msg_id = m["id"]
                if uid not in m["read_by"]: m["read_by"].append(uid)
                nav("message_detail")
    with t_all:  render_msgs(all_msgs, "a")
    with t_in:   render_msgs(inbox, "i")
    with t_sent: render_msgs(sent, "s")

# ── Compose ────────────────────────────────────────────────────
def page_compose():
    step = st.session_state.compose_step
    if step == "form":      _compose_form()
    elif step == "reviewing": _compose_reviewing()
    elif step == "ai_result": _compose_result()

def _compose_form():
    st.markdown('<div class="page-header"><h2>✏️ Compose Message</h2><p>All messages are reviewed by the AI filter before delivery.</p></div>', unsafe_allow_html=True)
    if st.button("← Back to Messages"): nav("messages")
    st.markdown('<div style="height:8px;"></div>', unsafe_allow_html=True)
    draft = st.session_state.compose_draft
    TOPICS = ["","Financial","Appointments","Education","Travel","Medical","Out of School Activities"]
    RTS = ["No Response Required","Confirmation Required","Response Required"]
    with st.form("cf"):
        st.markdown('<div class="sec-label">Message Details</div>', unsafe_allow_html=True)
        topic = st.selectbox("Topic *", TOPICS, index=TOPICS.index(draft.get("topic","")) if draft.get("topic") in TOPICS else 0, help="Select the most relevant topic.")
        title = st.text_input("Message Title *", value=draft.get("title",""), placeholder="A clear, brief title for your message", max_chars=120)
        body  = st.text_area("Message Body *", value=draft.get("body",""), placeholder="Keep your language calm, factual, and focused on the children's needs.", height=160, max_chars=2000)
        if body:
            qc = ai_filter(body)
            if qc["flagged"]:
                hl = highlight_flagged(body, qc["flagged"])
                st.markdown(f'<div class="banner-warning">⚠️ <strong>Draft check:</strong> The following terms may affect AI approval and are highlighted below.<br/><div style="margin-top:8px;padding:10px;background:#fff;border-radius:6px;font-size:13px;">{hl}</div></div>', unsafe_allow_html=True)
        st.markdown("<hr/>", unsafe_allow_html=True)
        st.markdown('<div class="sec-label">Response Type</div>', unsafe_allow_html=True)
        rt = st.radio("Response required:", RTS, index=RTS.index(draft.get("response_type","No Response Required")), horizontal=True)
        rt_desc = {"No Response Required":"The recipient will receive this as information only.","Confirmation Required":"The recipient will be asked to confirm receipt or attendance.","Response Required":"The recipient will be asked to reply, agree, or reject."}
        st.caption(rt_desc[rt])
        sub = st.form_submit_button("Send for AI Review →", type="primary", use_container_width=True)
        if sub:
            errs = []
            if not topic: errs.append("Please select a message topic.")
            if not title.strip(): errs.append("Please enter a message title.")
            if not body.strip():  errs.append("Please enter a message body.")
            if errs:
                for e in errs: st.error(e)
            else:
                st.session_state.compose_draft = {"topic":topic,"title":title.strip(),"body":body.strip(),"response_type":rt}
                st.session_state.compose_step = "reviewing"
                st.rerun()

def _compose_reviewing():
    st.markdown('<div class="page-header"><h2>🤖 AI Review in Progress</h2><p>Your message is being analysed for tone, language, and intent.</p></div>', unsafe_allow_html=True)
    with st.spinner("Analysing your message…"):
        time.sleep(2)
        result = ai_filter(st.session_state.compose_draft["body"])
        st.session_state.ai_result = result
        st.session_state.compose_step = "ai_result"
        st.rerun()

def _compose_result():
    result = st.session_state.ai_result
    draft  = st.session_state.compose_draft
    uid    = st.session_state.user_id
    if result["status"] == "Approved":
        st.markdown('<div class="page-header" style="background:linear-gradient(135deg,#065F46,#059669);"><h2>✅ Message Approved & Sent</h2><p>Your message has been delivered to the other co-parent.</p></div>', unsafe_allow_html=True)
        st.markdown(f'<div class="ai-approved"><div style="font-size:15px;font-weight:700;color:#065F46;">✅ AI Filter: Approved</div><div style="font-size:13px;margin-top:6px;">Your message has passed the AI communication review and has been delivered to {ou()["name"]}.</div></div>', unsafe_allow_html=True)
        new_id = f"MSG-{len(st.session_state.messages)+1:03d}"
        if not any(m["id"]==new_id for m in st.session_state.messages):
            st.session_state.messages.append({
                "id":new_id,"from_user":uid,"to_user":ou_id(),"topic":draft["topic"],"title":draft["title"],"body":draft["body"],
                "timestamp":datetime.now().strftime("%Y-%m-%d %H:%M"),"response_type":draft["response_type"],
                "status":"Sent","ai_status":"Approved","read_by":[uid],"replies":[],
                "timeline":[(datetime.now().strftime("%Y-%m-%d %H:%M"),f"Message sent by {cu()['name']}"),(datetime.now().strftime("%Y-%m-%d %H:%M"),"AI Filter: Approved")],
                "calendar_linked":False,
            })
            add_audit(uid,"Message sent",new_id,"Message","Approved")
        st.markdown(f'<div class="card"><div style="display:flex;gap:8px;flex-wrap:wrap;margin-bottom:8px;">{tbdg(draft["topic"])} {rbdg(draft["response_type"])}</div><div style="font-size:15px;font-weight:600;">{draft["title"]}</div><div style="font-size:13px;color:#374151;margin-top:8px;">{draft["body"]}</div></div>', unsafe_allow_html=True)
        ca, cb = st.columns(2)
        with ca:
            if st.button("← Back to Messages", use_container_width=True):
                st.session_state.compose_step="form"; st.session_state.compose_draft={}; nav("messages")
        with cb:
            if st.button("✏️ Compose New", type="primary", use_container_width=True):
                st.session_state.compose_step="form"; st.session_state.compose_draft={}; st.session_state.ai_result=None; st.rerun()
    else:
        st.markdown('<div class="page-header" style="background:linear-gradient(135deg,#7F1D1D,#DC2626);"><h2>⚠️ Message Requires Revision</h2><p>The AI filter has identified language that may not meet communication standards.</p></div>', unsafe_allow_html=True)
        st.markdown(f'<div class="ai-blocked"><div style="font-size:15px;font-weight:700;color:#991B1B;">❌ AI Filter: Not Approved</div><div style="font-size:13px;margin-top:6px;">{result["reason"]}</div><div style="margin-top:10px;font-size:12px;color:#6B7280;">💡 Filtered encourages <strong>neutral, child-focused communication</strong>. The suggested version below preserves your intent in a constructive way.</div></div>', unsafe_allow_html=True)
        col_o, col_r = st.columns(2)
        with col_o:
            st.markdown('<div class="sec-label">Your Original Draft</div>', unsafe_allow_html=True)
            hl = highlight_flagged(draft["body"], result["flagged"])
            st.markdown(f'<div class="card" style="background:#FEF2F2;border-color:#FECACA;font-size:13px;line-height:1.6;">{hl}</div>', unsafe_allow_html=True)
            if result["flagged"]:
                terms = ", ".join(f"<code>{t}</code>" for t in result["flagged"])
                st.markdown(f'<div class="banner-warning">Flagged terms: {terms}</div>', unsafe_allow_html=True)
        with col_r:
            st.markdown('<div class="sec-label">AI Suggested Version</div>', unsafe_allow_html=True)
            st.markdown('<div class="banner-info">✏️ The suggested version is ready for you to edit before resubmitting.</div>', unsafe_allow_html=True)
        st.markdown('<div class="sec-label" style="margin-top:14px;">Edit & Resubmit</div>', unsafe_allow_html=True)
        with st.form("rsf"):
            new_body = st.text_area("Edit the suggested version:", value=result["rewrite"] or draft["body"], height=140)
            rc1, rc2 = st.columns(2)
            with rc1: cancel = st.form_submit_button("← Discard & Start Over", use_container_width=True)
            with rc2: resub  = st.form_submit_button("Resubmit for AI Review →", type="primary", use_container_width=True)
            if cancel:
                st.session_state.compose_step="form"; st.session_state.compose_draft={}; st.session_state.ai_result=None; nav("messages")
            if resub:
                st.session_state.compose_draft["body"] = new_body.strip()
                st.session_state.compose_step = "reviewing"
                st.rerun()


# ── Message Detail ─────────────────────────────────────────────
def page_message_detail():
    uid = st.session_state.user_id
    mid = st.session_state.viewing_msg_id
    msg = next((m for m in st.session_state.messages if m["id"]==mid), None)
    if not msg:
        st.error("Message not found.")
        if st.button("← Back"): nav("messages")
        return
    if st.button("← Back to Messages"): nav("messages")
    st.markdown('<div style="height:8px;"></div>', unsafe_allow_html=True)
    direction = f"From {uname(msg['from_user'])}" if msg["from_user"]!=uid else f"To {uname(msg['to_user'])}"
    st.markdown(f"""
    <div class="card">
      <div style="display:flex;align-items:flex-start;justify-content:space-between;flex-wrap:wrap;gap:8px;">
        <div>
          <div style="display:flex;gap:7px;flex-wrap:wrap;margin-bottom:8px;">{tbdg(msg["topic"])} {rbdg(msg["response_type"])} {sbdg(msg["status"])} {sbdg(msg["ai_status"])}</div>
          <div style="font-size:19px;font-weight:700;color:#1F1A2E;">{msg["title"]}</div>
          <div style="font-size:12px;color:#9CA3AF;margin-top:5px;">{direction} · {fmt_dt(msg["timestamp"])} · {msg["id"]}</div>
        </div>
        {"<div style='font-size:20px;'>🔗</div>" if msg.get("calendar_linked") else ""}
      </div>
    </div>
    """, unsafe_allow_html=True)
    col_l, col_r = st.columns([1.6,1])
    with col_l:
        st.markdown('<div class="sec-label">Message</div>', unsafe_allow_html=True)
        is_mine = msg["from_user"]==uid
        bcls = "msg-bubble-out" if is_mine else "msg-bubble-in"
        st.markdown(f'<div class="{bcls}" style="font-size:14px;line-height:1.65;">{msg["body"]}</div>', unsafe_allow_html=True)
        if msg["replies"]:
            st.markdown('<div class="sec-label" style="margin-top:14px;">Replies</div>', unsafe_allow_html=True)
            for rep in msg["replies"]:
                rmine = rep["from_user"]==uid
                rcls = "msg-bubble-out" if rmine else "msg-bubble-in"
                st.markdown(f'<div class="{rcls}" style="font-size:13px;line-height:1.55;"><strong style="font-size:11px;color:#7C3AED;">{uname(rep["from_user"])}</strong><br/>{rep["text"]}<div style="font-size:10px;color:#9CA3AF;margin-top:4px;">{fmt_dt(rep["timestamp"])}</div></div>', unsafe_allow_html=True)
        is_recip = msg["to_user"]==uid
        rt = msg["response_type"]
        st_val = msg["status"]
        if is_recip and st_val in ("Sent","Pending"):
            st.markdown('<div class="sec-label" style="margin-top:16px;">Your Response</div>', unsafe_allow_html=True)
            if rt == "Confirmation Required":
                if st.button("✅ Confirm Receipt", type="primary"):
                    msg["status"]="Confirmed"
                    msg["timeline"].append((datetime.now().strftime("%Y-%m-%d %H:%M"),f"{cu()['name']} confirmed"))
                    add_audit(uid,"Message confirmed",mid,"Message","Confirmed"); st.rerun()
            elif rt == "Response Required":
                with st.form("rf"):
                    reply_text = st.text_area("Your response:", height=90, placeholder="Write your response here…")
                    ra,rb,rc = st.columns(3)
                    with ra: agree = st.form_submit_button("✅ Agree")
                    with rb: reply = st.form_submit_button("💬 Reply", type="primary")
                    with rc: reject = st.form_submit_button("❌ Reject")
                    if agree:
                        msg["status"]="Agreed"
                        msg["replies"].append({"from_user":uid,"text":reply_text or "Agreed.","timestamp":datetime.now().strftime("%Y-%m-%d %H:%M")})
                        msg["timeline"].append((datetime.now().strftime("%Y-%m-%d %H:%M"),f"{cu()['name']} agreed"))
                        add_audit(uid,"Message agreed",mid,"Message","Agreed"); st.rerun()
                    if reply and reply_text.strip():
                        msg["status"]="Responded"
                        msg["replies"].append({"from_user":uid,"text":reply_text.strip(),"timestamp":datetime.now().strftime("%Y-%m-%d %H:%M")})
                        msg["timeline"].append((datetime.now().strftime("%Y-%m-%d %H:%M"),f"{cu()['name']} replied"))
                        add_audit(uid,"Message replied",mid,"Message","Responded"); st.rerun()
                    if reject:
                        msg["status"]="Rejected"
                        msg["timeline"].append((datetime.now().strftime("%Y-%m-%d %H:%M"),f"{cu()['name']} rejected"))
                        add_audit(uid,"Message rejected",mid,"Message","Rejected"); st.rerun()
        if msg["status"]=="Agreed" and not msg.get("calendar_linked"):
            st.markdown('<div style="height:6px;"></div>', unsafe_allow_html=True)
            if st.button("📅 Add to Shared Calendar"):
                st.session_state.cal_events.append({
                    "id":f"EVT-{len(st.session_state.cal_events)+1:03d}",
                    "title":msg["title"],"date":TODAY.isoformat(),"end_date":None,
                    "type":"Shared","category":msg["topic"],"source":msg["id"],"owner":None,"all_day":True,
                })
                msg["calendar_linked"]=True; st.rerun()
    with col_r:
        st.markdown('<div class="sec-label">Status Timeline</div>', unsafe_allow_html=True)
        st.markdown('<div class="tl-wrap">', unsafe_allow_html=True)
        for ts, desc in msg.get("timeline",[]):
            st.markdown(f'<div class="tl-item"><strong style="font-size:11px;color:#7C3AED;">{ts}</strong><br/>{desc}</div>', unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)
        st.markdown('<div class="sec-label" style="margin-top:14px;">Details</div>', unsafe_allow_html=True)
        st.markdown(f'<div class="card" style="font-size:12px;line-height:2;"><b>ID:</b> {msg["id"]}<br/><b>From:</b> {uname(msg["from_user"])}<br/><b>To:</b> {uname(msg["to_user"])}<br/><b>Sent:</b> {fmt_dt(msg["timestamp"])}<br/><b>Topic:</b> {msg["topic"]}<br/><b>AI Status:</b> {msg["ai_status"]}<br/><b>Calendar:</b> {"Linked" if msg.get("calendar_linked") else "Not linked"}</div>', unsafe_allow_html=True)


# ── Roster ─────────────────────────────────────────────────────
def page_roster():
    uid = st.session_state.user_id
    st.markdown('<div class="page-header"><h2>📅 Roster Management</h2><p>Request and manage changes to agreed care arrangements. All requests pass through AI review before delivery.</p></div>', unsafe_allow_html=True)
    ca,_ = st.columns([1,3])
    with ca:
        if st.button("➕ New Request", type="primary", use_container_width=True):
            st.session_state.roster_step="form"; st.session_state.roster_draft={}; st.session_state.roster_ai_result=None
            nav("roster_create")
    st.markdown("<hr/>", unsafe_allow_html=True)
    t_all, t_in, t_out = st.tabs(["All Requests","Incoming","Outgoing"])
    all_r = st.session_state.roster
    incoming = [r for r in all_r if r["to_user"]==uid]
    outgoing = [r for r in all_r if r["from_user"]==uid]
    def render_roster(lst, lbl):
        if not lst:
            st.markdown('<div class="banner-info">No roster requests to display.</div>', unsafe_allow_html=True); return
        for r in sorted(lst, key=lambda x: x["timestamp"], reverse=True):
            dstr = fmt_dt(r["start_date"])
            if r["date_type"]=="Range" and r.get("end_date"):
                dstr = f'{fmt_dt(r["start_date"])} → {fmt_dt(r["end_date"])}'
            direction = "Incoming" if r["to_user"]==uid else "Outgoing"
            dcls = "b-purple" if direction=="Incoming" else "b-blue"
            st.markdown(f"""
            <div class="card card-link">
              <div style="display:flex;justify-content:space-between;align-items:flex-start;gap:10px;">
                <div style="flex:1;">
                  <div style="display:flex;gap:7px;flex-wrap:wrap;margin-bottom:6px;">{sbdg(r["status"])} {bdg(direction,dcls)} {bdg(r["date_type"]+" Date","b-grey")}</div>
                  <div style="font-size:15px;font-weight:600;color:#1F1A2E;">{r["title"]}</div>
                  <div style="font-size:12px;color:#6B7280;margin-top:3px;">📅 {dstr}</div>
                  <div style="font-size:12px;color:#9CA3AF;margin-top:2px;">From {uname(r["from_user"])} · {fmt_dt(r["timestamp"])}</div>
                </div>
                <div style="font-size:11px;color:#9CA3AF;">{r["id"]}</div>
              </div>
            </div>
            """, unsafe_allow_html=True)
            if st.button(f"View → {r['title'][:45]}", key=f"vr_{r['id']}_{lbl}"):
                st.session_state.viewing_rst_id=r["id"]; nav("roster_detail")
    with t_all:  render_roster(all_r,"a")
    with t_in:   render_roster(incoming,"i")
    with t_out:  render_roster(outgoing,"o")

def page_roster_create():
    uid = st.session_state.user_id
    st.markdown('<div class="page-header"><h2>➕ New Roster Request</h2><p>Submit a clear, structured request for a change to agreed care arrangements.</p></div>', unsafe_allow_html=True)
    if st.button("← Back to Roster"): nav("roster")
    st.markdown('<div style="height:8px;"></div>', unsafe_allow_html=True)
    step = st.session_state.roster_step
    if step == "form":
        draft = st.session_state.roster_draft
        with st.form("rof"):
            st.markdown('<div class="sec-label">Request Details</div>', unsafe_allow_html=True)
            rtitle  = st.text_input("Request Title *", value=draft.get("title",""), placeholder="e.g. Care swap request — weekend of 17–18 May")
            dtype   = st.radio("Date type *", ["Single Date","Date Range"], horizontal=True)
            if dtype=="Single Date":
                sd = st.date_input("Date *", value=TODAY+timedelta(days=7), min_value=TODAY)
                ed = None
            else:
                c1,c2 = st.columns(2)
                with c1: sd = st.date_input("Start Date *", value=TODAY+timedelta(days=7), min_value=TODAY)
                with c2: ed = st.date_input("End Date *",   value=TODAY+timedelta(days=14), min_value=TODAY)
            reason = st.text_area("Reason for Request *", value=draft.get("reason",""), placeholder="Please provide a clear, practical reason for this request.", height=120)
            sub = st.form_submit_button("Send for AI Review →", type="primary", use_container_width=True)
            if sub:
                errs=[]
                if not rtitle.strip(): errs.append("Please enter a request title.")
                if not reason.strip(): errs.append("Please provide a reason.")
                if dtype=="Date Range" and ed and ed<sd: errs.append("End date must be after start date.")
                if errs:
                    for e in errs: st.error(e)
                else:
                    st.session_state.roster_draft={"title":rtitle.strip(),"date_type":"Single" if dtype=="Single Date" else "Range","start_date":sd.isoformat(),"end_date":ed.isoformat() if ed else None,"reason":reason.strip()}
                    st.session_state.roster_step="reviewing"; st.rerun()
    elif step == "reviewing":
        with st.spinner("AI filter reviewing your request…"):
            time.sleep(1.8)
            res = ai_filter(st.session_state.roster_draft["reason"])
            st.session_state.roster_ai_result=res
            st.session_state.roster_step="result"; st.rerun()
    elif step == "result":
        res   = st.session_state.roster_ai_result
        draft = st.session_state.roster_draft
        if res["status"]=="Approved":
            st.markdown('<div class="ai-approved"><strong>✅ AI Filter: Approved</strong> — Your request has been sent.</div>', unsafe_allow_html=True)
            new_id = f"RST-{len(st.session_state.roster)+1:03d}"
            if not any(r["id"]==new_id for r in st.session_state.roster):
                st.session_state.roster.append({"id":new_id,"from_user":uid,"to_user":ou_id(),"title":draft["title"],"date_type":draft["date_type"],"start_date":draft["start_date"],"end_date":draft.get("end_date"),"reason":draft["reason"],"timestamp":datetime.now().strftime("%Y-%m-%d %H:%M"),"status":"Pending","ai_status":"Approved","response_reason":"","alternative_date":"","timeline":[(datetime.now().strftime("%Y-%m-%d %H:%M"),f"Request created by {cu()['name']}"),(datetime.now().strftime("%Y-%m-%d %H:%M"),"AI Filter: Approved")],"calendar_linked":False})
                add_audit(uid,"Roster request created",new_id,"Roster","Pending")
            st.markdown(f'<div class="card"><div style="font-size:15px;font-weight:600;">{draft["title"]}</div><div style="font-size:12px;color:#6B7280;margin-top:4px;">📅 {fmt_dt(draft["start_date"])}{(" → "+fmt_dt(draft["end_date"])) if draft.get("end_date") else ""}</div><div style="font-size:13px;margin-top:8px;color:#374151;">{draft["reason"]}</div></div>', unsafe_allow_html=True)
            if st.button("← Back to Roster", type="primary"):
                st.session_state.roster_step="form"; st.session_state.roster_draft={}; nav("roster")
        else:
            st.markdown(f'<div class="ai-blocked"><strong>❌ AI Filter: Not Approved</strong><br/>{res["reason"]}</div>', unsafe_allow_html=True)
            with st.form("rrs"):
                nb = st.text_area("Edit the reason and resubmit:", value=res["rewrite"] or draft["reason"], height=100)
                rc1,rc2 = st.columns(2)
                with rc1: can = st.form_submit_button("← Discard")
                with rc2: sub = st.form_submit_button("Resubmit →", type="primary")
                if can:
                    st.session_state.roster_step="form"; st.session_state.roster_draft={}; nav("roster")
                if sub:
                    st.session_state.roster_draft["reason"]=nb.strip()
                    st.session_state.roster_step="reviewing"; st.rerun()

def page_roster_detail():
    uid = st.session_state.user_id
    rid = st.session_state.viewing_rst_id
    r = next((x for x in st.session_state.roster if x["id"]==rid), None)
    if not r:
        st.error("Request not found.")
        if st.button("← Back"): nav("roster")
        return
    if st.button("← Back to Roster"): nav("roster")
    st.markdown('<div style="height:8px;"></div>', unsafe_allow_html=True)
    dstr = fmt_dt(r["start_date"])
    if r["date_type"]=="Range" and r.get("end_date"):
        dstr = f'{fmt_dt(r["start_date"])} → {fmt_dt(r["end_date"])}'
    st.markdown(f"""
    <div class="card">
      <div style="display:flex;gap:8px;flex-wrap:wrap;margin-bottom:8px;">{sbdg(r["status"])} {bdg(r["date_type"]+" Date","b-grey")} {bdg("AI: "+r["ai_status"],"b-green" if r["ai_status"]=="Approved" else "b-red")}</div>
      <div style="font-size:19px;font-weight:700;color:#1F1A2E;">{r["title"]}</div>
      <div style="font-size:13px;color:#6B7280;margin-top:5px;">📅 {dstr} · From {uname(r["from_user"])} · {fmt_dt(r["timestamp"])}</div>
    </div>
    """, unsafe_allow_html=True)
    cl,cr = st.columns([1.6,1])
    with cl:
        st.markdown('<div class="sec-label">Reason</div>', unsafe_allow_html=True)
        st.markdown(f'<div class="card" style="font-size:14px;line-height:1.65;">{r["reason"]}</div>', unsafe_allow_html=True)
        if r.get("response_reason"):
            st.markdown('<div class="sec-label">Rejection Reason</div>', unsafe_allow_html=True)
            st.markdown(f'<div class="card" style="background:#FEF2F2;border-color:#FECACA;font-size:13px;">{r["response_reason"]}</div>', unsafe_allow_html=True)
        if r.get("alternative_date"):
            st.markdown(f'<div class="banner-info">📅 <strong>Alternative date proposed:</strong> {fmt_dt(r["alternative_date"])}</div>', unsafe_allow_html=True)
        if r["to_user"]==uid and r["status"]=="Pending":
            st.markdown('<div class="sec-label" style="margin-top:16px;">Your Response</div>', unsafe_allow_html=True)
            with st.form("rrf"):
                action = st.radio("Action:", ["Accept","Reject"], horizontal=True)
                rtext  = st.text_area("Reason (required if rejecting):", height=80, placeholder="Provide a reason if rejecting…")
                alt_dt = st.date_input("Propose alternative date (optional):", value=None, min_value=TODAY)
                sub = st.form_submit_button("Submit Response", type="primary", use_container_width=True)
                if sub:
                    if action=="Reject" and not rtext.strip():
                        st.error("Please provide a reason for rejecting this request.")
                    else:
                        r["status"]="Accepted" if action=="Accept" else "Rejected"
                        r["response_reason"]=rtext.strip()
                        r["alternative_date"]=alt_dt.isoformat() if alt_dt and action=="Reject" else ""
                        r["timeline"].append((datetime.now().strftime("%Y-%m-%d %H:%M"),f"{cu()['name']} {action.lower()}ed the request"))
                        if action=="Accept":
                            st.session_state.cal_events.append({"id":f"EVT-{len(st.session_state.cal_events)+1:03d}","title":r["title"],"date":r["start_date"],"end_date":r.get("end_date"),"type":"Shared","category":"Care Arrangement","source":r["id"],"owner":None,"all_day":True})
                            r["calendar_linked"]=True
                            r["timeline"].append((datetime.now().strftime("%Y-%m-%d %H:%M"),"Shared calendar updated"))
                        add_audit(uid,f"Roster request {r['status'].lower()}",rid,"Roster",r["status"]); st.rerun()
        if r.get("calendar_linked"):
            st.markdown('<div class="banner-success" style="margin-top:10px;">🗓️ <strong>Calendar updated</strong> — this arrangement is on the shared calendar.</div>', unsafe_allow_html=True)
    with cr:
        st.markdown('<div class="sec-label">Status Timeline</div>', unsafe_allow_html=True)
        st.markdown('<div class="tl-wrap">', unsafe_allow_html=True)
        for ts, desc in r.get("timeline",[]):
            st.markdown(f'<div class="tl-item"><strong style="font-size:11px;color:#7C3AED;">{ts}</strong><br/>{desc}</div>', unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)


# ── Calendar ───────────────────────────────────────────────────
def page_calendar():
    uid = st.session_state.user_id
    yr  = st.session_state.cal_year
    mo  = st.session_state.cal_month
    st.markdown('<div class="page-header"><h2>🗓️ Shared Calendar</h2><p>View agreed arrangements, shared events, and personal private entries in one place.</p></div>', unsafe_allow_html=True)
    cn1,cn2,cn3,cad = st.columns([1,2,1,1.5])
    with cn1:
        if st.button("◀ Prev", use_container_width=True):
            if mo==1: st.session_state.cal_month=12; st.session_state.cal_year-=1
            else: st.session_state.cal_month-=1
            st.rerun()
    with cn2:
        st.markdown(f'<div style="text-align:center;padding:8px 0;font-size:17px;font-weight:700;color:#1F1A2E;">{cal_module.month_name[mo]} {yr}</div>', unsafe_allow_html=True)
    with cn3:
        if st.button("Next ▶", use_container_width=True):
            if mo==12: st.session_state.cal_month=1; st.session_state.cal_year+=1
            else: st.session_state.cal_month+=1
            st.rerun()
    with cad:
        if st.button("+ Private Event", type="primary", use_container_width=True):
            st.session_state.cal_adding=True
    st.markdown('<div style="display:flex;gap:14px;align-items:center;margin-bottom:10px;flex-wrap:wrap;"><span><span class="cal-evt evt-shared">■</span> <span style="font-size:12px;color:#374151;">Shared arrangement</span></span><span><span class="cal-evt evt-private">■</span> <span style="font-size:12px;color:#374151;">Private (your view only)</span></span></div>', unsafe_allow_html=True)
    if st.session_state.get("cal_adding"):
        with st.expander("Add Private Event", expanded=True):
            with st.form("aef"):
                et = st.text_input("Event title *", placeholder="Enter event title")
                ed2 = st.date_input("Date *", value=TODAY)
                ead = st.checkbox("All day", value=True)
                etm = st.text_input("Time (if not all day)", placeholder="e.g. 14:30") if not ead else ""
                cs,cc = st.columns(2)
                with cs: save_e = st.form_submit_button("Save Event", type="primary")
                with cc: cancel_e = st.form_submit_button("Cancel")
                if save_e:
                    if not et.strip(): st.error("Please enter an event title.")
                    else:
                        st.session_state.cal_events.append({"id":f"EVT-{len(st.session_state.cal_events)+1:03d}","title":f"Personal: {et.strip()}","date":ed2.isoformat(),"end_date":None,"type":"Private","category":"Personal","source":None,"owner":uid,"all_day":ead,"time":etm})
                        st.session_state.cal_adding=False; st.rerun()
                if cancel_e: st.session_state.cal_adding=False; st.rerun()
    # Build calendar HTML
    cal_obj = cal_module.Calendar(0)
    weeks = cal_obj.monthdatescalendar(yr, mo)
    month_str = f"{yr}-{mo:02d}"
    day_evts = {}
    for e in st.session_state.cal_events:
        if e["type"]=="Shared" and e["date"][:7]==month_str:
            day_evts.setdefault(e["date"],[]).append(e)
        elif e["type"]=="Private" and e.get("owner")==uid and e["date"][:7]==month_str:
            day_evts.setdefault(e["date"],[]).append(e)
    dows = "".join(f'<div class="cal-dow">{d}</div>' for d in ["Mon","Tue","Wed","Thu","Fri","Sat","Sun"])
    cells = ""
    for week in weeks:
        for d in week:
            dstr = d.isoformat()
            cls = "cal-cell"
            if d==TODAY: cls+=" today"
            if d.month!=mo: cls+=" other"
            num_style = "font-weight:800;color:#7C3AED;" if d==TODAY else ""
            evs = day_evts.get(dstr,[])
            eh = ""
            for ev in evs[:3]:
                ecls = "evt-shared" if ev["type"]=="Shared" else "evt-private"
                eh += f'<div class="cal-evt {ecls}">{ev["title"][:16]}</div>'
            if len(evs)>3: eh+=f'<div style="font-size:9px;color:#9CA3AF;">+{len(evs)-3} more</div>'
            cells += f'<div class="{cls}"><div class="cal-num" style="{num_style}">{d.day}</div>{eh}</div>'
    st.markdown(f'<div class="cal-wrap"><div class="cal-grid">{dows}{cells}</div></div>', unsafe_allow_html=True)
    st.markdown("<hr/>", unsafe_allow_html=True)
    st.markdown('<div class="sec-label">Events This Month</div>', unsafe_allow_html=True)
    visible = sorted([e for e in st.session_state.cal_events if e["date"][:7]==month_str and (e["type"]=="Shared" or e.get("owner")==uid)], key=lambda x: x["date"])
    if not visible:
        st.markdown('<div class="banner-info">No events this month.</div>', unsafe_allow_html=True)
    for e in visible:
        ecls = "b-purple" if e["type"]=="Shared" else "b-grey"
        tstr = e.get("time","All day") if not e.get("all_day") else "All day"
        src  = f' · Source: {e["source"]}' if e.get("source") else ""
        st.markdown(f"""
        <div class="card" style="padding:12px 16px;margin-bottom:8px;display:flex;align-items:center;gap:14px;">
          <div style="min-width:50px;text-align:center;">
            <div style="font-size:18px;font-weight:700;color:#7C3AED;">{fmt_dt(e["date"]).split()[0]}</div>
            <div style="font-size:10px;color:#6B7280;">{" ".join(fmt_dt(e["date"]).split()[1:3]) if len(fmt_dt(e["date"]).split())>1 else ""}</div>
          </div>
          <div style="flex:1;">
            <div style="font-size:14px;font-weight:600;">{e["title"]}</div>
            <div style="font-size:11px;color:#9CA3AF;margin-top:2px;">{tstr}{src}</div>
          </div>
          {bdg(e["type"],ecls)} {bdg(e["category"],"b-grey")}
        </div>
        """, unsafe_allow_html=True)
        if e["type"]=="Private" and e.get("owner")==uid:
            _,cd,_ = st.columns([6,1,6])
            with cd:
                if st.button("🗑️", key=f"del_{e['id']}", help="Delete event"):
                    st.session_state.cal_events=[x for x in st.session_state.cal_events if x["id"]!=e["id"]]; st.rerun()


# ── AI Buddy ───────────────────────────────────────────────────
def page_ai_buddy():
    st.markdown('<div class="page-header"><h2>🤖 AI Buddy</h2><p>Your co-parenting communication guide. Ask for advice on tone, structure, and constructive language.</p></div>', unsafe_allow_html=True)
    prompts = ["How should I phrase a schedule change request?","How does the AI filter work?","What language should I avoid?","How do I keep messages child-focused?","Can Filtered records be used in mediation?"]
    st.markdown('<div class="sec-label">Suggested Questions</div>', unsafe_allow_html=True)
    pcols = st.columns(len(prompts))
    for col, p in zip(pcols, prompts):
        with col:
            if st.button(p, key=f"p_{p[:15]}", use_container_width=True):
                st.session_state.buddy_history.append({"role":"user","text":p})
                st.session_state.buddy_history.append({"role":"assistant","text":buddy_respond(p)})
                st.rerun()
    st.markdown("<hr/>", unsafe_allow_html=True)
    for msg in st.session_state.buddy_history:
        if msg["role"]=="assistant":
            st.markdown(f'<div style="display:flex;gap:10px;align-items:flex-start;margin-bottom:14px;"><div style="width:36px;height:36px;border-radius:50%;background:#7C3AED;display:flex;align-items:center;justify-content:center;font-size:16px;flex-shrink:0;">🤖</div><div class="msg-bubble-in" style="font-size:14px;line-height:1.65;max-width:80%;">{msg["text"]}</div></div>', unsafe_allow_html=True)
        else:
            st.markdown(f'<div style="display:flex;gap:10px;align-items:flex-start;justify-content:flex-end;margin-bottom:14px;"><div class="msg-bubble-out" style="font-size:14px;line-height:1.65;max-width:80%;">{msg["text"]}</div><div style="width:36px;height:36px;border-radius:50%;background:#EDE9FE;display:flex;align-items:center;justify-content:center;font-size:16px;flex-shrink:0;">👤</div></div>', unsafe_allow_html=True)
    with st.form("bf", clear_on_submit=True):
        ci, cs = st.columns([5,1])
        with ci: uq = st.text_input("Ask AI Buddy…", placeholder="Type your question here…", label_visibility="collapsed")
        with cs: send = st.form_submit_button("Send →", type="primary", use_container_width=True)
        if send and uq.strip():
            st.session_state.buddy_history.append({"role":"user","text":uq.strip()})
            st.session_state.buddy_history.append({"role":"assistant","text":buddy_respond(uq.strip())})
            st.rerun()
    if len(st.session_state.buddy_history)>1:
        if st.button("Clear conversation"):
            st.session_state.buddy_history=[{"role":"assistant","text":"Hello! I am your AI Buddy — here to help you communicate calmly and constructively. How can I assist you today?"}]; st.rerun()

# ── Reports ────────────────────────────────────────────────────
def page_reports():
    uid = st.session_state.user_id
    st.markdown('<div class="page-header"><h2>📊 Reports & History</h2><p>A structured, immutable record of all communication, agreements, and key actions on your case.</p></div>', unsafe_allow_html=True)
    t_sh, t_sg, t_ex = st.tabs(["Shared History","Safeguarded Records","Export (Phase 2)"])
    with t_sh:
        st.markdown('<div style="height:6px;"></div>', unsafe_allow_html=True)
        ca,cb,_ = st.columns(3)
        with ca: ft = st.selectbox("Record type",["All Types","Message","Roster","Calendar"],key="rpt")
        with cb: fs = st.selectbox("Status",["All Statuses","Approved","Confirmed","Agreed","Accepted","Rejected"],key="rps")
        st.markdown("<hr/>", unsafe_allow_html=True)
        recs = st.session_state.audit
        if ft!="All Types": recs=[r for r in recs if r["type"]==ft]
        if fs!="All Statuses": recs=[r for r in recs if r["status"]==fs]
        recs=sorted(recs,key=lambda x:x["timestamp"],reverse=True)
        if not recs:
            st.markdown('<div class="banner-info">No records match the selected filters.</div>', unsafe_allow_html=True)
        ticons={"Message":"💬","Roster":"📅","Calendar":"🗓️"}
        for r in recs:
            ic=ticons.get(r["type"],"📌")
            st.markdown(f'<div class="card" style="padding:12px 18px;margin-bottom:8px;"><div style="display:flex;align-items:center;gap:12px;justify-content:space-between;flex-wrap:wrap;"><div style="display:flex;align-items:center;gap:10px;"><span style="font-size:18px;">{ic}</span><div><div style="font-size:13px;font-weight:600;color:#1F1A2E;">{r["action"]} — {r["ref"]}</div><div style="font-size:11px;color:#9CA3AF;">{uname(r["user"])} · {r["timestamp"]}</div></div></div><div style="display:flex;gap:6px;">{bdg(r["type"],"b-blue")} {sbdg(r["status"])}</div></div></div>', unsafe_allow_html=True)
        st.markdown(f'<div style="font-size:11px;color:#9CA3AF;text-align:right;margin-top:6px;">{len(recs)} records · Timestamps are immutable.</div>', unsafe_allow_html=True)
    with t_sg:
        st.markdown('<div style="height:6px;"></div>', unsafe_allow_html=True)
        st.markdown('<div class="safe-banner"><h3>🔒 Safeguarded Records — Private</h3><p style="color:#C4B5FD;font-size:13px;margin:0;">These records contain original blocked message drafts. They are <strong>not visible to the other party</strong> and are stored securely for your private review only. These records may be made available in authorised mediation or legal proceedings where appropriate.</p></div>', unsafe_allow_html=True)
        my_safe=[s for s in st.session_state.safeguarded if s["user"]==uid]
        if not my_safe:
            st.markdown('<div class="banner-info">No safeguarded records on your account.</div>', unsafe_allow_html=True)
        for s in my_safe:
            with st.expander(f"🔒 {s['id']} · {s['timestamp']} · Topic: {s['topic']}"):
                sa,sb=st.columns(2)
                with sa:
                    st.markdown('<div class="sec-label">Original Blocked Draft</div>', unsafe_allow_html=True)
                    st.markdown(f'<div class="ai-blocked" style="font-size:13px;">{s["original_draft"]}</div>', unsafe_allow_html=True)
                with sb:
                    st.markdown('<div class="sec-label">AI Reason for Blocking</div>', unsafe_allow_html=True)
                    st.markdown(f'<div class="banner-warning" style="font-size:13px;">{s["ai_reason"]}</div>', unsafe_allow_html=True)
                st.markdown(f'<div style="font-size:12px;color:#6B7280;margin-top:6px;"><b>Outcome:</b> {s["action"]}</div>', unsafe_allow_html=True)
        st.markdown('<div style="font-size:11px;color:#9CA3AF;margin-top:10px;">These records are private to you. Access by third parties requires authorisation.</div>', unsafe_allow_html=True)
    with t_ex:
        st.markdown('<div style="height:6px;"></div>', unsafe_allow_html=True)
        st.markdown('<div class="banner-phase2"><div style="font-size:18px;margin-bottom:8px;">📤 Export Reports</div><div style="font-weight:700;color:#5B21B6;font-size:16px;">Coming in Phase 2</div><div style="color:#4B3A8A;font-size:13px;margin-top:8px;">Export a structured audit report for mediation, legal proceedings, or safeguarding. Select record types, date ranges, and export formats (PDF, CSV). All exports are logged with a timestamp and scope.</div></div>', unsafe_allow_html=True)
        ca,cb=st.columns(2)
        with ca:
            st.selectbox("Record type",["All Records","Messages Only","Roster Only","Full Audit Trail"],disabled=True)
            st.date_input("From date",value=TODAY-timedelta(days=30),disabled=True)
        with cb:
            st.selectbox("Format",["PDF Report","CSV Data","JSON Export"],disabled=True)
            st.date_input("To date",value=TODAY,disabled=True)
        st.checkbox("Include source references",value=True,disabled=True)
        st.button("Generate Export",disabled=True)
        st.caption("Export functionality will be available in the Phase 2 release.")


# ── Profile ────────────────────────────────────────────────────
def page_profile():
    uid = st.session_state.user_id
    u   = st.session_state.users[uid]
    st.markdown('<div class="page-header"><h2>👤 Profile & Settings</h2><p>Manage your personal details, security settings, and account preferences.</p></div>', unsafe_allow_html=True)
    t_acc, t_ch, t_priv, t_sub = st.tabs(["Account","Children & Family","Privacy Controls","Subscription (Phase 2)"])
    with t_acc:
        st.markdown('<div style="height:6px;"></div>', unsafe_allow_html=True)
        ca,ci=st.columns([1,3])
        with ca:
            st.markdown(f'<div style="width:72px;height:72px;border-radius:50%;background:linear-gradient(135deg,#7C3AED,#9D50DE);display:flex;align-items:center;justify-content:center;font-size:26px;font-weight:800;color:#fff;margin:8px auto;">{u["initials"]}</div>', unsafe_allow_html=True)
        with ci:
            st.markdown(f'<div style="margin-top:8px;"><div style="font-size:20px;font-weight:700;color:#1F1A2E;">{u["name"]}</div><div style="font-size:13px;color:#6B7280;">{u["email"]}</div><div style="margin-top:5px;">{bdg(u["role"],"b-purple")} {bdg(u["plan"]+" Plan","b-blue")}</div></div>', unsafe_allow_html=True)
        st.markdown("<hr/>", unsafe_allow_html=True)
        st.markdown('<div class="sec-label">Personal Details</div>', unsafe_allow_html=True)
        with st.form("pf"):
            pa,pb=st.columns(2)
            with pa:
                nm  = st.text_input("Full name",      value=u["name"])
                em  = st.text_input("Email address",  value=u["email"])
            with pb:
                ph  = st.text_input("Phone number",   value=u["phone"])
                st.text_input("Case ID", value=u["case_id"], disabled=True, help="Assigned automatically.")
            st.markdown("<hr/>", unsafe_allow_html=True)
            st.markdown('<div class="sec-label">Security</div>', unsafe_allow_html=True)
            pc,pd=st.columns(2)
            with pc: np1 = st.text_input("New password",      type="password", placeholder="Leave blank to keep current")
            with pd: np2 = st.text_input("Confirm password",  type="password", placeholder="Repeat new password")
            tfa = st.toggle("Enable Two-Factor Authentication (2FA)", value=u.get("twofa_enabled",False))
            if tfa: st.markdown('<div class="banner-info">🔐 2FA is enabled. You will be asked for a verification code on each login.</div>', unsafe_allow_html=True)
            sv = st.form_submit_button("Save Changes", type="primary")
            if sv:
                if np1 and np1!=np2: st.error("Passwords do not match.")
                elif np1 and len(np1)<8: st.error("Password must be at least 8 characters.")
                else:
                    st.session_state.users[uid].update({"name":nm,"email":em,"phone":ph,"twofa_enabled":tfa})
                    st.markdown('<div class="banner-success">✅ Profile updated successfully.</div>', unsafe_allow_html=True)
    with t_ch:
        st.markdown('<div style="height:6px;"></div>', unsafe_allow_html=True)
        st.markdown('<div class="sec-label">Children in Your Case</div>', unsafe_allow_html=True)
        for child in st.session_state.children:
            with st.expander(f"{'👧' if child['age']>6 else '👦'} {child['name']} · Age {child['age']} · {child['school']}"):
                cca,ccb=st.columns(2)
                with cca:
                    st.markdown(f"**Name:** {child['name']}")
                    st.markdown(f"**Date of Birth:** {fmt_dt(child['dob'])}")
                    st.markdown(f"**School:** {child['school']}")
                    st.markdown(f"**Year Group:** {child['year_group']}")
                with ccb:
                    st.markdown("**Medical Information:**")
                    st.info(child["medical"])
                    st.markdown(f"**Emergency Contact:** {child['emergency_contact']}")
                if child.get("notes"): st.markdown(f"**Notes:** {child['notes']}")
        st.markdown("<hr/>", unsafe_allow_html=True)
        st.markdown('<div class="sec-label">Add a Child</div>', unsafe_allow_html=True)
        with st.form("acf"):
            fa,fb=st.columns(2)
            with fa:
                cn  = st.text_input("Child's name *")
                cdb = st.date_input("Date of birth *", max_value=TODAY)
                csc = st.text_input("School / Nursery")
            with fb:
                cyg = st.text_input("Year group")
                cmd = st.text_area("Medical information", height=80, placeholder="Known conditions, allergies, medications…")
                cec = st.text_input("Emergency contact")
            addc = st.form_submit_button("Add Child", type="primary")
            if addc:
                if not cn.strip(): st.error("Please enter the child's name.")
                else:
                    age = TODAY.year-cdb.year-(1 if (TODAY.month,TODAY.day)<(cdb.month,cdb.day) else 0)
                    st.session_state.children.append({"id":f"c{len(st.session_state.children)+1}","name":cn.strip(),"dob":cdb.isoformat(),"age":age,"school":csc.strip(),"year_group":cyg.strip(),"medical":cmd.strip() or "None","emergency_contact":cec.strip(),"notes":""})
                    st.rerun()
    with t_priv:
        st.markdown('<div style="height:6px;"></div>', unsafe_allow_html=True)
        st.markdown('<div class="banner-info">ℹ️ Control which personal details are visible to the other co-parent. Your safety and privacy are the priority — all defaults favour privacy.</div>', unsafe_allow_html=True)
        with st.form("pvf"):
            av = st.toggle("Share my home address",  value=u.get("address_visible",False), help="Hidden by default.")
            pv = st.toggle("Share my phone number",  value=u.get("phone_visible",False))
            ev = st.toggle("Share my email address", value=u.get("email_visible",True))
            st.markdown("<hr/>", unsafe_allow_html=True)
            st.markdown('<div class="banner-warning">⚠️ If you are in a high-conflict situation, we recommend keeping personal contact details private.</div>', unsafe_allow_html=True)
            svp = st.form_submit_button("Save Privacy Settings", type="primary")
            if svp:
                st.session_state.users[uid].update({"address_visible":av,"phone_visible":pv,"email_visible":ev})
                st.markdown('<div class="banner-success">✅ Privacy settings updated.</div>', unsafe_allow_html=True)
    with t_sub:
        st.markdown('<div style="height:6px;"></div>', unsafe_allow_html=True)
        st.markdown('<div class="banner-phase2"><div style="font-size:18px;margin-bottom:8px;">💳 Subscription & Billing</div><div style="font-weight:700;color:#5B21B6;font-size:16px;">Coming in Phase 2</div><div style="color:#4B3A8A;font-size:13px;margin-top:8px;">Subscription management, billing history, and plan upgrades will be available in Phase 2.</div></div>', unsafe_allow_html=True)
        st.markdown('<div class="sec-label">Available Plans</div>', unsafe_allow_html=True)
        pc1,pc2,pc3=st.columns(3)
        plans=[("Free","£0/mo",["AI message filtering","Shared calendar","Message history","Up to 50 messages/month"],False),("Standard","£9.99/mo",["Everything in Free","Unlimited messages","Roster management","AI Buddy","Audit reports"],True),("Premium","£19.99/mo",["Everything in Standard","Document library","Export reports","Legal-grade audit trail","Priority support"],False)]
        for col,(pn,pr,feats,curr) in zip([pc1,pc2,pc3],plans):
            with col:
                brd="border:2px solid #7C3AED;" if curr else "border:1px solid #EDE9FE;"
                cl=bdg("Current Plan","b-purple") if curr else ""
                fh="".join(f'<div style="font-size:12px;margin:3px 0;color:#374151;">✓ {f}</div>' for f in feats)
                st.markdown(f'<div class="card" style="{brd}padding:20px;text-align:center;"><div style="font-size:16px;font-weight:700;color:#1F1A2E;">{pn}</div><div style="font-size:22px;font-weight:800;color:#7C3AED;margin:6px 0;">{pr}</div>{cl}<div style="margin-top:12px;text-align:left;">{fh}</div></div>', unsafe_allow_html=True)
                st.button(f"Select {pn}",key=f"sp_{pn}",disabled=True)
        st.caption("Subscription functionality will be available in Phase 2.")


# ── Case Setup ─────────────────────────────────────────────────
def page_case_setup():
    uid = st.session_state.user_id
    u   = cu()
    st.markdown('<div class="page-header"><h2>🔒 Case Setup & Pairing</h2><p>Manage your co-parenting case and the secure link between both parties.</p></div>', unsafe_allow_html=True)
    if st.button("← Back to Dashboard"): nav("dashboard")
    st.markdown('<div style="height:8px;"></div>', unsafe_allow_html=True)
    st.markdown('<div class="sec-label">Current Case</div>', unsafe_allow_html=True)
    other = ou()
    pa_name = u["name"] if u["role"]=="Parent A" else other["name"]
    pb_name = u["name"] if u["role"]=="Parent B" else other["name"]
    st.markdown(f"""
    <div class="card">
      <div style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:10px;">
        <div>
          <div style="font-size:16px;font-weight:700;color:#1F1A2E;">Case {u["case_id"]}</div>
          <div style="font-size:13px;color:#6B7280;margin-top:4px;">Active co-parenting case · Linked</div>
        </div>
        {bdg("Active","b-green")}
      </div>
      <hr style="margin:14px 0;border-color:#EDE9FE;"/>
      <div style="display:flex;gap:32px;flex-wrap:wrap;">
        <div><div style="font-size:11px;color:#7C3AED;font-weight:700;text-transform:uppercase;letter-spacing:.5px;">Parent A</div><div style="font-size:14px;font-weight:600;margin-top:3px;">{pa_name}</div></div>
        <div><div style="font-size:11px;color:#7C3AED;font-weight:700;text-transform:uppercase;letter-spacing:.5px;">Parent B</div><div style="font-size:14px;font-weight:600;margin-top:3px;">{pb_name}</div></div>
        <div><div style="font-size:11px;color:#7C3AED;font-weight:700;text-transform:uppercase;letter-spacing:.5px;">Children</div><div style="font-size:14px;font-weight:600;margin-top:3px;">{", ".join(c["name"] for c in st.session_state.children)}</div></div>
      </div>
    </div>
    """, unsafe_allow_html=True)
    st.markdown("<hr/>", unsafe_allow_html=True)
    st.markdown('<div class="sec-label">Invite Code</div>', unsafe_allow_html=True)
    st.markdown('<div class="banner-info">To invite the other co-parent, share the code or link below securely. Only share this with the intended person.</div>', unsafe_allow_html=True)
    cc1,cc2=st.columns(2)
    with cc1: st.text_input("Your invite code",value="FLT-2024-0471-XK9P",disabled=True); st.button("📋 Copy Code",key="cpc")
    with cc2: st.text_input("Share link",value="https://filtered.app/join?code=FLT-2024-0471-XK9P",disabled=True); st.button("📋 Copy Link",key="cpl")
    st.markdown("<hr/>", unsafe_allow_html=True)
    st.markdown('<div class="sec-label">Join an Existing Case</div>', unsafe_allow_html=True)
    with st.form("jf"):
        jc = st.text_input("Enter invite code", placeholder="e.g. FLT-2024-XXXX-XXXX")
        js = st.form_submit_button("Join Case", type="primary")
        if js:
            if jc.strip().upper()=="FLT-2024-0471-XK9P":
                st.markdown('<div class="banner-success">✅ Code verified. You are already linked to this case.</div>', unsafe_allow_html=True)
            elif jc.strip(): st.error("Invite code not recognised. Please check and try again.")
            else: st.error("Please enter an invite code.")

# ── Agreements ─────────────────────────────────────────────────
def page_agreements():
    st.markdown('<div class="page-header"><h2>📁 Agreements & Documents</h2><p>Upload and manage reference documents to guide AI communication suggestions.</p></div>', unsafe_allow_html=True)
    st.markdown('<div class="banner-phase2"><div style="font-size:18px;margin-bottom:6px;">📁 Document Library</div><div style="font-weight:700;color:#5B21B6;font-size:16px;">Phase 2 Feature</div><div style="color:#4B3A8A;font-size:13px;margin-top:8px;">In Phase 2, you will be able to upload parenting plans, court orders, mediation outcomes, and financial agreements. Once both parties approve a document, the AI filter will reference it when assisting with message composition.</div></div>', unsafe_allow_html=True)
    st.markdown('<div class="sec-label">Document Library (Demo)</div>', unsafe_allow_html=True)
    for doc in st.session_state.documents:
        sc="b-green" if doc["status"]=="Approved" else "b-amber"
        pending_note=""
        if doc["status"]=="Pending Approval":
            others=[u for u in ["alex","sam"] if u not in doc["approved_by"]]
            if others: pending_note=f'<div class="banner-info" style="margin-top:8px;font-size:12px;">Awaiting approval from {uname(others[0])}.</div>'
        st.markdown(f'<div class="card" style="padding:14px 18px;margin-bottom:8px;"><div style="display:flex;align-items:center;justify-content:space-between;flex-wrap:wrap;gap:8px;"><div><div style="font-size:14px;font-weight:600;color:#1F1A2E;">📄 {doc["title"]}</div><div style="font-size:11px;color:#9CA3AF;margin-top:3px;">{doc["type"]} · Uploaded {fmt_dt(doc["uploaded"])} by {uname(doc["uploaded_by"])}</div></div>{bdg(doc["status"],sc)}</div>{pending_note}</div>', unsafe_allow_html=True)
    st.markdown("<hr/>", unsafe_allow_html=True)
    st.markdown('<div class="sec-label">Upload Document (Phase 2)</div>', unsafe_allow_html=True)
    st.file_uploader("Select file (PDF, DOCX)",type=["pdf","docx"],disabled=True,help="Document upload available in Phase 2.")
    st.selectbox("Document type",["Parenting Agreement","Court Order","Mediation Outcome","Financial Agreement","Other"],disabled=True)
    st.button("Upload Document",disabled=True)
    st.caption("Document upload and mutual approval workflow will be available in Phase 2.")

# ── Main Router ────────────────────────────────────────────────
def main():
    if not st.session_state.logged_in:
        page_login()
        return
    sidebar()
    routes = {
        "dashboard":      page_dashboard,
        "messages":       page_messages,
        "compose":        page_compose,
        "message_detail": page_message_detail,
        "roster":         page_roster,
        "roster_create":  page_roster_create,
        "roster_detail":  page_roster_detail,
        "calendar":       page_calendar,
        "ai_buddy":       page_ai_buddy,
        "reports":        page_reports,
        "profile":        page_profile,
        "case_setup":     page_case_setup,
        "agreements":     page_agreements,
    }
    fn = routes.get(st.session_state.page)
    if fn: fn()
    else: page_dashboard()

main()
