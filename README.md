# SmartTaskCLI

SmartTaskCLI is a small command-line helper for managing personal to-do items.

The tool focuses on a simple workflow:

- Add tasks with a short description
- Optionally attach tags and a priority
- List upcoming tasks with basic filters
- Mark items as done when they are finished

Tasks are stored in a local JSON file in the current directory so the project stays lightweight and easy to move around.

This repository is a personal side project and is not intended to be a fully polished task manager. It is mainly a playground for trying out small ideas around CLI ergonomics and local persistence.

## Usage sketch

After installing the package in an environment that has Python 3.9 or newer, the CLI can be invoked as `task`.

Examples:

```bash
# Add a simple task
task add "write a small script" --tag dev --priority high

# List only open items
task list

# Include completed entries as well
task list --all

# Mark one item as done
task done 1
```

The command currently writes to a `tasks.json` file in the working directory. There is intentionally no sync or network integration.

## Future ideas

A few rough notes for later:

- Optional due dates on tasks
- A very small "today" view
- Maybe a way to archive older items

This is intentionally a slow-paced side project, so none of these are promises.
