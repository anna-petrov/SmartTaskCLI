from smarttaskcli.cli import build_parser


def test_add_command_accepts_title_and_tags() -> None:
    parser = build_parser()
    args = parser.parse_args(["add", "try something", "--tag", "one", "--tag", "two"])
    assert args.command == "add"
    assert args.title == "try something"
    assert args.tags == ["one", "two"]


def test_done_requires_id() -> None:
    parser = build_parser()
    args = parser.parse_args(["done", "3"])
    assert args.command == "done"
    assert args.id == 3
