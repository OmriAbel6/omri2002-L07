# הערות מעבדה

## 1. שינויי שמות והשמטות בבניית nobel.xlsx

### שינויי שמות בגיליון ByCountry (כל השנים)

| השם המקורי בוויקיפדיה | השם בקובץ | מספר חתני הפרס המושפעים |
|---|---|---|
| Russia/ USSR | Russia | 30 |
| Czechia | Czech Republic | 6 |
| East Timor | Timor-Leste | 2 |

### שינויי שמות בגיליון Laureates (משנת 2000 ועד היום)

| השם המקורי בוויקיפדיה | השם בקובץ | מספר חתני הפרס המושפעים |
|---|---|---|
| Russia and Soviet Union | Russia | 9 |
| Czechia | Czech Republic | 1 |
| East Timor | Timor-Leste | 0 |
| China, People's Republic of | China | 3 |
| China, Republic of | China | 3 |
| Congo, Democratic Republic | Democratic Republic of the Congo | 1 |
| Myanmar (Burma) | Myanmar | 0 |

Tu Youyou מופיע/ה בשתי הרשימות של סין ונספר/ת פעם אחת, ולכן יש בקובץ 5 שורות של China ולא 6.

### השמטות מגיליון ByCountry

המדינות האלה אינן מופיעות בגיליון Info של countries.xlsx.

| השם המקורי בוויקיפדיה | השם בקובץ | מספר חתני הפרס המושפעים |
|---|---|---|
| Hong Kong | הושמט | 1 |
| Tibet | הושמט | 1 |
| Yugoslavia | הושמט | 1 |

Taiwan נשאר בגיליון, אבל תא המספר שלו ריק, כי בוויקיפדיה מופיע טווח ("1–6") ולא מספר אחד.

### 7 הארגונים

הארגונים מופיעים בגיליון Laureates, שורה אחת לכל ארגון, ותא המדינה שלהם ריק, כי ברשימות לפי מדינה בוויקיפדיה לא מצוינת להם מדינה.

| השם המקורי בוויקיפדיה | השם בקובץ | שנה | מספר חתני הפרס המושפעים |
|---|---|---|---|
| United Nations | United Nations | 2001 | 1 |
| International Atomic Energy Agency | International Atomic Energy Agency | 2005 | 1 |
| Grameen Bank | Grameen Bank | 2006 | 1 |
| Intergovernmental Panel on Climate Change | Intergovernmental Panel on Climate Change | 2007 | 1 |
| European Union | European Union | 2012 | 1 |
| International Campaign to Abolish Nuclear Weapons | International Campaign to Abolish Nuclear Weapons | 2017 | 1 |
| World Food Programme | World Food Programme | 2020 | 1 |

## 2. טבלאות Excel בשני הקבצים

מספר השורות אינו כולל את שורת הכותרת.

### nobel.xlsx

| שם הטבלה | גיליון | טווח תאים | מספר שורות |
|---|---|---|---|
| tblByCountry | ByCountry | A1:B81 | 80 |
| tblLaureates | Laureates | A1:D420 | 419 |
| tblByCategory | ByCategory | A1:B7 | 6 |
| tblSources | Sources | A1:C5 | 4 |

### ‎../kg-a/countries.xlsx

| שם הטבלה | גיליון | טווח תאים | מספר שורות |
|---|---|---|---|
| tblPopulation | Population | A1:C240 | 239 |
| tblArea | Area | A1:B276 | 275 |
| tblInfo | Info | A1:C255 | 254 |
| tblSources | Sources | A1:C4 | 3 |

## 3. נתונים לבדיקה מול ויקיפדיה

| נתון | ערך בקובץ | קובץ וגיליון | בדיקה |
|---|---|---|---|
| אוכלוסיית ישראל | 10,310,300 (נכון ל־31 Oct 2026) | countries.xlsx, גיליון Population | בוויקיפדיה: ___ |
| שטח צרפת בקמ"ר | 643,801 | countries.xlsx, גיליון Area | בוויקיפדיה: ___ |
| מספר חתני פרס נובל של שוודיה | 34 | nobel.xlsx, גיליון ByCountry | בוויקיפדיה: ___ |

## החלטות מחקריות

### Renamings

**ByCountry (all years)**

| Original Wikipedia name | Name in file | Laureates affected |
|---|---|---|
| Russia/ USSR | Russia | 30 |
| Czechia | Czech Republic | 6 |
| East Timor | Timor-Leste | 2 |

**Laureates (2000 to today)**

| Original Wikipedia name | Name in file | Laureates affected |
|---|---|---|
| Russia and Soviet Union | Russia | 9 |
| Czechia | Czech Republic | 1 |
| East Timor | Timor-Leste | 0 |
| China, People's Republic of | China | 3 |
| China, Republic of | China | 3 |
| Congo, Democratic Republic | Democratic Republic of the Congo | 1 |
| Myanmar (Burma) | Myanmar | 0 |

The two China entries share Tu Youyou, so China has 5 rows, not 6.

### Exclusions

| Original Wikipedia name | Name in file | Laureates affected |
|---|---|---|
| Hong Kong | excluded from ByCountry (not in Info) | 1 |
| Tibet | excluded from ByCountry (not in Info) | 1 |
| Yugoslavia | excluded from ByCountry (not in Info) | 1 |

Taiwan is kept in ByCountry, but its count is blank because Wikipedia gives a range, "1–6".

### The 7 organisations

These are in the Laureates sheet with a blank country, because Wikipedia's country lists give none:

| Organisation | Year |
|---|---|
| United Nations | 2001 |
| International Atomic Energy Agency | 2005 |
| Grameen Bank | 2006 |
| Intergovernmental Panel on Climate Change | 2007 |
| European Union | 2012 |
| International Campaign to Abolish Nuclear Weapons | 2017 |
| World Food Programme | 2020 |

I didn't change any files.

## ערכים מקובצי ה-xlsx

| נתון | ערך | קובץ וגיליון |
|---|---|---|
| אוכלוסיית ישראל | 10,310,300 | countries.xlsx, גיליון Population |
| שטח צרפת בקמ"ר | 643,801 | countries.xlsx, גיליון Area |
| מספר חתני פרס נובל של שוודיה | 34 | nobel.xlsx, גיליון ByCountry |

## אימות ידני מול ויקיפדיה (11.12.2026)

| נתון | בקובץ | בוויקיפדיה | תואם |
|---|---|---|---|
| אוכלוסיית ישראל | 10,310,300 | 10,310,300 | כן |
| שטח צרפת בקמ"ר | 643,801 | 643,801 | כן |
| מספר חתני פרס נובל של שוודיה | 34 | 34 | כן |

## בנייה מחדש של גרף A

**הבנייה הראשונה (kg-a, 11.12.2026):**

| מדד | ערך |
|---|---|
| צמתים | 52 |
| קשתות | 85 |
| קהילות | 9 |
| צמתי מדינות | 4 מתוך 239 (הודו, סין, רוסיה, הוותיקן) |
| אוכלוסיות שנשמרו בגרף | אף אחת |

**הסיבה לבנייה מחדש:** בבנייה הראשונה ביקשתי מסוכן החילוץ הסמנטי לא ליצור צומת לכל שורה (בערך 15–40 צמתים בסך הכול). לכן אין בגרף צומת לישראל, ואף ערך אוכלוסייה, שטח, יבשת או בירה לא נשמר. הגרף תיאר את מבנה הקובץ ולא את הנתונים. הבנייה החדשה יוצרת צומת לכל 239 שורות גיליון Population, עם אוכלוסייה (ותאריכה), שטח, יבשת ובירה כתכונות וכקשתות, באמצעות חילוץ סמנטי של graphify ולא סקריפט מותאם, כדי שעלות הבנייה תהיה ברת השוואה.

**תוצאות הבנייה מחדש (kg-a, 11.12.2026):**

| מדד | בנייה ראשונה | בנייה מחדש |
|---|---|---|
| צמתים | 52 | 511 |
| קשתות | 85 | 767 (761 EXTRACTED, 6 INFERRED) |
| קהילות | 9 | 191 (9 אשכולות אמיתיים, השאר זוגות מדינה + בירה) |
| צמתי מדינות | 4 מתוך 239 | 239 מתוך 239 |
| אוכלוסיות שנשמרו בגרף | אף אחת | כל 239 (עם תאריך) |
| עלות בנייה (טוקנים) | 57,893 | 401,349 |

סך העלות ב-`cost.json`: 459,242 טוקנים. העלות היא סך הטוקנים של סוכני החילוץ (סוכן אחד בבנייה הראשונה, ארבעה בבנייה מחדש: 103,012 + 100,205 + 98,958 + 99,174), ללא פיצול בין קלט לפלט, ולכן נרשמה כולה כקלט. בבנייה הראשונה נרשם בטעות 0, ותוקן ל-57,893 בדיעבד (יש הערה בקובץ).

**צומת ישראל:** מזהה `graphify_out_converted_countries_22812207_country_israel`

| תכונה | ערך | שורה בקובץ |
|---|---|---|
| population | 10310300 | 97 |
| population_date | 31 Oct 2026 | 97 |
| area_km2 | 21937 | 414 |
| continent | Asia | 631 |
| capital | Jerusalem | 631 |

שלוש קשתות, כולן EXTRACTED בביטחון 1.0: `has_capital` ל-Jerusalem (שורה 631), `located_in_continent` ל-Asia (שורה 631), `listed_in` לגיליון Population (שורה 97).

**ערכים ריקים (לא הומצאו ולא מולאו):** להונג קונג, מקאו ו-Saint Helena, Ascension and Tristan da Cunha אין שורה בגיליון Info, ולכן יבשת ובירה ריקות. בגיליון Info של Tokelau תא הבירה ריק. בסך הכול 3 יבשות ריקות ו-4 בירות ריקות. לכל המדינות יש שטח. השוואה של כל 239 המדינות מול הגיליון נתנה 0 אי-התאמות.

**בעיית הדה-דופליקציה (ג'יבוטי ולוקסמבורג):** במיזוג הראשון נוצרו רק 237 צמתי מדינות. הדה-דופליקציה של graphify מיזגה לפי תווית, ולג'יבוטי ולוקסמבורג יש אותו שם כמו הבירה שלהן. צומת המדינה נבלע בצומת הבירה ואיבד את התכונות שלו. התיקון: בנייה מחדש עם האפשרות `dedup=False` של graphify, ששומרת צמתים עם מזהים שונים בנפרד. לא נכתב סקריפט מותאם. אחרי התיקון יש 239 צמתי מדינות, ו-7 צמתים נוספים בסך הכול (504 ← 511).

**הערות:** ההיפר-קשת היחידה של הבנייה הראשונה (שלושת הגיליונות המחוברים לפי Country) לא קיימת בבנייה החדשה, כי לא ביקשתי היפר-קשתות. גיבוי של `graph.json` הראשון נשמר בתיקיית ה-scratchpad של הסשן.
