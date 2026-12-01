import re

from query_builder import QueryBuilder

ATTRIBUTES = {"goals", "assists", "points"}
TOKEN_PATTERN = re.compile(r"\s*(>=|<|=|\w+)")


def tokenize(text):
    tokens = []
    position = 0
    text = text.strip()

    while position < len(text):
        match = TOKEN_PATTERN.match(text, position)
        if not match:
            raise ValueError(f"Tuntematon merkki kohdassa {position}: '{text[position:]}'")
        tokens.append(match.group(1))
        position = match.end()

    return tokens


class _Parser:
    def __init__(self, tokens):
        self._tokens = tokens
        self._position = 0

    def parse(self):
        builders = [self._and_query()]

        while self._peek() == "or":
            self._next()
            builders.append(self._and_query())

        if self._peek() is not None:
            raise ValueError(f"Odottamaton token: '{self._peek()}'")

        if len(builders) == 1:
            return builders[0].build()

        return QueryBuilder().one_of(*builders).build()

    def _and_query(self):
        builder = self._condition(QueryBuilder())

        while self._peek() == "and":
            self._next()
            builder = self._condition(builder)

        return builder

    def _condition(self, builder):
        name = self._next()

        if name == "team":
            self._expect("=")
            return builder.plays_in(self._next())

        if name not in ATTRIBUTES:
            raise ValueError(f"Tuntematon attribuutti: '{name}'")

        operator = self._next()
        value = self._number()

        if operator == ">=":
            return builder.has_at_least(value, name)
        if operator == "<":
            return builder.has_fewer_than(value, name)

        raise ValueError(f"Tuntematon operaattori: '{operator}'")

    def _number(self):
        token = self._next()

        if not token.isdigit():
            raise ValueError(f"Odotettiin lukua, saatiin '{token}'")

        return int(token)

    def _expect(self, expected):
        token = self._next()

        if token != expected:
            raise ValueError(f"Odotettiin '{expected}', saatiin '{token}'")

    def _peek(self):
        if self._position < len(self._tokens):
            return self._tokens[self._position]
        return None

    def _next(self):
        token = self._peek()

        if token is None:
            raise ValueError("Kysely päättyi kesken")

        self._position += 1
        return token


def parse(text):
    return _Parser(tokenize(text)).parse()
