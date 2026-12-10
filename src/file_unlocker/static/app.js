"use strict";

const translations = {
  ar: {
    title: "مِفتاح | فك تشفير الملفات",
    brand: "مِفتاح", skip: "انتقل إلى الأداة", homeLabel: "مِفتاح، الصفحة الرئيسية",
    navigation: "القائمة الرئيسية", how: "طريقة الاستخدام", openFile: "افتح ملفًا",
    heroFirst: "فكّ تشفير", heroSecond: "ملفاتك بسهولة.",
    intro: "احصل على نسخة غير مشفّرة من مستند Office أو حوّل أرشيف RAR إلى ZIP باستخدام كلمة المرور الحالية.",
    start: "ابدأ الآن", openProtected: "افتح ملفًا محميًا",
    toolIntro: "اختر نوع الملف ثم أدخل كلمة مروره الحالية.",
    fileType: "نوع الملف", office: "مستندات Office", rar: "أرشيف RAR",
    rarSubtitle: "النتيجة بصيغة ZIP", drop: "اسحب ملفك إلى هنا أو", choose: "اختر ملفًا",
    officeHint: "DOCX, XLSX, PPTX وغيرها", rarHint: "أرشيف RAR",
    limit: "الحد 100 ميبيبايت", remove: "إزالة الملف",
    password: "كلمة مرور الملف", passwordHint: "أدخل كلمة المرور الحالية",
    show: "إظهار", hide: "إخفاء", showLabel: "إظهار كلمة المرور", hideLabel: "إخفاء كلمة المرور",
    submit: "فك التشفير", working: "جارٍ فك التشفير…",
    officeDone: "النسخة غير المشفّرة جاهزة للتنزيل.",
    rarDone: "أرشيف ZIP غير المشفّر جاهز للتنزيل.",
    download: "تنزيل النتيجة", stepOne: "اختر ملفك",
    stepOneHelp: "ارفع مستند Word أو Excel أو PowerPoint، أو أرشيف RAR.",
    stepTwo: "أدخل كلمة المرور", stepTwoHelp: "استخدم كلمة المرور التي تفتح الملف حاليًا.",
    stepThree: "نزّل النسخة الجديدة", stepThreeHelp: "يحتفظ مستند Office بصيغته، وتنتقل محتويات RAR إلى ZIP.",
    openSource: "مِفتاح · مشروع مفتوح المصدر",
    privacy: "تُعالج الملفات على الجهاز الذي يشغّل الأداة.",
    localPrivacy: "تُعالَج ملفاتك على جهازك دون رفعها إلى خادم خارجي. تُحذَف الملفات المؤقتة بعد انتهاء الطلب.",
    hostedPrivacy: "لا يحتفظ خادم الموقع بملفاتك بعد انتهاء الطلب. تُحذف النسخ المؤقتة بعد المعالجة أو إرسال التنزيل.",
    unsupported: "اختر مستند Office مدعومًا أو أرشيف RAR.",
    password_required: "أدخل كلمة مرور الملف الحالية.",
    missing_file: "اختر ملفًا أولًا.",
    unencrypted: "الملف لا يتطلب كلمة مرور عند الفتح.",
    bad_password: "كلمة المرور غير صحيحة أو تعذّر التحقق من البيانات المشفّرة.",
    invalid_office: "تعذّر فك التشفير. قد يكون المستند تالفًا أو يستخدم تشفيرًا غير مدعوم.",
    invalid_rar: "تعذّر قراءة الأرشيف. تحقّق من كلمة المرور وسلامة الملف.",
    missing_unrar: "ثبّت برنامج UnRAR وأضفه إلى PATH على الجهاز الذي يشغّل الأداة.",
    unsafe_archive: "يحتوي الأرشيف على مسار غير آمن أو رابط أو أسماء ملفات متعارضة.",
    archive_limit: "يتجاوز الأرشيف 5,000 عنصر أو 1 جيبيبايت بعد فك الضغط.",
    first_volume: "هذا الأرشيف يتكوّن من عدة أجزاء. ابدأ من الجزء الأول باستخدام سطر الأوامر.",
    upload_limit: "اختر ملفًا غير فارغ بحجم لا يزيد على 100 ميبيبايت.",
    invalid_upload: "تعذّر إرسال الملف المحدد.",
    file_error: "تعذّرت معالجة الملف. حاول مرة أخرى.",
    network_error: "تعذّر الاتصال بالأداة. حاول مرة أخرى.",
    single_file: "اختر ملفًا واحدًا في كل مرة.",
  },
  en: {
    title: "Miftah | Unlock files",
    brand: "Miftah", skip: "Skip to the tool", homeLabel: "Miftah home",
    navigation: "Main navigation", how: "How it works", openFile: "Unlock a file",
    heroFirst: "Unlock your", heroSecond: "files with ease.",
    intro: "Get a decrypted copy of an Office document or turn a RAR archive into a ZIP using its current password.",
    start: "Get started", openProtected: "Unlock a protected file",
    toolIntro: "Choose a file type and enter the file’s current password.",
    fileType: "File type", office: "Office documents", rar: "RAR archive",
    rarSubtitle: "Downloads as ZIP", drop: "Drop your file here or", choose: "choose a file",
    officeHint: "DOCX, XLSX, PPTX, and more", rarHint: "RAR archive",
    limit: "Up to 100 MiB", remove: "Remove file",
    password: "File password", passwordHint: "Enter the current password",
    show: "Show", hide: "Hide", showLabel: "Show password", hideLabel: "Hide password",
    submit: "Decrypt file", working: "Decrypting…",
    officeDone: "Your decrypted file is ready to download.",
    rarDone: "Your unencrypted ZIP is ready to download.",
    download: "Download result", stepOne: "Choose a file",
    stepOneHelp: "Upload a Word, Excel, or PowerPoint document, or a RAR archive.",
    stepTwo: "Enter the password", stepTwoHelp: "Use the password that currently opens the file.",
    stepThree: "Download the new copy", stepThreeHelp: "Office documents keep their format. RAR contents download as a ZIP.",
    openSource: "Miftah · Open source",
    privacy: "Files are processed on the device running this tool.",
    localPrivacy: "Files stay on your device. Temporary copies are deleted when the request ends.",
    hostedPrivacy: "The server keeps no files after the request ends. Temporary copies are deleted after processing or delivery.",
    unsupported: "Choose a supported Office document or RAR archive.",
    password_required: "Enter the file’s current password.",
    missing_file: "Choose a file first.",
    unencrypted: "The file does not require a password to open.",
    bad_password: "The password is incorrect or the encrypted data failed verification.",
    invalid_office: "The Office file may be damaged or use unsupported encryption.",
    invalid_rar: "Could not read the archive. Check the password and archive integrity.",
    missing_unrar: "Install UnRAR and add it to PATH on the device running this tool.",
    unsafe_archive: "The archive contains an unsafe path, link, or conflicting file name.",
    archive_limit: "The archive exceeds 5,000 entries or 1 GiB when expanded.",
    first_volume: "Start with the first part of this multi-volume archive using the command line.",
    upload_limit: "Choose a non-empty file up to 100 MiB.",
    invalid_upload: "The selected file could not be uploaded.",
    file_error: "The file could not be processed. Try again.",
    network_error: "Could not connect to the tool. Try again.",
    single_file: "Choose one file at a time.",
  },
};

const $ = (id) => document.getElementById(id);
const form = $("unlock-form");
const fileInput = $("file-input");
const passwordInput = $("password");
const typeControls = [...form.querySelectorAll('input[name="format"]')];
const officeExtensions = fileInput.accept.split(",");
const maxUpload = 100 * 1024 * 1024;
let language = "ar";
try {
  if (localStorage.getItem("miftah-language") === "en") language = "en";
} catch {
  // The page still works when storage is disabled.
}
let selectedFile = null;
let status = null;
let downloadUrl = null;
let working = false;

function text(key) {
  return translations[language][key] ?? translations[language].file_error;
}

function format() {
  return typeControls.find((control) => control.checked).value;
}

function setStatus(key, tone = "error") {
  status = key ? { key, tone } : null;
  renderStatus();
}

function renderStatus() {
  $("status").hidden = !status;
  $("status").textContent = status ? text(status.key) : "";
  $("status").dataset.tone = status?.tone ?? "";
}

function setBusy(value) {
  working = value;
  for (const control of [...typeControls, fileInput, passwordInput, $("remove-file"), $("toggle-password"), $("submit")]) {
    control.disabled = value;
  }
  form.setAttribute("aria-busy", String(value));
  $("submit").textContent = text(value ? "working" : "submit");
}

function clearResult() {
  if (downloadUrl) URL.revokeObjectURL(downloadUrl);
  downloadUrl = null;
  $("download").hidden = true;
  $("download").removeAttribute("href");
  setStatus(null);
}

function renderFile() {
  const current = format();
  fileInput.accept = current === "rar" ? ".rar" : officeExtensions.join(",");
  $("file-types").textContent = `${text(current === "rar" ? "rarHint" : "officeHint")} · ${text("limit")}`;
  $("drop-title").hidden = Boolean(selectedFile);
  $("selected-name").hidden = !selectedFile;
  $("selected-name").textContent = selectedFile?.name ?? "";
  $("remove-file").hidden = !selectedFile;

  const extension = selectedFile?.name.toLowerCase().split(".").pop() ?? "";
  let icon = "upload";
  if (extension === "rar") icon = "rar";
  else if (/^(doc|dot)/.test(extension)) icon = "word";
  else if (/^(xls|xlt)/.test(extension)) icon = "excel";
  else if (/^(ppt|pps|pot)/.test(extension)) icon = "powerpoint";
  $("file-icon").src = `/static/${icon}.png`;
}

function renderPasswordToggle() {
  const visible = passwordInput.type === "text";
  $("toggle-password").textContent = text(visible ? "hide" : "show");
  $("toggle-password").setAttribute("aria-label", text(visible ? "hideLabel" : "showLabel"));
  $("toggle-password").setAttribute("aria-pressed", String(visible));
}

function renderLanguage() {
  const arabic = language === "ar";
  document.documentElement.lang = language;
  document.documentElement.dir = arabic ? "rtl" : "ltr";
  document.title = text("title");
  $("language").textContent = arabic ? "English" : "العربية";
  $("language").lang = arabic ? "en" : "ar";
  for (const element of document.querySelectorAll("[data-text]")) {
    element.textContent = text(element.dataset.text);
  }
  for (const element of document.querySelectorAll("[data-label]")) {
    element.setAttribute("aria-label", text(element.dataset.label));
  }
  for (const element of document.querySelectorAll("[data-placeholder]")) {
    element.placeholder = text(element.dataset.placeholder);
  }
  const local = ["127.0.0.1", "localhost", "[::1]"].includes(location.hostname);
  $("privacy-note").textContent = text(local ? "localPrivacy" : "hostedPrivacy");
  $("download").textContent = text("download");
  $("submit").textContent = text(working ? "working" : "submit");
  renderFile();
  renderPasswordToggle();
  renderStatus();
}

function chooseFile(file) {
  if (!file || working) return;
  clearResult();
  selectedFile = null;
  const suffix = file.name.match(/\.[^.]+$/)?.[0].toLowerCase();
  if (!officeExtensions.includes(suffix) && suffix !== ".rar") {
    setStatus("unsupported");
  } else if (!file.size || file.size > maxUpload) {
    setStatus("upload_limit");
  } else {
    selectedFile = file;
    const chosen = suffix === ".rar" ? "rar" : "office";
    typeControls.find((control) => control.value === chosen).checked = true;
  }
  fileInput.value = "";
  renderFile();
}

$("language").addEventListener("click", () => {
  language = language === "ar" ? "en" : "ar";
  try {
    localStorage.setItem("miftah-language", language);
  } catch {
    // Keep the in-memory language when storage is unavailable.
  }
  renderLanguage();
});

for (const control of typeControls) {
  control.addEventListener("change", () => {
    selectedFile = null;
    passwordInput.value = "";
    clearResult();
    renderFile();
  });
}

fileInput.addEventListener("change", () => chooseFile(fileInput.files[0]));
$("remove-file").addEventListener("click", () => {
  selectedFile = null;
  passwordInput.value = "";
  clearResult();
  renderFile();
  fileInput.focus();
});

const fileBox = $("file-box");
fileBox.addEventListener("dragover", (event) => {
  event.preventDefault();
  if (!working) fileBox.classList.add("dragging");
});
fileBox.addEventListener("dragleave", (event) => {
  if (!fileBox.contains(event.relatedTarget)) fileBox.classList.remove("dragging");
});
fileBox.addEventListener("drop", (event) => {
  event.preventDefault();
  fileBox.classList.remove("dragging");
  if (working) return;
  if (event.dataTransfer.files.length > 1) {
    clearResult();
    setStatus("single_file");
    return;
  }
  chooseFile(event.dataTransfer.files[0]);
});

$("toggle-password").addEventListener("click", () => {
  passwordInput.type = passwordInput.type === "password" ? "text" : "password";
  renderPasswordToggle();
});
passwordInput.addEventListener("input", clearResult);

form.addEventListener("submit", async (event) => {
  event.preventDefault();
  if (working) return;
  clearResult();
  if (!selectedFile) {
    setStatus("missing_file");
    fileInput.focus();
    return;
  }
  if (!passwordInput.value) {
    setStatus("password_required");
    passwordInput.focus();
    return;
  }

  const current = format();
  const name = selectedFile.name;
  const data = new FormData();
  data.append("file", selectedFile);
  data.append("password", passwordInput.value);
  setBusy(true);
  setStatus("working", "working");

  try {
    const response = await fetch("/api/unlock", {
      method: "POST",
      headers: { "X-File-Unlock": "1" },
      body: data,
    });
    if (!response.ok) {
      const error = await response.json().catch(() => ({}));
      setStatus(error.error ?? "file_error");
      return;
    }
    downloadUrl = URL.createObjectURL(await response.blob());
    const suffixAt = name.lastIndexOf(".");
    const suffix = current === "rar" ? ".zip" : name.slice(suffixAt);
    const link = $("download");
    link.href = downloadUrl;
    link.download = `${name.slice(0, suffixAt)}-unlocked${suffix}`;
    link.hidden = false;
    passwordInput.value = "";
    passwordInput.type = "password";
    renderPasswordToggle();
    setStatus(current === "rar" ? "rarDone" : "officeDone", "success");
  } catch {
    setStatus("network_error");
  } finally {
    setBusy(false);
  }
});

renderLanguage();
