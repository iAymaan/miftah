# مِفتاح · Miftah

[العربية](#العربية) · [English](#english) · [صفحة المشروع / Project page](https://iaymaan.github.io/miftah/)

## العربية

مِفتاح أداة مفتوحة المصدر بواجهة عربية وإنجليزية لفك تشفير مستندات Office وتحويل أرشيفات RAR المحمية إلى ZIP. أدخل كلمة المرور التي تفتح الملف حاليًا، ثم نزّل نسخة جديدة. يبقى الملف الأصلي سليمًا.

### التثبيت والتشغيل

يتطلب المشروع Python 3.10 أو أحدث. شغّل هذين الأمرين من مجلد المشروع.

```sh
python -m pip install .
file-unlock serve
```

افتح [http://127.0.0.1:8765](http://127.0.0.1:8765) في متصفحك. اختر الملف أو اسحبه إلى الواجهة، أدخل كلمة مروره، ثم نزّل النتيجة. لمعالجة RAR، ثبّت [UnRAR الرسمي من RARLAB](https://www.rarlab.com/rar_add.htm) وأضف مكان الأمر `unrar` إلى `PATH`. يعمل فك تشفير Office دون UnRAR.

### الملفات المدعومة

| النوع | الامتدادات |
| --- | --- |
| Word | `.doc` و`.docx` و`.docm` و`.dot` و`.dotx` و`.dotm` |
| Excel | `.xls` و`.xlsx` و`.xlsm` و`.xlsb` و`.xlt` و`.xltx` و`.xltm` |
| PowerPoint | `.ppt` و`.pptx` و`.pptm` و`.pot` و`.potx` و`.potm` و`.pps` و`.ppsx` و`.ppsm` |
| RAR | `.rar` بتنسيقي RAR4 وRAR5. تُحفظ المحتويات في ZIP غير مشفّر. |

يدعم Office تشفير الفتح من نوع Agile وStandard في الملفات الحديثة، وبعض أنواع التشفير القديمة حسب دعم [msoffcrypto-tool](https://github.com/nolze/msoffcrypto-tool). يتفاوت التوافق مع الملفات القديمة. تختص الأداة بكلمة مرور فتح الملف، وتظل قيود تحرير المستند أو حماية أوراق Excel سارية. تدعم الواجهة ملفًا واحدًا في كل مرة حتى 100 ميبيبايت. يدعم سطر الأوامر أرشيف RAR متعدد الأجزاء إذا بدأت بالجزء الأول ووضعت الأجزاء معًا. الحد عند توسيع الأرشيف 1 جيبيبايت و5,000 عنصر.

### الخصوصية

عند التشغيل المحلي، تُعالج الملفات على جهازك. لا يوجد تخزين دائم للملفات في التطبيق. تستخدم واجهة الويب ملفات مؤقتة أثناء معالجة الطلب، وتحذفها بعد إرسال النتيجة أو عند فشل المعالجة. شغّل الأداة على جهازك فقط. صفحة GitHub Pages للتعريف والتثبيت، ولا تستقبل الملفات أو كلمات المرور. قد يرى مستخدم لديه صلاحية فحص العمليات على الجهاز كلمة مرور RAR أثناء تشغيل UnRAR.

### سطر الأوامر

```sh
file-unlock convert "report.docx"
file-unlock convert "archive.rar" --output "clear.zip"
```

يطلب الأمر كلمة المرور دون إظهارها. يحفظ النتيجة بلاحقة `-unlocked` افتراضيًا. اختر مسارًا جديدًا عند استخدام `--output`.

## English

Miftah is an open-source tool with an Arabic and English interface. Use the current password to decrypt an Office document or convert a protected RAR archive to an unencrypted ZIP. The tool writes a new copy and preserves the original.

### Install and run

Python 3.10 or later is required. Run these commands from the project directory.

```sh
python -m pip install .
file-unlock serve
```

Open [http://127.0.0.1:8765](http://127.0.0.1:8765), select or drop a file, enter its password, and download the result. For RAR, install [the official RARLAB UnRAR utility](https://www.rarlab.com/rar_add.htm) and add `unrar` to your `PATH`. Office conversion works without UnRAR.

### Supported files

| Type | Extensions |
| --- | --- |
| Word | `.doc`, `.docx`, `.docm`, `.dot`, `.dotx`, `.dotm` |
| Excel | `.xls`, `.xlsx`, `.xlsm`, `.xlsb`, `.xlt`, `.xltx`, `.xltm` |
| PowerPoint | `.ppt`, `.pptx`, `.pptm`, `.pot`, `.potx`, `.potm`, `.pps`, `.ppsx`, `.ppsm` |
| RAR | `.rar` in RAR4 or RAR5 format. Contents are packaged in an unencrypted ZIP. |

Office conversion supports Agile and Standard open-password encryption and selected legacy encryption formats handled by [msoffcrypto-tool](https://github.com/nolze/msoffcrypto-tool). Legacy compatibility varies. Editing and worksheet restrictions remain in place. The web interface processes one file at a time, up to 100 MiB. For multi-volume RARs, keep all parts together and open the first volume from the command line. Archive expansion is limited to 1 GiB and 5,000 entries.

### Privacy

Local mode processes files on your device. The app has no persistent file storage. The web interface uses temporary files during processing and deletes them after sending the result or when processing fails. Run the app locally. The public GitHub Pages site provides installation instructions only and does not accept files or passwords. During RAR conversion, UnRAR receives the password as a process argument that may be visible to someone with process inspection access on that machine.

### Command line

```sh
file-unlock convert "report.docx"
file-unlock convert "archive.rar" --output "clear.zip"
```

The prompt hides your password. Output names end in `-unlocked` by default. Use a new path when specifying `--output`.

### Development

```sh
python -m pip install -e ".[test]"
python -m unittest discover -s tests -v
```

[MIT License](LICENSE).
