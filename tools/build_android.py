#!/usr/bin/env python3
"""בונה את גרסת האנדרואיד (android/index.html) מתוך index.html של האייפון.
גרסת האייפון לא משתנה. מריצים מתיקיית המאגר: python3 tools/build_android.py"""
import re, pathlib

root = pathlib.Path(__file__).resolve().parent.parent
s = (root / 'index.html').read_text(encoding='utf-8')
ver = re.search(r'גרסה ([\d.]+)', s).group(1)


def rep(a, b, count=1):
    global s
    if a not in s:
        raise SystemExit('missing: ' + a[:70])
    s = s.replace(a, b, count)


# --- התקנה כאפליקציה: manifest, אייקונים, service worker ---
rep('<link rel="apple-touch-icon" href="icon.png">\n<link rel="icon" href="icon.png">',
    '<link rel="manifest" href="manifest.webmanifest">\n<link rel="icon" href="icon-192.png">\n<link rel="apple-touch-icon" href="icon-192.png">')

# --- אין צורך במתגי הרטט של האייפון: באנדרואיד navigator.vibrate עובד ישירות ---
s = s.replace('<input type="checkbox" switch class="hap" tabindex="-1" aria-hidden="true">', '')
rep('"רגיל" לא נשמע כשהטלפון במצב שקט. "גם במצב שקט" נשמע תמיד. באייפון אין דרך לרטוט מאתר, ולכן יש צליל במקום.</p>',
    '"רגיל" ו"גם במצב שקט" עובדים אותו דבר באנדרואיד.</p>\n    <h3>רטט</h3>\n    <div class="seg" id="setHaptic"><button data-v="on">מופעל</button><button data-v="off">כבוי</button></div>\n    <p class="note">רטט כפול כשמתחילים הנקה או שאיבה, ורטט קצר בהחלפת צד ובעצירה.</p>')

# --- תזכורות: התראות של אנדרואיד במקום היומן של האייפון ---
rep('<button class="primary" id="prCal">הוספה ליומן של האייפון</button>',
    '<button class="primary" id="prNotif">הפעלת התראות</button>')
rep('''      <p class="note">ההתראות מגיעות מהיומן של האייפון, גם כשציצי סגורה. האייפון ישאל אם להוסיף אותן, ורק אחרי אישור הן יקפצו.
      כשציצי פתוחה מופיע גם חלון "זמן לשאוב", אלא אם שאבת בשעה האחרונה.
      כדי לשנות את השעות: מוחקים ביומן את האירוע "ציצי · זמן לשאוב" (בוחרים "מחק את כל האירועים העתידיים") ומוסיפים שוב.</p>''',
    '''      <p class="note" id="prNotifState"></p>
      <p class="note">אחרי אישור, ציצי שולחת התראה של הטלפון בזמן התזכורת, עם רטט. ההתראה מגיעה כשציצי פתוחה או רצה ברקע.
      אם סוגרים את ציצי לגמרי (מחליקים אותה מרשימת האפליקציות הפתוחות), התזכורת תקפוץ בפעם הבאה שפותחים אותה.
      כשציצי פתוחה מופיע גם חלון "זמן לשאוב", אלא אם שאבת בשעה האחרונה.</p>''')
start = s.index("$('prCal').onclick=")
end = s.index('\n', s.index("setTimeout(function(){URL.revokeObjectURL(a.href);a.remove()},4000)};"))
s = s[:start] + r"""function notifState(){var el=$('prNotifState');if(!el)return;
  if(!('Notification' in window)){el.textContent='הדפדפן הזה לא תומך בהתראות.';$('prNotif').disabled=true;return}
  var p=Notification.permission;
  el.textContent=p==='granted'?'✓ התראות מאושרות':p==='denied'?'ההתראות חסומות. אפשר לאשר אותן בהגדרות הטלפון: אפליקציות › ציצי (או Chrome) › התראות.':'עוד לא אושרו התראות.';
  $('prNotif').textContent=p==='granted'?'שליחת התראת ניסיון':'הפעלת התראות'}
function notify(title,body){if(!('Notification' in window)||Notification.permission!=='granted')return;
  var o={body:body,icon:'icon-192.png',badge:'icon-192.png',tag:'tsitsi-pump',renotify:true,vibrate:[200,100,200],lang:'he',dir:'rtl',data:{url:'./'}};
  if(navigator.serviceWorker&&navigator.serviceWorker.ready)navigator.serviceWorker.ready.then(function(r){r.showNotification(title,o)}).catch(function(){try{new Notification(title,o)}catch(e){}});
  else try{new Notification(title,o)}catch(e){}}
$('prNotif').onclick=function(){if(!('Notification' in window))return;
  if(Notification.permission==='granted'){notify('ציצי · זמן לשאוב','זו התראת ניסיון. כך ייראו התזכורות.');return}
  Notification.requestPermission().then(function(){notifState()})};""" + s[end:]
rep("    sound('remind');$('prAlert').hidden=false})}",
    "    sound('remind');$('prAlert').hidden=false;notify('ציצי · זמן לשאוב','תזכורת של '+t+(lp?' · שאיבה אחרונה '+ago(lp):''))})}")
rep("prSettingsRender();segPick('setHaptic',settings.haptic);", "prSettingsRender();segPick('setHaptic',settings.haptic);notifState();")

# --- פקודות קוליות: Google במקום Siri ---
rep('''    <h3>פקודות Siri</h3>
    <ol class="steps">
      <li>באפליקציית <b>קיצורים</b> לוחצים <b>+</b>.</li>
      <li>מוסיפים את הפעולה <b>פתח כתובות URL</b> ומדביקים את הכתובת (כפתור "העתקה" כאן).</li>
      <li>קוראים לקיצור בשם הפקודה, בדיוק כמו ברשימה.</li>
      <li>אומרים: "היי Siri" ואת שם הפקודה.</li>
    </ol>
    <p class="muted" style="font-size:13px">בטלפון שבו Siri באנגלית משתמשים בשמות באנגלית, והתשובה באנגלית. כדי שהנתונים יהיו משותפים, כשמוסיפים את ציצי למסך הבית מכבים את "פתח כאפליקציית רשת" אם האפשרות מופיעה.</p>''',
    '''    <h3>קיצורי דרך ופקודות קוליות</h3>
    <p class="note">לחיצה ארוכה על האייקון של ציצי פותחת קיצורים: הנקה מימין, הנקה משמאל, איזה צד ושאיבה משני הצדדים. אפשר לגרור קיצור למסך הבית ולקבל כפתור משלו.</p>
    <ol class="steps">
      <li>לפקודה קולית: באפליקציית <b>Google Home</b> פותחים <b>אוטומציות</b> › <b>הוספה</b> › <b>אישי</b>.</li>
      <li>מוסיפים התחלה מסוג <b>כשאני אומר/ת לעוזר</b> וכותבים את הפקודה, למשל "ציצי ימין".</li>
      <li>מוסיפים פעולה מסוג פקודה מותאמת אישית: "פתח" ואחריו הכתובת (כפתור "העתקה" כאן).</li>
    </ol>
    <p class="note">הפקודות הקוליות תלויות בעוזר הקולי שבטלפון ובשפה שלו, ולא בכל טלפון זה יעבוד. קיצורי הדרך של האייקון עובדים תמיד.</p>''')

# --- ספירת שימוש בנפרד לאנדרואיד ---
rep("var PLAT='ios';", "var PLAT='android';")

# --- רישום ה-service worker וסימון הגרסה ---
rep('/* ---------- הפעלה ---------- */',
    "/* ---------- הפעלה ---------- */\nif('serviceWorker' in navigator)navigator.serviceWorker.register('sw.js').catch(function(){});")
s = s.replace('גרסה ' + ver, 'גרסה ' + ver + ' · אנדרואיד')

(root / 'android').mkdir(exist_ok=True)
(root / 'android' / 'index.html').write_text(s, encoding='utf-8')
print('android/index.html built from version', ver)
