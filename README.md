# taskflow

A tiny command-line task manager written in Python. No accounts, no cloud, no distractions — just a fast list that lives in a JSON file on your machine.

## Features

- Add, list, complete, and delete tasks from the terminal
- Priorities (`low`, `normal`, `high`) with color output
- Due dates with overdue highlighting
- Plain JSON storage you can read, back up, or sync yourself
- Zero dependencies — Python 3.10+ standard library only

## Usage

```bash
# Add a task
python3 taskflow.py add "Write project proposal" --priority high --due 2026-12-15

# List open tasks
python3 taskflow.py list

# Complete a task by id
python3 taskflow.py done 3

# Delete a task
python3 taskflow.py delete 3

# Show everything, including completed
python3 taskflow.py list --all
```

Tasks are stored in `~/.taskflow.json` by default. Set `TASKFLOW_FILE` to use a different location.

## Why

I wanted something faster than opening a web app for a 5-second thought. This started as a weekend script and slowly became the tool I reach for every day.

## Roadmap

- [ ] Tags and filtering
- [ ] Recurring tasks
- [ ] Shell completion for bash/zsh

## License

MIT
