# ZBS Mouse

[Все пакеты](../README.ru.md) · [English](zbs-mouse.md) · Русский · [简体中文](zbs-mouse.zh-CN.md)

[ZBS Mouse](https://github.com/romansalin/zbs-mouse/blob/main/README.ru.md) позволяет настроить кнопки мыши для каждого приложения на macOS 14 и новее. Профили хранятся на Mac.

## Установка

**Первый запуск на Mac.** У ZBS Mouse 0.4.0 локальная подпись ad hoc, без нотариального заверения Apple. Gatekeeper может заблокировать запуск. [Пояснение Apple](https://support.apple.com/ru-ru/102445). Можно также [собрать приложение из исходников](https://github.com/romansalin/zbs-mouse/blob/main/docs/README.ru.md#разработка).

```sh
brew install --cask romansalin/tap/zbs-mouse
```

Открой ZBS Mouse из папки «Программы». В строке меню выбери **Профили мыши…**. Проверить кнопку можно до выдачи разрешений.

При новой установке ZBS Mouse включает автозапуск при первом открытии. Выключить его можно в разделе **Настройки → Основные**. При обновлении сохранится прежняя настройка.

## Обновление

Перед обновлением [сохрани копию настроек](https://github.com/romansalin/zbs-mouse/blob/v0.4.0/docs/README.ru.md#файл-настроек). Версия 0.3.0 не открывает профили с готовыми действиями для изменения масштаба. Если вернёшься к 0.3.0, восстанови совместимую копию.

В ZBS Mouse выбери **Проверить обновления…** или выполни команду ниже. Флаг `--greedy` включает в проверку приложения со встроенным обновлением.

```sh
brew update && brew upgrade --cask --greedy romansalin/tap/zbs-mouse
```

## Удаление

Выключи **Открывать при входе** и заверши работу ZBS Mouse. Затем выполни команду.

```sh
brew uninstall --cask romansalin/tap/zbs-mouse
```

Отзови разрешения в Системных настройках. Профили останутся в `~/.config/zbs-mouse/config.json`.

## Публикация обновления

На Mac понадобятся Ruby, Homebrew и [GitHub CLI](https://cli.github.com/). Войди в GitHub CLI с доступом к релизу и правом записи в этот tap.

1. Проверь универсальный ZIP из [стабильного релиза ZBS Mouse](https://github.com/romansalin/zbs-mouse/releases).
2. В корне tap выполни команды по очереди. Замени пример тега на тег проверенного релиза.

   ```sh
   ruby scripts/update-zbs-mouse.rb v1.2.3
   ruby -c Casks/zbs-mouse.rb
   brew style Casks/zbs-mouse.rb
   ```

3. При любой ошибке остановись. Проверь версию, адрес и SHA-256 в `Casks/zbs-mouse.rb`.
4. Создай коммит с проверенным cask и отправь его в `main`.
5. Проверь установку на Mac без ZBS Mouse. Сверь версию в окне **О ZBS Mouse**.

[Скрипт](../scripts/update-zbs-mouse.rb) сверяет архив с `SHA256SUMS` и контрольной суммой GitHub. Он отклоняет черновики, предварительные версии, понижение версии и замену архива той же версии. Скрипт создаёт локальный cask по [шаблону](../scripts/zbs-mouse.rb.in).
