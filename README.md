# LUMİLAGROS 2.0 — sınaq versiyası

Orijinal oyun (`aliturkqan-dotcom/Lumilagros`) **dəyişdirilməyib**. Bu qovluq ayrıca, tam işlək 2.0 versiyasıdır.

## Necə yayımlamaq olar (GitHub Pages)
1. GitHub-da yeni repo yaradın, məsələn `Lumilagros-2`.
2. Bu qovluğun bütün fayllarını repoya yükləyin (qovluq strukturu saxlanmalıdır).
3. Settings → Pages → Branch: `main`, `/ (root)` → Save.
4. Linklər:
   - Oyun: https://aliturkqan-dotcom.github.io/Lumilagros-2/
   - Müəllim: https://aliturkqan-dotcom.github.io/Lumilagros-2/#muellim (PIN soruşulur)
   - Proyektor: https://aliturkqan-dotcom.github.io/Lumilagros-2/ekran.html

## Sınaq və əsl yarış
`js/config.js` faylında `REJIM`:
- `"sinaq"` (indiki) — otaqlar `sinaq-8a`, `sinaq-8b`, `sinaq-8c`. Əsas yarışa (`8a`, `8b`, `8c`) və 1.0 oyunçularına qarışmır. Ekranda "Sınaq rejimi" nişanı görünür.
- `"yaris"` — əsl yarış otaqları. Yarış günü yalnız bu sətri dəyişin.

## Təhlükəsizlik
- Müəllim PIN-i kodda açıq yazılmır, yalnız SHA-256 izi saxlanılır. PIN-i README-yə və ya repoya yazmayın. Dəyişmək üçün yeni iz hesablayıb `TEACHER_HASH`-a qoyun.
- Riyazi cavablar sabit cavab açarı deyil — hər sual təsadüfi ədədlərlə yaradılır.
- Sınaq qarmaqları (`?test`, `?db=`) yalnız lokal kompüterdə işləyir; saytda bağlıdır.
- Göndərilən xal tapılan hissələrdən çoxdursa, ekranda və cədvəldə avtomatik azaldılır, müəllim panelində "şübhəli xal" yazılır.
- Firebase bazası açıqdır (orijinal versiyada da belədir): giriş/hesab olmadığı üçün baza kimin müəllim olduğunu yoxlaya bilmir. `database.rules.json` — tövsiyə olunan qaydalar (məlumat formatı və xal həddi yoxlanır). Firebase konsolunda mövcud qaydalarla müqayisə edib tətbiq edin; tam qoruma üçün Firebase Authentication lazımdır.

## Nə qorunub
- Bütün riyazi suallar, generatorlar, cavablar, ipucuları, xal sistemi (10 / 8 / 6).
- 5 mərhələ, qüllədə final (03:40 + √2500 dəq = 04:30), birgə final, balkon, işıq siqnalı.
- Müəllim paneli: şagird cədvəli, "ilişib qalanlar" (⚠), birgə final, finalı tamamla, hamı salam versin, şagirdi/hamını otaqdan çıxar.
- Çoxoyunçulu rejim: eyni Firebase bazası və eyni protokol (`/rooms/<sinif-kodu>`). 1.0 və 2.0 oyunçuları eyni otaqda bir-birini görür.
- Yarış cədvəli və qüllə pəncərələrində final edənlərin adları.
- Komanda lövhəsi (`bugs.html`) orijinaldakı kimi.

## Nə yenidir
- Three.js r170 (layihənin içində, CDN-siz — məktəb şəbəkəsində də işləyir), ACES tonlama, bloom, dinamik kölgələr.
- Başdakı fənər real SpotLight-dır: yeri, ağacları, qülləni həqiqətən işıqlandırır; tapılan hissə sayı artdıqca güclənir.
- Posterdəki 4 personaj: Kəşfiyyatçı, Xəritəçi, Kristal ovçusu, Mexanik — yeriş, qaçış (Shift / joystikin tam meyli), tullanma, əl yelləmə, düşünmə pozası, göz qırpma.
- Relyefli dünya, dağlar, akveduk xarabalıqları, uçan adalar və şəlalələr, ametist kristallar, Roma rəqəmli saat meydanı, Zaman Darvazası, hər mərhələdə qayıdış portalı.
- Kinematik giriş (orijinal hekayə mətni) və final səhnəsi (saat işə düşür, qüllədən işıq sütunu, səma şəfəqə dönür).
- Sintez olunan səslər: reverb, FM zənglər, addım səsləri, portal, buz, dişli çarx, generativ musiqi, gecə meşəsi ambiyansı.
- Proyektor ekranı `ekran.html`: 8A/8B/8C xalları, kristal irəliləyiş göstəricisi, ən yaxşı oyunçular, canlı hadisələr, QR kod.
- Azərbaycan hərfləri (ə, İ, ş, ğ) tam dəstəklənən şriftlər (orijinal Fredoka bu hərfləri göstərmirdi).
- Qrafika səviyyəsi: Yüksək / Orta / Aşağı (Pauza menyusunda). Telefonlar avtomatik Orta/Aşağı seçir, zəif cihazda bloom özü sönür.

## Qəhrəmanlar
ZƏKA (mavi işıq, düşüncənin gücü), İNAM (bənövşəyi, iradənin gücü), İŞIQ (firuzəyi, biliyin gücü), UĞUR (qızılı, əzmin gücü).
Şüarlar: «Virtual dünya — gerçək yarış» və «Zəka ilə düşün, inamla irəlilə, biliklə işıqlan, uğura çat!»

## Milli motivlər
Zaman Darvazası və portallarda xalça haşiyəsi, darvazada səkkizguşəli ulduz medalyonları, Möminə Xatun türbəsindən ilhamlanan səkkizüzlü türbə (girih taxçalar, firuzəyi günbəz), qüllədə xalça lentləri, yollarda parlayan səkkizguşəli ulduzlar, kristalların ətrafında buta motivləri, mərhələlərdə ulduz və medalyonlar, Kristal bağında Xarıbülbül vadisi, finalda Azərbaycan bayrağı və «Azərbaycan şagirdlərinin yaradıcılığından doğan virtual dünya» ifadəsi.

## GLB modellər
Hazırkı personajlar prosedur modeldir (fayl yükləmir, telefonda yüngüldür). Peşəkar rəssam modeli (Mixamo, Blender və s.) əlavə etmək üçün
`index.html`-də `game.js`-dən əvvəl yazın:
`js/config.js` faylında `GLB_MODELS` siyahısını doldurun, məsələn `zeka: "assets/models/zeka.glb"`.
Açarlar: `zeka`, `inam`, `isiq`, `ugur`. Animasiya adlarında `idle`, `walk`, `run`, `jump`, `wave` sözləri olmalıdır. Fənər modelin `Head` sümüyünə bağlanır.

## Sınaq
`node dev/mockdb.mjs` → `http://localhost:8787/index.html?db=http://localhost:8787` (saxta Firebase). `dev/t_*.py` — Playwright testləri.
