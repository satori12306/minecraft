from src.common.cli import build_parser as build_main_parser
from src.tools.cli import build_parser as build_tools_parser


def test_main_cli_parser_exists() -> None:
    parser = build_main_parser()
    assert parser.prog == "minecraft-agent"


def test_tools_cli_parser_exists() -> None:
    parser = build_tools_parser()
    assert parser.prog == "minecraft-tools"
