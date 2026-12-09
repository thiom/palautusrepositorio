from pathlib import Path

from mcp.server import MCPServer
from statistics import Statistics
from player_reader import PlayerReader
from query_parser import parse

URL = "https://studies.cs.helsinki.fi/nhlstats/2024-25/players.txt"
stats = Statistics(PlayerReader(URL))

LOG_FILE = Path(__file__).parent.parent / "mcp.log"

mcp = MCPServer("NHL-tilastot")


def log(message: str):
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        print(message, file=f)


@mcp.tool()
def top_scorers(how_many: int) -> list[str]:
    """Return the players with the most points in the NHL 2024-25 season."""
    log(f"top_scorers(how_many={how_many!r})")
    return [str(player) for player in stats.top_scorers(how_many)]


@mcp.tool()
def team_players(team: str) -> list[str]:
    """Return all players of the given team in the NHL 2024-25 season.

    Args:
        team: Three-letter team abbreviation in upper case, e.g. "PHI",
            "BOS", "NYR", "EDM". Returns an empty list if no players match.

    Each player is returned as one string of the form
    "name  team  goals + assists = points".
    """
    log(f"team_players(team={team!r})")
    return [str(player) for player in stats.team(team)]


@mcp.tool()
def query_players(query: str) -> str:
    """Search NHL 2024-25 season players with a query and return the result as text.

    The result is one string with one matching player per line, in the form
    "name  team  goals + assists = points". If the query is invalid, an
    error message starting with "Virhe:" is returned instead.

    Query language syntax:

        query     := and_query ( "or" and_query )*
        and_query := condition ( "and" condition )*
        condition := "team" "=" TEAM
                   | ATTRIBUTE ">=" NUMBER
                   | ATTRIBUTE "<" NUMBER

        ATTRIBUTE is one of: goals, assists, points
        TEAM      is a team abbreviation in upper case, e.g. PHI, BOS, NYR
        NUMBER    is a non-negative integer

    Operators:
        >=   attribute is at least the value
        <    attribute is less than the value
        =    only for team: player plays in the given team

    "and" binds tighter than "or"; parentheses are not supported.
    Keywords and attribute names are lower case.

    Examples:
        team = PHI
        goals >= 30
        team = PHI and goals >= 5 and assists >= 20
        points >= 100 or team = BOS and goals >= 20
        team = NYR and goals < 5 and assists >= 10
    """
    log(f"query_players(query={query!r})")
    try:
        matcher = parse(query)
    except ValueError as error:
        return f"Virhe: {error}"

    return "\n".join(str(player) for player in stats.matches(matcher))


if __name__ == "__main__":
    mcp.run()
