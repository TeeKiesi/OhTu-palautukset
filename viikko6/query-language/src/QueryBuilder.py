from matchers import And, HasAtLeast, PlaysIn, Not, All, HasFewerThan, Or

class QueryBuilder:
    def __init__(self, create_query=lambda: All()):
        self._create_query = create_query

    def build(self):
        return self._create_query()

    def plays_in(self, team):
        return QueryBuilder(lambda: And(self._create_query(), PlaysIn(team)))

    def has_at_least(self, value, attr):
        return QueryBuilder(lambda: And(self._create_query(), HasAtLeast(value, attr)))

    def has_fewer_than(self, value, attr):
        return QueryBuilder(lambda: And(self._create_query(), HasFewerThan(value, attr)))

    def one_of(self, *matchers):
        return QueryBuilder(lambda: And(self._create_query(), Or(*matchers)))

    def test(self, player):
        return self._create_query().test(player)
