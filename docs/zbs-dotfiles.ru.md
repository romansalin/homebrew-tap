# zbs dotfiles

[Пакеты](../README.ru.md) · [English](zbs-dotfiles.md) · Русский · [简体中文](zbs-dotfiles.zh-CN.md)

[zbs](https://github.com/romansalin/zbs-dotfiles) настраивает Zsh, iTerm2, редакторы и инструменты разработки на Mac с Apple silicon. Сначала установи Apple Command Line Tools и Homebrew.

## Установка

Если пользуешься chezmoi, [сохрани свой репозиторий](https://github.com/romansalin/zbs-dotfiles/blob/main/docs/install.md#test-a-different-copy-of-zbs). Если zbs уже установлен через Git, можешь продолжать пользоваться им как раньше.

```sh
brew install romansalin/tap/zbs-dotfiles
zbs plan --select
zbs setup
```

Homebrew устанавливает команду `zbs`, Python и chezmoi. Вторая команда показывает план без сохранения выбора. Её можно пропустить. Перед запуском мастера закрой VS Code.

При первом запуске мастер скачает репозиторий в `~/.local/share/chezmoi`, проверит коммит релиза и создаст локальную ветку. Каталог должен быть пустым или отсутствовать. По умолчанию zbs будет искать стабильные обновления. Проверь план перед подтверждением. При отмене репозиторий останется на месте. Чтобы продолжить, снова запусти `zbs setup`.

## Обновление и удаление

- Проверь изменения через `zbs update --check` и обнови репозиторий и настройки через `zbs update`.
- Команда `brew update && brew upgrade romansalin/tap/zbs-dotfiles` обновляет программу запуска и версию для новых установок.
- Команда `brew uninstall romansalin/tap/zbs-dotfiles` удаляет программу запуска. Репозиторий, функция Zsh, настройки, инструменты и резервные копии сохранятся. См. [восстановление файлов](https://github.com/romansalin/zbs-dotfiles/blob/main/docs/install.md#restore-a-backup).

## Обновление формулы

[GitHub Actions](../.github/workflows/zbs-dotfiles.yml) ежедневно проверяет стабильный релиз и тестирует новую версию на macOS. Проверь PR или открой его по ссылке в итогах запуска. [Инструкция для автора пакета](zbs-dotfiles.md#update-the-formula).
