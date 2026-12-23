# Maker acceptance gate — بوابة قبول الصانعات

أي صانعة ريلز (MoneyPrinterTurbo/OpenMontage/reel-studio/غيرها) لا تضمن الفيروسية؛ ناتجها يُقبل فقط بقياس: عمودي، تغيّر بصري بالهوك 0-2ث، لا منطقة موت >3.5ث، كثافة تغيّر معنى، لا تجميد، لا صمت >0.22ث، ‏-14 LUFS. بروكسي فقط — الاحتفاظ الحقيقي يحسم.

```bash
python3 templates/viral-reels-makers/maker_gate.py reel.mp4          # إنتاج: مدة ≥25ث
python3 templates/viral-reels-makers/maker_gate.py proxy.mp4 --proxy # عينة محاكاة
```
خروج 0=PASS، ‏1=REJECT مع الإصلاحات. يعتمد scripts/reels_critique.py (ffmpeg+stdlib، مجاني محلي).
