# مكتبة mefikit للغة APL

مكتبة mefikit للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `mefikit`.

## التثبيت

```
عمار مكتبة تحميل mefikit
```

أو من داخل مشروعك:

```apl
استورد mefikit
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `mefikit`، فلازم تكون متسطبة:

```
pip install mefikit
```

## الكلمات اللي بتضيفها

**34 عنصراً عربياً** (الدوال: 27، الثوابت: 7).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ميفيكيت_بيانات_كميش_3` | `mefikit.data.cmesh3` | دالة |
| `ميفيكيت_بيانات_وميش_2` | `mefikit.data.umesh2` | دالة |
| `ميفيكيت_بيانات_وميش_3` | `mefikit.data.umesh3` | دالة |
| `ميفيكيت_كونفورمانك_تشيكس` | `mefikit.ConformanceChecks` | دالة |
| `ميفيكيت_مبي_ديستريبوتيد` | `mefikit.mpi.distributed` | دالة |
| `ميفيكيت_مبي_ديستريبوتيد_كونسيرفاتيف_P_0` | `mefikit.mpi.DistributedConservativeP0` | دالة |
| `ميفيكيت_مبي_ديستريبوتيد_كونسيرفاتيف_P_0_ابلي_حدّث` | `mefikit.mpi.DistributedConservativeP0.apply_update` | دالة |
| `ميفيكيت_مبي_ديستريبوتيد_كونسيرفاتيف_P_0_يفال` | `mefikit.mpi.DistributedConservativeP0.eval` | دالة |
| `ميفيكيت_ميفيبي_اجريجات` | `mefikit.mefipy.aggregate` | دالة |
| `ميفيكيت_ميفيبي_بويلد_كميش` | `mefikit.mefipy.build_cmesh` | دالة |
| `ميفيكيت_ميفيبي_ستيتش` | `mefikit.mefipy.stitch` | دالة |
| `ميفيكيت_ميفيبي_كونفورميز` | `mefikit.mefipy.conformize` | دالة |
| `ميفيكيت_ميفيبي_كونكات` | `mefikit.mefipy.concat` | دالة |
| `ميفيكيت_ميفيبي_ميد_ستيب_معلومات` | `mefikit.mefipy.MedStepInfo` | دالة |
| `ميفيكيت_ميفيبي_ميد_فيلد_معلومات` | `mefikit.mefipy.MedFieldInfo` | دالة |
| `ميفيكيت_ميفيبي_ميد_ملف` | `mefikit.mefipy.MedFile` | دالة |
| `ميفيكيت_ميفيبي_ميد_ملف_اقرأ` | `mefikit.mefipy.MedFile.read` | دالة |
| `ميفيكيت_ميفيبي_ميد_ملف_اقرأ_ميش` | `mefikit.mefipy.MedFile.read_mesh` | دالة |
| `ميفيكيت_ميفيبي_ميد_ملف_اكتب` | `mefikit.mefipy.MedFile.write` | دالة |
| `ميفيكيت_ميفيبي_ميد_ملف_ستروكتور` | `mefikit.mefipy.MedFileStructure` | دالة |
| `ميفيكيت_ميفيبي_ميد_ملف_عناصر` | `mefikit.mefipy.MedFile.items` | دالة |
| `ميفيكيت_ميفيبي_ميد_ملف_قيم` | `mefikit.mefipy.MedFile.values` | دالة |
| `ميفيكيت_ميفيبي_ميد_ملف_مفاتيح` | `mefikit.mefipy.MedFile.keys` | دالة |
| `ميفيكيت_ميفيبي_ميد_ملف_ينسبيكت` | `mefikit.mefipy.MedFile.inspect` | دالة |
| `ميفيكيت_ميفيبي_ميد_ميش_معلومات` | `mefikit.mefipy.MedMeshInfo` | دالة |
| `ميفيكيت_ميفيبي_هل_كونفورم` | `mefikit.mefipy.is_conform` | دالة |
| `ميفيكيت_يملك` | `mefikit.has` | دالة |
| `ميفيكيت_كونفورمانك_تشيكس_FACE_وفيرلاب` | `mefikit.ConformanceChecks.FACE_OVERLAP` | ثابت |
| `ميفيكيت_كونفورمانك_تشيكس_FAST` | `mefikit.ConformanceChecks.FAST` | ثابت |
| `ميفيكيت_كونفورمانك_تشيكس_FULL` | `mefikit.ConformanceChecks.FULL` | ثابت |
| `ميفيكيت_كونفورمانك_تشيكس_NONE` | `mefikit.ConformanceChecks.NONE` | ثابت |
| `ميفيكيت_كونفورمانك_تشيكس_بوتيرفلي` | `mefikit.ConformanceChecks.BUTTERFLY` | ثابت |
| `ميفيكيت_كونفورمانك_تشيكس_توبولوجي` | `mefikit.ConformanceChecks.TOPOLOGY` | ثابت |
| `ميفيكيت_كونفورمانك_تشيكس_ينتيرسيكتيونس` | `mefikit.ConformanceChecks.INTERSECTIONS` | ثابت |
