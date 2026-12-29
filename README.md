# ציצי

מעקב הנקה ושאיבה פשוט לאייפון, כאפליקציית רשת: שני כפתורים גדולים, ותמיד רואים מאיזה צד להניק. מד חלב ברקע הכפתורים מראה כמה זמן כל שד הניק ושאב ב-24 השעות האחרונות.

**אנדרואיד:** גרסה נפרדת בכתובת https://kashiamit.github.io/tsitsi/android/ — פותחים ב-Chrome ובוחרים "התקנת אפליקציה". נבנית מ-index.html בעזרת `python3 tools/build_android.py`, כך שגרסת האייפון לא משתנה.

**התקנה באייפון:** פותחים את https://kashiamit.github.io/tsitsi/ ב-Safari → שיתוף → **הוסף למסך הבית**.

## Siri (עברית ואנגלית)

יוצרים באפליקציית **קיצורים** קיצור לכל פעולה, עם הפעולה "פתח כתובות URL". שם הקיצור הוא מה שאומרים ל-Siri.

| שם הקיצור | English name | כתובת |
|---|---|---|
| ציצי ימין | Tsitsi right | `https://kashiamit.github.io/tsitsi/?a=right` |
| ציצי שמאל | Tsitsi left | `https://kashiamit.github.io/tsitsi/?a=left` |
| ציצי החלפתי צד | Tsitsi switch | `https://kashiamit.github.io/tsitsi/?a=switch` |
| ציצי סיימתי | Tsitsi done | `https://kashiamit.github.io/tsitsi/?a=stop` |
| ציצי איזה צד | Tsitsi which side | `https://kashiamit.github.io/tsitsi/?a=which` |
| ציצי הנקה אחרונה | Tsitsi last feeding | `https://kashiamit.github.io/tsitsi/?a=last` |
| ציצי שאיבה ימין | Tsitsi pump right | `https://kashiamit.github.io/tsitsi/?a=pump-right` |
| ציצי שאיבה שמאל | Tsitsi pump left | `https://kashiamit.github.io/tsitsi/?a=pump-left` |
| ציצי שאיבה כפולה | Tsitsi pump both | `https://kashiamit.github.io/tsitsi/?a=pump-both` |

בקיצורים באנגלית מוסיפים לכתובת `&lang=en`, והתשובה תהיה באנגלית.

**חשוב:** הקיצורים פותחים את הכתובת ב-Safari. באייפון, אפליקציה שנוספה למסך הבית שומרת את הנתונים בנפרד מ-Safari. כדי שהנתונים יהיו משותפים, כשמוסיפים למסך הבית מכבים את **"פתח כאפליקציית רשת"** (אם האפשרות מופיעה), או משתמשים בציצי מתוך Safari.

הכול בקובץ אחד, `index.html`, בלי שלב בנייה. הנתונים נשמרים רק בטלפון.
