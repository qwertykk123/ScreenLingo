<div align="center">
  <img src="docs/assets/screenlingo.png" width="88" alt="ScreenLingo">
  <h1>ScreenLingo</h1>
  <p>Выделите область экрана. Прочитайте перевод прямо на изображении.</p>
  <p><b>Windows 10 / 11 · x64 · 2.10.81</b></p>
  <p>
    <a href="https://github.com/qwertykk123/ScreenLingo/releases/download/v2.10.81/ScreenLingo-Setup-2.10.81-Lite.exe"><b>Скачать Lite · 30,1 МБ</b></a>
    &nbsp; · &nbsp;
    <a href="https://github.com/qwertykk123/ScreenLingo/releases/download/v2.10.81/ScreenLingo-2.10.81-Portable.zip"><b>Скачать Portable · 298,1 МБ</b></a>
  </p>
  <p><a href="https://github.com/qwertykk123/ScreenLingo/releases/latest">Файлы релиза и контрольные суммы</a></p>
</div>

---

ScreenLingo распознаёт текст в выбранной области экрана или открытом изображении, переводит его и накладывает перевод на исходный снимок. Оригинал, распознанный текст и результат остаются доступны в одном окне.

## Какую версию скачать

**Для быстрого старта скачайте [Lite — 30,1 МБ](https://github.com/qwertykk123/ScreenLingo/releases/download/v2.10.81/ScreenLingo-Setup-2.10.81-Lite.exe).** Для перевода без интернета выберите EN → RU или Full. Скачайте один файл из таблицы. Дополнительные архивы для этих вариантов не нужны.

| Скачать | Размер | Для чего подходит |
| --- | ---: | --- |
| [Lite](https://github.com/qwertykk123/ScreenLingo/releases/download/v2.10.81/ScreenLingo-Setup-2.10.81-Lite.exe) | 30,1 МБ | Перевод через интернет. В режиме «Авто» распознанный текст отправляется в Google. |
| [EN → RU](https://github.com/qwertykk123/ScreenLingo/releases/download/v2.10.81/ScreenLingo-Setup-2.10.81-EN-RU.exe) | 149,2 МБ | Перевод с английского на русский на компьютере. |
| [Full](https://github.com/qwertykk123/ScreenLingo/releases/download/v2.10.81/ScreenLingo-Setup-2.10.81-Full.exe) | 294,2 МБ | Локальный перевод в обе стороны и нейросетевое распознавание для игр. |
| [Portable](https://github.com/qwertykk123/ScreenLingo/releases/download/v2.10.81/ScreenLingo-2.10.81-Portable.zip) | 298,1 МБ | Полный комплект без установки. Распакуйте ZIP и откройте `ScreenLingo.exe`. |

Lite и EN → RU используют распознавание Windows с нужным языковым пакетом или установленный Tesseract. Для мелких игровых шрифтов попробуйте Full.

## Что нового в 2.10.81

Полный комплект с двумя направлениями перевода и нейросетевым распознаванием теперь занимает 294 МБ при загрузке. Версии Lite, EN → RU и Full устанавливаются без докачки.

Если нужен свой набор компонентов, скачайте [мастер с выбором пакетов](https://github.com/qwertykk123/ScreenLingo/releases/download/v2.10.81/ScreenLingo-Setup-2.10.81.exe). Он весит 30,3 МБ и показывает объём дополнительной загрузки до установки.

Уже используете 2.10.80? Проверьте обновления в разделе «О программе». Для перехода на более компактную версию вручную выберите отдельную папку.

[История изменений](RELEASE_NOTES.md) · [Инструкция по установке](docs/USAGE.md)

## Первый перевод

1. Откройте ScreenLingo. Нажмите **Ctrl + Shift + S** и выделите область экрана или откройте изображение кнопкой «Открыть файл».
2. Выберите язык перевода. Для перевода без сети выберите **«Локально RU ↔ EN»** и убедитесь, что установлено нужное направление.
3. Сравните вкладки «Оригинал» и «Перевод». Текст можно проверить и исправить в правой панели.

## Что передаётся по сети

Распознавание выполняется на компьютере. В режиме **«Авто»** распознанный текст отправляется в Google. При ошибке сервиса программа может использовать установленную локальную модель для выбранного направления. В режиме **«Локально RU ↔ EN»** перевод выполняется на компьютере без перехода к облачному сервису.

## Читаемость исходника имеет значение

Очень мелкие, размытые, обрезанные или сжатые надписи могут распознаваться с ошибками. Для плотных интерфейсов используйте исходный скриншот в полном разрешении. Увеличение маленькой картинки не восстанавливает потерянные буквы.

Программа отмечает недостаточную читаемость. Важные числа, имена и подписи стоит сверять с оригиналом. Перевод не гарантирует сохранение точного смысла каждого технического термина.

## Проверка и помощь

- `Tools.exe` сохраняет отчёт диагностики в `data/diagnostics.txt`.
- `ScreenLingo.exe --selftest` проверяет распознавание текста и установленные направления перевода. Результат сохраняется в `data/selftest.json`.
- [Инструкция и ответы на вопросы](docs/USAGE.md).
- [Практическая проверка сборок и реальные результаты](docs/QA.md).
- [Сообщить о проблеме](https://github.com/qwertykk123/ScreenLingo/issues/new?template=bug_report.yml).
- [История выпусков](https://github.com/qwertykk123/ScreenLingo/releases).

Перед отправкой снимка или журнала удалите личные данные и ключи. Для воспроизведения ошибки лучше приложить специально подготовленный пример.

## О репозитории

Это публичная страница распространения **готовых сборок**. Исходный код ScreenLingo здесь не публикуется. В архивы не включены настройки, история, снимки, ключи и внутренние материалы разработки.

Открытые сторонние библиотеки и модели сохраняют свои лицензии. Сведения об авторах и условиях использования собраны в `THIRD_PARTY_NOTICES.md`, папке `LICENSES/` и метаданных включённых библиотек.


### English

Download **Lite** for online translation, **EN → RU** for local English-to-Russian translation or **Full** for both directions and bundled neural OCR. These installers include their components. Lite and EN → RU require Windows OCR with the appropriate language or an existing Tesseract installation. **Portable** runs from the extracted folder. Press **Ctrl + Shift + S** to translate a screen region. Auto sends recognized text to Google.
